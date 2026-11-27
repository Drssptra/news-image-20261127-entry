// THE WORLD TODAY — one-image summary of world news, Friday 27 November 2026.
// Node 22, standard library only, no network. Writes the poster to
// $MAKEFUN_OUTPUT_DIR/entry.png (default /output/entry.png).
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
