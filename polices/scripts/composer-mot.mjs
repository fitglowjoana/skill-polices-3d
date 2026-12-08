#!/usr/bin/env node
// Compose un mot à partir d'un alphabet 3D généré par IA (une image par lettre, fond blanc).
//
//   node composer-mot.mjs <dossier-lettres> "MOT" sortie.png [--hauteur 400] [--espace 0.06]
//
// Chaque lettre : <dossier>/<LETTRE>.png (ou .jpg, .webp). Le fond blanc est rendu transparent,
// les bords blancs sont rognés, les lettres sont mises à la même hauteur et posées côte à côte.
// Besoin : ffmpeg. Aucun service en ligne.

import fs from "node:fs";
import os from "node:os";
import path from "node:path";
import { spawnSync } from "node:child_process";

const [dossier, mot, sortie] = process.argv.slice(2);
if (!dossier || !mot || !sortie) {
  console.error('Usage : node composer-mot.mjs <dossier-lettres> "MOT" sortie.png [--hauteur 400] [--espace 0.06]');
  process.exit(1);
}
const opt = (n, d) => { const i = process.argv.indexOf(`--${n}`); return i > 0 ? Number(process.argv[i + 1]) : d; };
const H = opt("hauteur", 400);
const ESPACE = Math.round(H * opt("espace", 0.06));
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), "mot-"));
const ff = (args) => {
  const r = spawnSync("ffmpeg", ["-v", "error", "-y", ...args], { encoding: "utf8" });
  if (r.status !== 0) throw new Error(r.stderr);
};
const trouver = (l) => {
  for (const ext of [".png", ".jpg", ".jpeg", ".webp", ".jfif"]) {
    const f = path.join(dossier, l + ext);
    if (fs.existsSync(f)) return f;
  }
  return null;
};

const morceaux = [];
[...mot.toUpperCase()].forEach((l, i) => {
  const sortieL = path.join(tmp, `${String(i).padStart(2, "0")}.png`);
  if (l === " ") {
    ff(["-f", "lavfi", "-i", `color=c=black@0.0:s=${Math.round(H * 0.35)}x${H},format=rgba`, "-frames:v", "1", sortieL]);
  } else {
    const f = trouver(l);
    if (!f) throw new Error(`Lettre manquante : ${l} (attendu ${path.join(dossier, l + ".png")})`);
    // Blanc → transparent, puis rognage des bords vides, puis même hauteur pour toutes les lettres.
    const detour = path.join(tmp, `d${i}.png`);
    ff(["-i", f, "-vf", "format=rgba,colorkey=0xFFFFFF:0.12:0.08", detour]);
    // Zone utile : on inverse l'image (fond blanc → noir) pour que bbox trouve la lettre.
    const r = spawnSync("ffmpeg", ["-i", f, "-vf", "format=gray,negate,bbox=min_val=40", "-f", "null", "-"], { encoding: "utf8" });
    const m = [...r.stderr.matchAll(/x1:(\d+) x2:(\d+) y1:(\d+) y2:(\d+)/g)].at(-1);
    const crop = m ? `crop=${+m[2] - +m[1] + 1}:${+m[4] - +m[3] + 1}:${m[1]}:${m[3]},` : "";
    ff(["-i", detour, "-vf", `${crop}scale=-2:${H}`, sortieL]);
  }
  morceaux.push(sortieL);
});

// Côte à côte avec un petit espace.
const entrees = morceaux.flatMap((f) => ["-i", f]);
const pads = morceaux.map((_, i) => `[${i}]pad=iw+${i < morceaux.length - 1 ? ESPACE : 0}:ih:0:0:color=black@0.0[p${i}]`).join(";");
const pile = morceaux.map((_, i) => `[p${i}]`).join("") + `hstack=inputs=${morceaux.length}`;
ff([...entrees, "-filter_complex", morceaux.length > 1 ? `${pads};${pile}` : "[0]copy", sortie]);
fs.rmSync(tmp, { recursive: true, force: true });
console.log(`✓ ${sortie} : « ${mot} », ${morceaux.length} lettres, ${H} px de haut`);
