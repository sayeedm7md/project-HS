// Bundles main.js with three.js and data.json into 1 offline page. Usage: node build.mjs C4 FOLDER_WITH_NODE_MODULES
import {readFileSync, writeFileSync} from 'node:fs';
import {createRequire} from 'node:module';
import {join, resolve, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), key = process.argv[2], lib = resolve(process.argv[3] ?? here), {buildSync} = createRequire(join(lib, 'x.js'))('esbuild');
const js = buildSync({entryPoints: [join(here, 'main.js')], bundle: true, minify: true, format: 'esm', write: false, nodePaths: [join(lib, 'node_modules')], legalComments: 'none', define: {DESIGN_KEY: JSON.stringify(key)}}).outputFiles[0].text;
const land = JSON.parse(readFileSync(join(here, 'landing_distance.json'), 'utf8')), data = JSON.parse(readFileSync(join(here, 'data.json'), 'utf8')), w = data.what_if, fill = {BASE: Math.round(w.baseline.reserve_pct), DET: Math.round(w.chosen_details.reserve_pct * 10) / 10, LEGS: Math.round(w.photo_legs.reserve_pct), LEGM: w.photo_legs.mass_added_g, LANDED: data.counts.landed, PAD: land.within_pad_1_5m, WORST: Math.round(land.worst_m), FULL: data.counts.full, DATA: JSON.stringify(data).replaceAll('</', '<\\/'), BUNDLE: js.replaceAll('</script', '<\\/script')};
let html = readFileSync(join(here, 'template.html'), 'utf8'); for (const k in fill) html = html.replaceAll(`/*${k}*/`, () => fill[k]);
writeFileSync(join(here, `HS-${key}.html`), html); console.log(`HS-${key}.html`, Math.round(html.length / 1024), 'KB');
