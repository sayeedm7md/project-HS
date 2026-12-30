# Flight replay

Open `flight_replay.html` in any browser. It works offline. Every position, angle and force comes from a simulation log; the aircraft shape is drawn from the same dimensions the simulation uses.

To rebuild: `python make_replay.py` packs the logs into the page. `bundle.js` is `main.js` with three.js 0.170 (MIT licence, text in `THREE_LICENSE.txt`), made with `npx esbuild main.js --bundle --minify --format=esm --outfile=bundle.js`.
