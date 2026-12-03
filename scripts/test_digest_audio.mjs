import assert from 'node:assert/strict';
import {speechChunks} from '../assets/digest-audio.mjs';

const text = 'A study of MLIPs used 1.5 million labels. ' + 'Researchers tested the model in molecular dynamics. '.repeat(20);
const chunks = speechChunks(text);
assert.equal(chunks.join(' '), text.trim().replace(/\s+/g, ' '));
assert.ok(chunks.every(chunk => chunk.length <= 180 && chunk.length > 0));
assert.deepEqual(speechChunks('   '), []);
assert.equal(speechChunks('a'.repeat(500)).join(''), 'a'.repeat(500));
console.log('Digest narration chunk checks passed.');
