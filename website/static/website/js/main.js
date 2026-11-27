// main.js - Enhancements for the website
document.addEventListener('DOMContentLoaded', () => {
  // Focus search input when pressing '/'
  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && !['INPUT', 'TEXTAREA'].includes(document.activeElement.tagName)) {
      e.preventDefault();
      const searchInput = document.querySelector('input[type="search"]');
      if (searchInput) {
        searchInput.focus();
      }
    }
  });

  // Walkthrough video tabs synchronization
  const video = document.querySelector('.hero-video');
  const tabs = document.querySelectorAll('.walkthrough-tabs .wt-tab');
  const replayBtn = document.querySelector('.walkthrough-tabs .replay-btn');

  if (video && tabs.length > 0) {
    const updateActiveTab = () => {
      if (video.duration && !isNaN(video.duration)) {
        const fraction = video.currentTime / video.duration;
        const index = Math.min(Math.floor(fraction * tabs.length), tabs.length - 1);
        tabs.forEach((tab, i) => {
          tab.classList.toggle('active', i === index);
        });
      }
    };

    video.addEventListener('timeupdate', updateActiveTab);

    tabs.forEach((tab, i) => {
      tab.addEventListener('click', () => {
        if (video.duration && !isNaN(video.duration)) {
          video.currentTime = (i / tabs.length) * video.duration;
          video.play();
        }
        tabs.forEach((t, idx) => t.classList.toggle('active', idx === i));
      });
    });

    if (replayBtn) {
      replayBtn.addEventListener('click', () => {
        video.currentTime = 0;
        video.play();
        tabs.forEach((t, idx) => t.classList.toggle('active', idx === 0));
      });
    }
  }
});
