// make.fun entry for news-image-20261127: writes the front page for Friday 27 November 2026.
// The picture is entry.png beside this file; the program copies it byte for byte to /output/entry.png.
// Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { join } from "node:path";

const LIMIT = 1048576;
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = new URL("./entry.png", import.meta.url);
const bytes = statSync(source).size;

if (bytes > LIMIT) throw new Error(`entry.png is ${bytes} bytes, over the ${LIMIT} byte cap`);

mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, "entry.png"));
console.log(`wrote ${join(outDir, "entry.png")} (${bytes} bytes)`);
