#!/usr/bin/env node
/**
 * Generate AVIF/WebP responsive variants into images/resp/.
 * Requires: npm i sharp (dev) — or NODE_PATH pointing at sharp.
 *
 * Usage: node scripts/generate_responsive_images.mjs
 */
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(__dirname, "..");
const outDir = path.join(root, "images", "resp");

const JOBS = [
  { file: "hero-video-poster.jpg", widths: [480, 800, 1200, 1600, 1920] },
  { file: "lemosho-map.png", widths: [480, 800, 1024] },
  {
    file: null,
    widths: [480, 800, 1000],
    files: [
      "above-clouds.jpg",
      "alpine-ridge.jpg",
      "aerial-crater.png",
      "camp-above-clouds.jpg",
      "camp-kibo.jpg",
      "crater-sun.png",
      "glacier-shadow.png",
      "journey-alpine.jpg",
      "journey-foothills.jpg",
      "journey-forest.jpg",
      "journey-heath.jpg",
      "journey-prepare.jpg",
      "karibu-giraffe.jpg",
      "kili-peak-clouds.jpg",
      "savanna-peaks.png",
      "scree-porters.png",
      "snow-ridge.png",
      "summit-ascent.jpg",
      "summit-path.png",
      "trekker-joy.jpg",
    ],
  },
];

async function encode(src, base, width) {
  const webpOut = path.join(outDir, `${base}-${width}.webp`);
  const avifOut = path.join(outDir, `${base}-${width}.avif`);
  await sharp(src)
    .rotate()
    .resize({ width, withoutEnlargement: true })
    .webp({ quality: 78, effort: 5 })
    .toFile(webpOut);
  await sharp(src)
    .rotate()
    .resize({ width, withoutEnlargement: true })
    .avif({ quality: 55, effort: 4 })
    .toFile(avifOut);
  console.log(
    base,
    width,
    "webp",
    fs.statSync(webpOut).size,
    "avif",
    fs.statSync(avifOut).size
  );
}

const tasks = [];
for (const job of JOBS) {
  const files = job.files || [job.file];
  for (const file of files) {
    if (!file) continue;
    const src = path.join(root, "images", file);
    if (!fs.existsSync(src)) {
      console.warn("missing", file);
      continue;
    }
    const base = file.replace(/\.(jpe?g|png)$/i, "");
    for (const w of job.widths) tasks.push(encode(src, base, w));
  }
}

await Promise.all(tasks);
console.log("done", tasks.length, "encodes");
