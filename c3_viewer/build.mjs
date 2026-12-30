// Bundles main.js with three.js and data.json into 1 offline page. Usage: node build.mjs C4 FOLDER_WITH_NODE_MODULES
import {readFileSync, writeFileSync} from 'node:fs';
import {createRequire} from 'node:module';
import {join, resolve, dirname} from 'node:path';
import {fileURLToPath} from 'node:url';
const here = dirname(fileURLToPath(import.meta.url)), key = process.argv[2], lib = resolve(process.argv[3] ?? here), {buildSync} = createRequire(join(lib, 'x.js'))('esbuild');
const js = buildSync({entryPoints: [join(here, 'main.js')], bundle: true, minify: true, format: 'esm', write: false, nodePaths: [join(lib, 'node_modules')], legalComments: 'none', define: {DESIGN_KEY: JSON.stringify(key)}}).outputFiles[0].text;
const c3 = key == 'C3', read = f => JSON.parse(readFileSync(join(here, f), 'utf8')), land = read(c3 ? 'landing_distance.json' : `landing_distance_${key}.json`), data = read(c3 ? 'data.json' : `data_${key}.json`), w = data.what_if, fill = {KEY: key, KG: data.mass.toFixed(1), GONE: data.counts.all - data.counts.landed, BASE: Math.round(w.baseline.reserve_pct), DET: !c3 ? '' : Math.round(w.chosen_details.reserve_pct * 10) / 10, LEGS: !c3 ? '' : Math.round(w.photo_legs.reserve_pct), LEGM: w.photo_legs?.mass_added_g, LANDED: data.counts.landed, PAD: land.within_pad_1_5m, WORST: Math.round(land.worst_m), FULL: data.counts.full, DATA: JSON.stringify(data).replaceAll('</', '<\\/'), BUNDLE: js.replaceAll('</script', '<\\/script')};
if (!c3) { const a = read('../flight_sim/results/C4_compare_2000.json'), b = read('../flight_sim/results/C4_compare_4000.json');      // the 400 missions not used to choose the wing
  for (const [n, k] of [[3, 'w230'], [4, 'C4'], [5, 'w150s']]) Object.assign(fill, {['DR' + n]: a[k].med_hover_radius.toFixed(1), ['DN' + n]: a[k].down + b[k].down, ['FU' + n]: a[k].full + b[k].full, ['RE' + n]: Math.round(a[k].reserve)}); }
if (key == 'C5') { const a = read('../flight_sim/results/C5_fly_7000.json'), z = read('../flight_sim/results/C5_size.json').facts;      // the 400 missions not used to choose the legs
  for (const [n, k] of [['A', 'C4'], ['B', 'legs240']]) Object.assign(fill, {['DN' + n]: a[k].down, ['FELL' + n]: a[k].fell_over, ['UP' + n]: a[k].down_and_standing, ['FU' + n]: a[k].full, ['BO' + n]: a[k].full_and_standing, ['RE' + n]: Math.round(a[k].calm_reserve), ['TIP' + n]: Math.round(z[k].tip_angle_deg), ['WI' + n]: z[k].wind_that_tips_it.toFixed(1), ['MA' + n]: Math.round(z[k].mass_g)}); }
let html = readFileSync(join(here, 'template.html'), 'utf8').replace(/<!--(C\d)-->([^]*?)<!--\/\1-->\n/g, (_, k, t) => k == key ? t : ''); for (const k in fill) html = html.replaceAll(`/*${k}*/`, () => fill[k]);
writeFileSync(join(here, `HS-${key}.html`), html); console.log(`HS-${key}.html`, Math.round(html.length / 1024), 'KB');
