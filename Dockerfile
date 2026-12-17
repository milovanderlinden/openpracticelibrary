# Builds the static site with Zola and serves it with nginx.
#
#   docker build -t openpracticelibrary .
#   docker run --rm -p 8080:8080 openpracticelibrary
#
# Links in the site have no host name, so the image works at any address.
#
# Building needs internet access; the resulting image does not. Behind a firewall, use mirrors
# (NODE_IMAGE, NGINX_IMAGE, NPM_CONFIG_REGISTRY, ZOLA_URL) or docker/Dockerfile.prebuilt.

ARG NODE_IMAGE=node:24-bookworm-slim
ARG NGINX_IMAGE=nginx:1.30-alpine-slim

FROM ${NODE_IMAGE} AS build

ARG BASE_URL=/
ARG NPM_CONFIG_REGISTRY=https://registry.npmjs.org/
ARG ZOLA_URL=

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl python3 python3-yaml \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /site

COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund

# The build script downloads the Zola version pinned in scripts/ensure-zola.sh and checks it.
COPY . .
RUN ZOLA_BASE_URL="$BASE_URL" ZOLA_URL="$ZOLA_URL" ./scripts/build.sh

FROM ${NGINX_IMAGE}

ARG NGINX_UID=101

# Everything runs as a non-root user on port 8080. The packages in the image are often behind on
# security fixes; without a package mirror the upgrade is skipped.
USER root
RUN if command -v apk >/dev/null; then apk upgrade --no-cache || echo "WARNING: packages not upgraded"; fi \
    && sed -i -e '/^user /d' -e 's#^pid .*#pid /tmp/nginx.pid;#' /etc/nginx/nginx.conf \
    && mkdir -p /var/cache/nginx \
    && chown -R ${NGINX_UID}:${NGINX_UID} /var/cache/nginx
USER ${NGINX_UID}

COPY docker/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /site/public /usr/share/nginx/html

EXPOSE 8080
