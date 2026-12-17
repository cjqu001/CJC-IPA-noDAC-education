#!/usr/bin/env node
/**
 * Export index.html to a 16:9 PDF, one slide per page.
 *
 * This is an optional convenience script. The deck itself needs nothing but a
 * browser; this only automates Print to PDF so the page size is exact.
 *
 * Usage:
 *   npm install --no-save puppeteer
 *   node scripts/export-pdf.mjs [input.html] [output.pdf]
 *
 * Defaults: index.html -> export/slides.pdf
 *
 * Puppeteer is NOT a dependency of this repository and is not committed. If it
 * is not installed, this script exits with a message and changes nothing.
 */

import { mkdir } from "node:fs/promises";
import { existsSync } from "node:fs";
import { dirname, resolve } from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, "..");

const input = resolve(root, process.argv[2] ?? "index.html");
const output = resolve(root, process.argv[3] ?? "export/slides.pdf");

if (!existsSync(input)) {
  console.error(`No such file: ${input}`);
  process.exit(1);
}

let puppeteer;
try {
  puppeteer = (await import("puppeteer")).default;
} catch {
  console.error(
    "Puppeteer is not installed. Run:\n" +
      "  npm install --no-save puppeteer\n" +
      "Point PUPPETEER_EXECUTABLE_PATH at an installed Chrome to skip the\n" +
      "Chromium download.\n" +
      "Or just open index.html and use the browser's own Print to PDF with\n" +
      "margins set to none and background graphics enabled."
  );
  process.exit(2);
}

await mkdir(dirname(output), { recursive: true });

// Use a locally installed Chrome when Puppeteer's own browser is not present.
const launchOptions = { headless: "new" };
if (process.env.PUPPETEER_EXECUTABLE_PATH) {
  launchOptions.executablePath = process.env.PUPPETEER_EXECUTABLE_PATH;
} else {
  launchOptions.channel = "chrome";
}

const browser = await puppeteer.launch(launchOptions);
try {
  const page = await browser.newPage();
  const problems = [];
  page.on("console", (m) => {
    if (m.type() === "error") problems.push(m.text());
  });
  page.on("pageerror", (e) => problems.push(String(e)));
  page.on("request", (r) => {
    const u = r.url();
    if (!u.startsWith("file:") && !u.startsWith("data:") && !u.startsWith("about:")) {
      problems.push(`External request: ${u}`);
    }
  });

  await page.goto(pathToFileURL(input).href, { waitUntil: "networkidle0" });
  await page.emulateMediaType("print");

  // 1920 x 1080 CSS pixels at 96 dpi = 20in x 11.25in.
  await page.pdf({
    path: output,
    width: "20in",
    height: "11.25in",
    printBackground: true,
    margin: { top: 0, right: 0, bottom: 0, left: 0 },
    preferCSSPageSize: true,
  });

  const slides = await page.$$eval(".slide", (els) => els.length);
  console.log(`Wrote ${output} (${slides} slides)`);
  if (problems.length) {
    console.error("\nProblems seen while rendering:");
    for (const p of problems) console.error(`  - ${p}`);
    process.exitCode = 3;
  }
} finally {
  await browser.close();
}
