#!/usr/bin/env node
/**
 * Render the README screenshots from the built deck.
 *
 * Usage:
 *   npm install --no-save puppeteer
 *   node scripts/screenshots.mjs
 *
 * Writes PNGs into assets/. Set PUPPETEER_EXECUTABLE_PATH to use an installed
 * Chrome instead of downloading Chromium.
 */

import { mkdir } from "node:fs/promises";
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "..");
const assets = resolve(root, "assets");

const SHOTS = [
  { file: "screenshot-title.png", page: "index.html", slide: 1 },
  { file: "screenshot-pathways.png", page: "index.html", slide: 5 },
  { file: "screenshot-evidence.png", page: "index.html", slide: 14 },
  { file: "screenshot-manager.png", page: "index.html", slide: 1, menu: true },
  { file: "preview-swiss-modern.png", page: "previews/swiss-modern.html", slide: 1 },
  { file: "preview-paper-ink.png", page: "previews/paper-ink.html", slide: 1 },
  { file: "preview-scientific-dark.png", page: "previews/scientific-dark.html", slide: 1 },
];

let puppeteer;
try {
  puppeteer = (await import("puppeteer")).default;
} catch {
  console.error("Puppeteer is not installed. Run: npm install --no-save puppeteer");
  process.exit(2);
}

await mkdir(assets, { recursive: true });

const launchOptions = { headless: "new" };
if (process.env.PUPPETEER_EXECUTABLE_PATH) {
  launchOptions.executablePath = process.env.PUPPETEER_EXECUTABLE_PATH;
} else {
  launchOptions.channel = "chrome";
}

const browser = await puppeteer.launch(launchOptions);
try {
  const page = await browser.newPage();
  await page.setViewport({ width: 1600, height: 900, deviceScaleFactor: 1 });
  for (const shot of SHOTS) {
    // The deck reads the hash once, at load, so navigate by loading the URL
    // with the hash already set rather than changing it afterwards.
    const url = pathToFileURL(resolve(root, shot.page)).href;
    await page.goto(url, { waitUntil: "load" });
    await new Promise((r) => setTimeout(r, 250));
    // Navigate with the keyboard: the deck reads a start-up hash, but loading
    // the same document with a different fragment is a same-document
    // navigation, so stepping forward is the reliable route.
    for (let i = 1; i < shot.slide; i++) {
      await page.keyboard.press("ArrowRight");
      await new Promise((r) => setTimeout(r, 60));
    }
    const at = await page.evaluate(
      () => document.querySelector(".slide.active")?.dataset.slideId ?? null
    );
    if (at === null) throw new Error("no active slide in " + shot.page);
    if (shot.menu) {
      await page.keyboard.press("e");
    }
    await new Promise((r) => setTimeout(r, 400));
    await page.screenshot({ path: resolve(assets, shot.file) });
    console.log("wrote assets/" + shot.file + "  (slide " + at + ")");
  }
} finally {
  await browser.close();
}
