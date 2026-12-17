# Builds the static site with Zola and serves it with nginx.
#
#   docker build -t openpracticelibrary .
#   docker run --rm -p 8080:80 openpracticelibrary
#
# Asset URLs are absolute, so BASE_URL must match where the site is served:
#   docker build --build-arg BASE_URL=https://openpracticelibrary.com -t openpracticelibrary .

FROM node:20-bookworm-slim AS build

ARG ZOLA_VERSION=0.23.5
ARG BASE_URL=http://localhost:8080
ARG TARGETARCH

RUN apt-get update \
    && apt-get install -y --no-install-recommends ca-certificates curl python3 python3-yaml \
    && rm -rf /var/lib/apt/lists/*

# Install the Zola version pinned in scripts/ensure-zola.sh, so the build script doesn't download it again.
RUN case "${TARGETARCH:-amd64}" in \
      amd64) ZOLA_ARCH=x86_64-unknown-linux-gnu ;; \
      arm64) ZOLA_ARCH=aarch64-unknown-linux-gnu ;; \
      *) echo "Unsupported architecture: ${TARGETARCH}" >&2; exit 1 ;; \
    esac \
    && curl -fsSL "https://github.com/getzola/zola/releases/download/v${ZOLA_VERSION}/zola-v${ZOLA_VERSION}-${ZOLA_ARCH}.tar.gz" \
      | tar xz -C /usr/local/bin \
    && zola --version

WORKDIR /site

COPY package.json package-lock.json ./
RUN npm ci --no-audit --no-fund

COPY . .
RUN ZOLA_BASE_URL="$BASE_URL" ./scripts/build.sh

FROM nginx:1.27-alpine

COPY docker/nginx.conf /etc/nginx/conf.d/default.conf
COPY --from=build /site/public /usr/share/nginx/html

EXPOSE 80
