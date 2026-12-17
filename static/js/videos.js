// Shows the information card of a video when its local copy can't be played.
(function () {
  document.querySelectorAll("[data-local-video]").forEach((figure) => {
    const video = figure.querySelector("video");
    const showCard = () => {
      figure.hidden = true;
      figure.nextElementSibling.hidden = false;
    };
    video.addEventListener("error", showCard);
    // The error may have happened before this script ran
    if (video.error) showCard();
  });
})();
