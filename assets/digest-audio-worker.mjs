import {KokoroTTS} from 'https://cdn.jsdelivr.net/npm/kokoro-js@1.2.1/dist/kokoro.web.js';

let voice;
self.onmessage = async ({data}) => {
  try {
    if (data.type === 'load') {
      let last = -1;
      voice = await KokoroTTS.from_pretrained('onnx-community/Kokoro-82M-v1.0-ONNX', {
        dtype:'q8', device:'wasm',
        progress_callback(event) {
          if (event.status !== 'progress' || event.file !== 'onnx/model_quantized.onnx') return;
          const percent = Math.floor(event.progress / 10) * 10;
          if (percent !== last) { last = percent; self.postMessage({type:'progress', percent}); }
        }
      });
      self.postMessage({type:'ready'});
    } else if (data.type === 'generate') {
      const audio = await voice.generate(data.text, {voice:'af_heart'});
      self.postMessage({type:'audio', index:data.index, samples:audio.audio, rate:audio.sampling_rate}, [audio.audio.buffer]);
    }
  } catch (error) { self.postMessage({type:'error', message:error.message}); }
};
