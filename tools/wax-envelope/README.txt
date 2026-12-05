Wax envelope source (Originkit WaxEnvelope, adapted to plain JS with a crescent ornament).
Rebuild: npm i three@0.170 esbuild && npx esbuild mount.ts --bundle --minify --format=iife --outfile=../../assets/js/wax-envelope.js
Text on the letter can be changed with data-heading, data-names, data-note... attributes on the [data-wax-envelope] div in index.html.
