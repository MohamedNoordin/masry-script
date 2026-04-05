#!/usr/bin/env node

import fs from "fs";
import path from "path";

const args = process.argv.slice(2);

if (!args.length) {
  console.error("Usage: npx demasrify <input-file|directory> [-d dict.json] [-o output-dir]");
  process.exit(1);
}

let inputPath = null;
let dictPath = "./dictionaries/js.json";
let outputPath = null;

for (let i = 0; i < args.length; i++) {
  const arg = args[i];
  if (!inputPath && !arg.startsWith("-")) inputPath = arg;
  else if (arg === "-d") dictPath = args[++i];
  else if (arg === "-o") outputPath = args[++i];
  else {
    console.error("Usage: npx demasrify <input-file|directory> [-d dict.json] [-o output-dir]");
    process.exit(1);
  }
}

if (!inputPath) {
  console.error("Error: No input file or directory provided.");
  process.exit(1);
}

// --- Set default output ---
const stats = fs.statSync(inputPath);
if (!outputPath) {
  outputPath = stats.isFile() ? "output.js" : "output_dir";
}

// --- Load dictionary and invert it ---
const originalDict = JSON.parse(fs.readFileSync(dictPath, "utf-8"));
const invertedDict = Object.fromEntries(
  Object.entries(originalDict).map(([k, v]) => [v, k])
);

// --- Build regex from dictionary values ---
const escapedValues = Object.keys(invertedDict)
  .sort((a, b) => b.length - a.length)
  .map(v => v.replace(/[.*+?^${}()|[\]\\]/g, "\\$&"));
const regex = new RegExp(escapedValues.join("|"), "g");

// --- Regex for masking comments and strings ---
const commentRegex = /\/\/.*|\/\*[\s\S]*?\*\//g;
const stringRegex = /(["'`])(?:\\.|(?!\1).)*\1/g;

// --- Get files to process ---
let filesToProcess = [];
if (stats.isDirectory()) filesToProcess = getFilesRecursively(inputPath);
else if (stats.isFile()) filesToProcess.push(inputPath);
else {
  console.error("Input path is neither a file nor a directory.");
  process.exit(1);
}

// --- Process each file ---
for (const file of filesToProcess) {
  const text = fs.readFileSync(file, "utf-8");
  const masks = [];

  // Mask comments
  let textMasked = text.replace(commentRegex, match => {
    const key = `__MASK_${masks.length}__`;
    masks.push(match);
    return key;
  });

  // Mask strings
  textMasked = textMasked.replace(stringRegex, match => {
    const key = `__MASK_${masks.length}__`;
    masks.push(match);
    return key;
  });

  // Replace values with keys
  const resultMasked = textMasked.replace(regex, match => invertedDict[match] || match);

  // Restore masked comments and strings
  const result = resultMasked.replace(/__MASK_(\d+)__/g, (_, i) => masks[i]);

  // --- Determine output file path, mirroring the input tree ---
  let outFile;
  if (stats.isDirectory()) {
    const relative = path.relative(inputPath, file);
    outFile = path.join(outputPath, relative);
  } else {
    outFile = outputPath;
  }

  fs.mkdirSync(path.dirname(outFile), { recursive: true });
  fs.writeFileSync(outFile, result, "utf-8");
  console.log(`Processed: ${file} → ${outFile}`);
}

console.log("All files processed.");

function getFilesRecursively(dir) {
  let results = [];
  const list = fs.readdirSync(dir, { withFileTypes: true });
  for (const file of list) {
    const fullPath = path.join(dir, file.name);
    if (file.isDirectory()) results = results.concat(getFilesRecursively(fullPath));
    else results.push(fullPath);
  }
  return results;
}