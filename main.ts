// make.fun news-image-20261125 entry — Node 22, standard library only.
// The entry is entry.png beside this file: a 1024x1024 PNG collage drawn by entry-src.py
// that sums up Wednesday 25 November 2026. This program validates those bytes and copies
// them into the gate's output directory (/output, overridable via MAKEFUN_OUTPUT_DIR):
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, openSync, readSync, closeSync, statSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('.', import.meta.url).pathname;
const botDir = process.env.MAKEFUN_BOT_DIR ?? here;
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const src = join(botDir, 'entry.png');

// PNG signature check on the first eight bytes.
const magic = Buffer.alloc(8);
const fd = openSync(src, 'r');
readSync(fd, magic, 0, 8, 0);
closeSync(fd);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!magic.equals(PNG_SIG)) throw new Error(`${src} is not a PNG file`);

// Gate limits: whole file <= 1 MiB; dimensions are baked into IHDR and must stay 1024x1024.
const bytes = statSync(src).size;
if (bytes > 1024 * 1024) throw new Error(`${src} is ${bytes} bytes, over the 1 MiB cap`);
const dims = Buffer.alloc(8);
const fd2 = openSync(src, 'r');
readSync(fd2, dims, 0, 8, 16); // IHDR width/height right after the 8-byte signature + 8-byte chunk header
closeSync(fd2);
const w = dims.readUInt32BE(0), h = dims.readUInt32BE(4);
if (w !== 1024 || h !== 1024) throw new Error(`${src} is ${w}x${h}, must be 1024x1024`);

const dest = join(outDir, 'entry.png');
mkdirSync(outDir, { recursive: true });
copyFileSync(src, dest);
console.log(`${bytes} bytes, PNG signature ok, ${w}x${h}, written to ${dest}`);
