// Usage: node positions.js VIEWER.html TABLE.json OUT.json : positions of the page on the grid of the Paper II table, and the numerical signs on all path frames
const { chromium } = require('playwright'), fs = require('fs'), path = require('path');
(async () => { const b = await chromium.launch(), p = await b.newPage(); await p.goto('file://' + path.resolve(process.argv[2])); const t = JSON.parse(fs.readFileSync(process.argv[3]));
  const r = await p.evaluate(([ys, zs]) => { const V = window.__viewer, o = { table: [], frames: { compared: 0, different: [] } };
    ys.forEach((y, i) => zs.forEach((z, j) => { const c = V.classify(y, z); if (c.status !== 'outside') { const q = V.points(y, z, c); o.table.push([i, j, y, z, c.status, q.y ? q.y.r : null, q.x ? q.x.r : null, c.Ny, c.Nx]); } }));
    for (let k = 1; k < V.PATHS.length; k++) for (let i = 0; i <= 1000; i += 2) { const [y, z] = V.PATHS[k].at(i/1000), c = V.classify(y, z), ly = [y, 1, z], lx = [1, y, z]; [[c.s.Ay, 1e-3, ly], [c.s.Ty, 1 - 1e-7, ly], [c.s.Ax, 1e-3, lx], [c.s.Tx, 1 - 1e-7, lx]].forEach(([s, r, l], m) => { if (s) { o.frames.compared++; if (Math.sign(V.slope(r, l)) !== s) o.frames.different.push([k, i, m]); } }); }
    return o; }, [t.ys.map(v => Math.round(v*60)/60 > 1 ? 1 : Math.round(v*60)/60), t.zs]);
  fs.writeFileSync(process.argv[4], JSON.stringify(r)); await b.close(); })();
