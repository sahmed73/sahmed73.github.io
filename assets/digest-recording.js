const digestAudio = document.querySelector('.digest-audio audio');
const digestAudioStatus = document.querySelector('#digest-audio-status');
if (digestAudio && digestAudioStatus) {
  digestAudio.addEventListener('error', () => {
    digestAudioStatus.textContent = 'Recording unavailable. It may still be generating, or your connection may be interrupted. Please try again later.';
  });
}
