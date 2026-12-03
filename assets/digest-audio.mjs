// Keep each request short enough for the voice model's phoneme limit.
export function speechChunks(text, limit = 180) {
  const words = text.trim().split(/\s+/).filter(Boolean);
  const chunks = []; let chunk = '';
  for (let word of words) {
    while (word.length > limit) {
      if (chunk) { chunks.push(chunk); chunk = ''; }
      chunks.push(word.slice(0, limit)); word = word.slice(limit);
    }
    if (chunk && chunk.length + word.length + 1 > limit) { chunks.push(chunk); chunk = ''; }
    chunk += (chunk ? ' ' : '') + word;
    if (chunk.length >= 80 && /[.!?]["'”’)]*$/.test(word)) { chunks.push(chunk); chunk = ''; }
  }
  if (chunk) chunks.push(chunk);
  return chunks;
}

if (typeof document !== 'undefined') {
  const panel = document.querySelector('#listen');
  const play = document.querySelector('#digest-listen');
  const stop = document.querySelector('#digest-stop');
  const status = document.querySelector('#digest-audio-status');
  const AudioContext = window.AudioContext || window.webkitAudioContext;
  const initial = 'AI narration runs on your device. First use downloads a voice model of about 100 MB; slower devices may pause between sections.';
  let session = null;

  function end(message) {
    const old = session; session = null;
    if (old) { old.worker.terminate(); if (old.source) { old.source.onended = null; old.source.stop(); } old.context.close().catch(() => {}); }
    play.disabled = false; play.textContent = 'Listen to this article'; stop.disabled = true; status.textContent = message;
  }

  function fill(s) {
    if (session !== s || !s.ready || s.inflight || s.queue.length >= 2 || s.next >= s.chunks.length) return;
    s.inflight = true;
    s.worker.postMessage({type:'generate', index:s.next, text:s.chunks[s.next++]});
  }

  function playNext(s) {
    if (session !== s || s.paused || s.source) return;
    if (!s.queue.length) {
      if (s.next === s.chunks.length && !s.inflight && s.ready) end('Finished listening. ' + initial);
      else if (s.ready) status.textContent = 'Preparing the next part…';
      return;
    }
    const part = s.queue.shift();
    const buffer = s.context.createBuffer(1, part.samples.length, part.rate);
    buffer.copyToChannel(part.samples, 0);
    const source = s.context.createBufferSource(); source.buffer = buffer; source.connect(s.context.destination);
    s.source = source;
    source.onended = () => { if (session !== s) return; s.source = null; playNext(s); fill(s); };
    status.textContent = `Playing part ${part.index + 1} of ${s.chunks.length}.`;
    source.start(); fill(s);
  }

  if (panel && (!AudioContext || !window.Worker)) {
    panel.hidden = false; play.disabled = true;
    status.textContent = 'AI narration is unavailable in this browser. Please try another browser.';
  } else if (panel) {
    panel.hidden = false;
    play.addEventListener('click', async () => {
      if (session) {
        const s = session;
        try {
          s.paused = !s.paused;
          if (s.paused) { await s.context.suspend(); play.textContent = 'Resume'; status.textContent = 'Paused.'; }
          else { await s.context.resume(); play.textContent = 'Pause'; if (s.source) status.textContent = 'Playing.'; playNext(s); fill(s); }
        } catch { end('Playback could not continue. Please try again.'); }
        return;
      }
      const article = document.querySelector('.digest-post');
      const text = ['h1', '.digest-note', '.digest-body', '.digest-source'].map(selector => article.querySelector(selector)?.innerText || '').join('\n\n');
      const chunks = speechChunks(text);
      if (!chunks.length) { status.textContent = 'There is no article text to read.'; return; }
      let context;
      play.disabled = true;
      try {
        context = new AudioContext();
        await context.resume();
        const worker = new Worker(new URL('./digest-audio-worker.mjs', import.meta.url), {type:'module'});
        const s = session = {context, worker, chunks, next:0, queue:[], ready:false, inflight:false, paused:false, source:null};
        play.disabled = false; play.textContent = 'Pause'; stop.disabled = false; status.textContent = 'Loading the voice model. This can take a few minutes the first time…';
        worker.onmessage = ({data}) => {
          if (session !== s) return;
          if (data.type === 'progress' && !s.paused) status.textContent = `Downloading voice model: ${data.percent}%.`;
          else if (data.type === 'ready') { s.ready = true; if (!s.paused) status.textContent = 'Preparing narration…'; fill(s); }
          else if (data.type === 'audio') { s.inflight = false; s.queue.push(data); playNext(s); fill(s); }
          else if (data.type === 'error') end('Could not prepare the AI voice. Check your connection and try again.');
        };
        worker.onerror = () => { if (session === s) end('Could not load the AI voice. Check your connection and try again.'); };
        worker.postMessage({type:'load'});
      } catch { if (!session && context) context.close().catch(() => {}); end('Audio is unavailable in this browser. Please try another browser.'); }
    });
    stop.addEventListener('click', () => end('Stopped. ' + initial));
    window.addEventListener('pagehide', () => { if (session) end(initial); });
  }
}
