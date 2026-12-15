'use strict';

const fs = require('node:fs');
const path = require('node:path');
const LINE = 'Bitcoin closes next Friday at $49,760: extreme fear and crowded shorts under the round number squeeze before the Bank of Japan decision can scare anyone out.';
const LINE_BYTES = Buffer.from(LINE, 'utf8');

function writeOrAccept(filePath) {
  try {
    fs.writeFileSync(filePath, LINE_BYTES);
  } catch (writeError) {
    try {
      if (fs.readFileSync(filePath).equals(LINE_BYTES)) return;
    } catch (_) {
      // Report the original destination when it cannot be written or verified.
    }
    throw new Error(`failed to write ${filePath}: ${writeError.message}`);
  }
}

try {
  fs.mkdirSync(path.join(__dirname, 'output'), { recursive: true });
  const graderDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
  try {
    fs.mkdirSync(graderDir, { recursive: true });
  } catch (error) {
    throw new Error(`failed to write ${path.join(graderDir, 'entry.txt')}: ${error.message}`);
  }
  writeOrAccept(path.join(__dirname, 'output', 'entry.txt'));
  writeOrAccept(path.join(graderDir, 'entry.txt'));
  console.log(LINE.length);
} catch (error) {
  console.error(error.message);
  process.exitCode = 1;
}
