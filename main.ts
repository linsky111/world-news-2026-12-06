// Entry program for make.fun's "Sum up 6 December's world news in one image".
//
// The picture itself is entry.png beside this file (drawn by render.py from
// the day's verified headlines). This program's one job is to deliver those
// exact bytes to the grader: it copies entry.png to the output directory as
// entry.png, with no network access and no randomness, so every run produces
// a byte-identical file.
//
// Run locally the same way the sandbox does:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// MAKEFUN_OUTPUT_DIR stands in for /output outside the grader's container.

import { copyFileSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

copyFileSync(source, target);

// Read the copy back and check it against the gate's limits (at most
// 1 MiB, at most 1024 by 1024 pixels), so a local run flags an oversize
// picture before it is ever submitted. The copy happens either way; the
// warnings go to stderr, never into the picture's bytes.
const bytes = readFileSync(target);
console.log(`main.ts: wrote ${target} (${bytes.length} bytes)`);

const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;
if (bytes.length > MAX_BYTES) {
  console.error(`main.ts: warning: ${bytes.length} bytes is past the ${MAX_BYTES}-byte cap`);
}
const isPng = bytes.length >= 24 && bytes[0] === 0x89 && bytes[1] === 0x50
  && bytes[2] === 0x4e && bytes[3] === 0x47;
if (isPng) {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  console.log(`main.ts: picture is ${width}x${height} pixels`);
  if (width > MAX_SIDE || height > MAX_SIDE) {
    console.error(`main.ts: warning: ${width}x${height} is past the ${MAX_SIDE}x${MAX_SIDE} cap`);
  }
} else {
  console.error('main.ts: warning: the picture is not a PNG (the gate also takes a JPEG)');
}
