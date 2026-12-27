// Usage: node browser_check.js VIEWER.html CASES.json OUT_DIR   (Playwright + Chromium, offline).  Writes page_answers.json (large), browser_check.json, screens/
const { chromium } = require('playwright'), path = require('path'), fs = require('fs');
(async () => {
  const file = 'file://' + path.resolve(process.argv[2]), cases = JSON.parse(fs.readFileSync(process.argv[3])), out = process.argv[4], tmp = process.argv[5];
  const browser = await chromium.launch(), rep = { requests_other_than_the_file: [], console_errors: [] };
  const open = async (o) => { const c = await browser.newContext({ offline: true, ...o }), p = await c.newPage(); p.on('request', r => { if (r.url() !== file) rep.requests_other_than_the_file.push(r.url()); }); p.on('console', m => { if (m.type() === 'error') rep.console_errors.push(m.text()); }); p.on('pageerror', e => rep.console_errors.push(String(e))); await p.goto(file); await p.waitForTimeout(300); return p; };
  let p = await open({ viewport: { width: 1280, height: 900 }, deviceScaleFactor: 2 });
  // 1. answers of the page for every case and every frame of every path
  const answers = await p.evaluate(cases => {
    const V = window.__viewer, S = V.S, ans = (y, z) => { const r = {}; for (const l of ['ja', 'en']) { S.lang = l; const d = V.describe(y, z), c = d.c, pt = V.points(y, z, c); Object.assign(r, { y, z, status: c.status, row: c.row, Ny: c.Ny, Nx: c.Nx, N: c.N === Infinity ? 'circle' : c.N, centre: c.centre, [l]: d.lines, ['big_' + l]: d.big, py: pt.y || null, px: pt.x || null }); } return r; };
    const o = { cases: cases.map(c => ans(c.y, c.z)), frames: [] };
    for (let k = 1; k < V.PATHS.length; k++) for (let i = 0; i <= 1000; i++) o.frames.push({ path: k, i, ...ans(...V.PATHS[k].at(i / 1000)) });
    S.lang = 'ja'; return o;
  }, cases);
  // 2. double precision against the ledger on a grid of D: sign of the slope next to the centre and next to the pole
  answers.grid = await p.evaluate(() => { const V = window.__viewer, o = []; for (let i = 0; i <= 88; i++) for (let j = 0; j <= 80; j++) { const y = 5/16 + 11/16*i/88, z = 1 + j/16, c = V.classify(y, z), ly = [y, 1, z], lx = [1, y, z]; o.push([y, z, c.s.Ay, c.s.Ty, c.s.Ax, c.s.Tx, V.slope(1e-3, ly), V.slope(1 - 1e-7, ly), V.slope(1e-3, lx), V.slope(1 - 1e-7, lx)]); } return o; });
  fs.writeFileSync(path.join(tmp, 'page_answers.json'), JSON.stringify(answers));
  // 3. outside D
  rep.outside_D = await p.evaluate(() => [[.3, 3], [.26, 1], [.8, 6.2]].map(([y, z]) => { const V = window.__viewer, d = V.describe(y, z); return [y, z, d.c.status, d.big, Object.keys(V.points(y, z, d.c)).length]; }));
  rep.flow_layer_drawn = await p.evaluate(() => window.__viewer.LAYERS.filter(l => l.id === 'flow')[0].available());
  // 4. controls with the mouse
  const st = () => p.evaluate(() => { const S = window.__viewer.S; return { y: S.y, z: S.z, yaw: S.yaw, pitch: S.pitch, zoom: S.zoom, vol: S.vol, out: S.out, t: S.t, path: S.path, playing: S.playing, big: document.querySelector('#num b').textContent }; });
  const shot = async (n) => { await p.waitForTimeout(200); await p.screenshot({ path: path.join(out, 'screens', n), fullPage: true }); };
  const box = async id => p.locator(id).boundingBox(), D = {};
  let b = await box('#map'); await p.mouse.move(b.x + b.width*.8, b.y + b.height*.6); await p.mouse.down(); await p.mouse.move(b.x + b.width*.3, b.y + b.height*.4, { steps: 5 }); await p.mouse.up(); await p.waitForTimeout(80); D.map_drag = await st();
  const edge = await p.evaluate(() => { const g = window.__viewer.geo(), r = document.getElementById('map').getBoundingClientRect(); return [r.x + g.X(1) - 4, r.y + g.Y(3)]; }); await p.mouse.click(...edge); await p.waitForTimeout(80); D.click_next_to_edge_y1 = await st();
  b = await box('#view'); const v0 = await st(); await p.mouse.move(b.x + 200, b.y + 200); await p.mouse.down(); await p.mouse.move(b.x + 300, b.y + 240, { steps: 4 }); await p.mouse.up(); await p.mouse.wheel(0, -300); await p.waitForTimeout(80); const v1 = await st(); D.view_drag_and_wheel = { yaw: [v0.yaw, v1.yaw], pitch: [v0.pitch, v1.pitch], zoom: [v0.zoom, v1.zoom] };
  await p.click('#vReset'); await p.fill('#iy', '0.63'); await p.press('#iy', 'Enter'); await p.fill('#iz', '2.31'); await p.press('#iz', 'Enter'); await p.waitForTimeout(80); D.typed = await st();
  await p.selectOption('#path', '2'); await p.click('#play'); await p.waitForTimeout(700); const run = await st(); await p.click('#play'); const s1 = await st(); await p.waitForTimeout(200); const s2 = await st(); D.play = { running: run.playing, t: run.t, stopped: !s2.playing && s1.t === s2.t };
  D.stops = await p.evaluate(() => [...document.querySelectorAll('#stops button')].map(x => { x.click(); window.__viewer.render(); return [x.textContent, window.__viewer.S.y, window.__viewer.S.z, document.querySelector('#num b').textContent]; }));
  rep.desktop = D;
  // 5. pictures
  await p.selectOption('#path', '0'); const set = (y, z) => p.evaluate(([y, z]) => window.__viewer.setShape(y, z), [y, z]);
  await set(.9, 3); await shot('desktop_ja.png'); await p.click('#bEn'); await shot('desktop_en.png'); await p.click('#bJa');
  await set(1, 3); await shot('desktop_ja_circle.png'); await set(.9, 3); await p.click('#bOut'); await shot('desktop_ja_outside_disk.png'); await p.click('#bOut');
  await p.selectOption('#path', '2'); await p.evaluate(() => [...document.querySelectorAll('#stops button')][1].click()); await shot('desktop_ja_pair_returns.png'); await p.selectOption('#path', '0');
  await set(.748, 3); await shot('desktop_ja_near_boundary.png');
  rep.horizontal_scroll_desktop = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  // 6. phone: real touch events
  p = await open({ viewport: { width: 390, height: 844 }, deviceScaleFactor: 2, isMobile: true, hasTouch: true });
  const cdp = await p.context().newCDPSession(p), touch = (type, pts) => cdp.send('Input.dispatchTouchEvent', { type, touchPoints: pts.map(([x, y], id) => ({ x, y, id })) }), P = {};
  await p.waitForTimeout(200); await p.screenshot({ path: path.join(out, 'screens', 'phone_ja.png') }); await p.screenshot({ path: path.join(out, 'screens', 'phone_ja_full.png'), fullPage: true });
  b = await box('#map'); const a0 = await st(); await touch('touchStart', [[b.x + 250, b.y + 120]]); for (let k = 1; k <= 5; k++) await touch('touchMove', [[b.x + 250 - 30*k, b.y + 120 + 5*k]]); await touch('touchEnd', []); await p.waitForTimeout(80); const a1 = await st(); P.map = { from: [a0.y, a0.z, a0.big], to: [a1.y, a1.z, a1.big] };
  b = await box('#view'); const cx = b.x + b.width/2, cyy = b.y + b.height/2; await touch('touchStart', [[cx, cyy]]); for (let k = 1; k <= 5; k++) await touch('touchMove', [[cx + 12*k, cyy + 5*k]]); await touch('touchEnd', []); await p.waitForTimeout(80); const a2 = await st(); P.rotate = { yaw: [a1.yaw, a2.yaw], pitch: [a1.pitch, a2.pitch] };
  await touch('touchStart', [[cx - 30, cyy], [cx + 30, cyy]]); for (let k = 1; k <= 5; k++) await touch('touchMove', [[cx - 30 - 8*k, cyy], [cx + 30 + 8*k, cyy]]); await touch('touchEnd', []); await p.waitForTimeout(80); const a3 = await st(); P.pinch = { zoom: [a2.zoom, a3.zoom], page_scrolled: await p.evaluate(() => scrollY) };
  rep.phone_touch = P; await p.tap('#bEn'); await p.evaluate(() => { const V = window.__viewer; V.setShape(.9, 3); V.S.zoom = 1; V.S.yaw = .72; V.S.pitch = .42; V.render(); }); await p.waitForTimeout(150); await p.evaluate(() => scrollTo(0, 0)); await p.screenshot({ path: path.join(out, 'screens', 'phone_en.png') });
  rep.horizontal_scroll_phone = await p.evaluate(() => document.documentElement.scrollWidth > innerWidth);
  await browser.close(); fs.writeFileSync(path.join(out, 'browser_check.json'), JSON.stringify(rep, null, 1)); console.log(JSON.stringify(rep, null, 1));
})();
