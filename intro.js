/* 强纶官网 · 进站动画 v8（2026.12.18 重做，3 个方向预览）
   micro：SEM 显微镜头穿过金属纤维丛，纤维加捻成线，碎成光点汇聚成 logo
   grid ：闪电击中金属纤维织网，电流沿纤维传导，电磁波被网吸收，网格节点汇聚成 logo
   heat ：炽热金属棒里拉出千丝，由白热冷却成银色，最后汇聚成 logo
   每段约 3.8 秒；点击 / 按键 / 滚轮 / “跳过”可跳过 */
(function () {
  'use strict';
  function cl(t) { return t < 0 ? 0 : t > 1 ? 1 : t; }
  function eo3(t) { t = cl(t); return 1 - (1 - t) * (1 - t) * (1 - t); }
  function eio(t) { t = cl(t); return t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2; }
  function rnd(a, b) { return a + Math.random() * (b - a); }
  var TAU = Math.PI * 2;
  var TCONV = 2.0, FLY = 0.55, SPREAD = 0.25, TNAME = 2.72, TEND = 3.85;

  function sprite(rgb) {
    var c = document.createElement('canvas'); c.width = c.height = 64;
    var g = c.getContext('2d'), r = g.createRadialGradient(32, 32, 0, 32, 32, 32);
    r.addColorStop(0, 'rgba(' + rgb + ',1)'); r.addColorStop(.22, 'rgba(' + rgb + ',.5)'); r.addColorStop(1, 'rgba(' + rgb + ',0)');
    g.fillStyle = r; g.fillRect(0, 0, 64, 64); return c;
  }

  function run(el, mode, opt) {
    opt = opt || {};
    var cv = el.querySelector('canvas'), cx = cv.getContext('2d');
    var stepEl = el.querySelector('.qi-step');
    var W, H, dpr = Math.min(2, window.devicePixelRatio || 1), mobile, L = {};
    var done = false, raf, tm = [], T0 = 0;
    var LT = !!opt.light, ADD = LT ? 'source-over' : 'lighter';
    if (LT) el.classList.add('qi-light');
    var BG = opt.bg || '';
    if (BG) { el.classList.add('qi-photo'); el.style.backgroundImage = 'url("' + BG + '")'; }
    var SPW = sprite(LT ? '255,196,0' : '255,255,255'), SPC = sprite(LT ? '255,170,0' : '110,220,255'), SPO = sprite('255,150,50'), SPR = sprite('255,40,55');

    function size() {
      W = innerWidth; H = innerHeight; mobile = W < 760;
      cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr);
      cv.style.width = W + 'px'; cv.style.height = H + 'px';
      var narrow = W < 600, fs = Math.max(22, Math.min(52, W / 17)), r = Math.max(76, Math.min(128, W / 11));
      var nameH = narrow ? fs * 2.5 : fs * 1.25, total = r + fs * .9 + nameH + fs * 2.2;
      var top = H / 2 - total / 2 - H * .04;
      L = { fs: fs, r: r, ly: top + r / 2, ty: top + r + fs * .9 + nameH / 2, sy: top + r + fs * .9 + nameH + fs * .45, hm: mobile ? 18 : 34 };
      el.classList.toggle('qi-narrow', narrow);
      var s = el.style;
      s.setProperty('--qlr', r + 'px'); s.setProperty('--qly', L.ly + 'px'); s.setProperty('--qty', L.ty + 'px');
      s.setProperty('--qfs', fs + 'px'); s.setProperty('--qsy', L.sy + 'px'); s.setProperty('--qhm', L.hm + 'px');
    }
    size();

    /* ---------------- 场景 1：SEM 微观穿梭 ---------------- */
    function sceneMicro() {
      var n = mobile ? 110 : 230, K = mobile ? 26 : 44, F = [], D = [], X = 3400, Ys = 1500, f;
      for (var i = 0; i < n; i++) {
        var u = Math.random() * 2 - 1;
        F.push({ y: (u < 0 ? -1 : 1) * Math.pow(Math.abs(u), 1.2) * Ys, z: rnd(60, 3000), a: rnd(15, 70), fr: rnd(.5, 1.4), ph: rnd(0, TAU),
          g: Math.random() < .1, w: rnd(.7, 1.4), sp: rnd(.25, .6) * (Math.random() < .5 ? -1 : 1), gp: Math.random() });
      }
      for (i = 0; i < (mobile ? 110 : 240); i++) D.push({ x: rnd(-1800, 1800), y: rnd(-1100, 1100), z: rnd(0, 3300), s: rnd(.6, 1.8) });
      function cam(t) { return -1300 + 2300 * eio(t / 2.0); }
      function rot(t) { return -.32 + .42 * eio(t / 2.0); }
      function gath(t) { return eio((t - 1.0) / .85); }
      var o = [0, 0];
      function pt(q, x, t, out) {
        var g = gath(t), cz = cam(t), ang = x * .0012 + q.ph + t * 5, R = 70;
        var y = q.y * (1 - g) + g * R * Math.sin(ang) + q.a * Math.sin(x * .0016 * q.fr + q.ph + t * .7) * (1 - g);
        var z = q.z * (1 - g) + g * (cz + 1100 + R * Math.cos(ang));
        var r = rot(t), c = Math.cos(r), s = Math.sin(r), xr = x * c - y * s, yr = x * s + y * c, dz = z - cz;
        out[0] = W / 2 + xr * f / dz; out[1] = H / 2 + yr * f / dz; return dz;
      }
      return {
        n: mobile ? 420 : 900,
        pc: LT ? ['70,80,96', '200,140,0', '255,180,0'] : ['235,242,255', '160,200,255', '255,214,120'],
        hud: 'SEM \u00b7 MICRO VIEW',
        steps: [[.15, ['01', '微观', '一根金属丝，拉成微米级纤维']], [1.05, ['02', '加捻', '千万根纤维，捻成一根金属纤维线']]],
        draw: function (t, k) {
          f = Math.max(W, H * 1.3) * .85;
          var cz = cam(t), g = gath(t), cz0 = cam(t - .035);
          var bg = cx.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, Math.max(W, H) * .7);
          bg.addColorStop(0, (LT ? 'rgba(255,212,0,' : 'rgba(40,70,140,') + (.22 * k) + ')'); bg.addColorStop(1, 'rgba(0,0,0,0)');
          cx.fillStyle = bg; cx.fillRect(0, 0, W, H);
          /* 漂浮微粒（带运动拖影） */
          cx.globalCompositeOperation = ADD; cx.lineCap = 'round';
          for (var i = 0; i < D.length; i++) {
            var d = D[i], dz = d.z - cz, dz0 = d.z - cz0; if (dz < 30) continue;
            var sx = W / 2 + d.x * f / dz, sy = H / 2 + d.y * f / dz, px = W / 2 + d.x * f / dz0, py = H / 2 + d.y * f / dz0;
            cx.strokeStyle = (LT ? 'rgba(150,110,20,' : 'rgba(190,215,255,') + (cl(1.1 - dz / 3300) * .55 * k).toFixed(3) + ')';
            cx.lineWidth = Math.min(4, d.s * f / dz * 1.6);
            cx.beginPath(); cx.moveTo(px, py); cx.lineTo(sx, sy); cx.stroke();
          }
          /* 纤维：远的先画，近的压在上面；本体 + 高光条 + 流动反光 */
          var ord = [];
          for (i = 0; i < n; i++) ord.push([F[i].z * (1 - g) + g * (cz + 1100) - cz, i]);
          ord.sort(function (a, b) { return b[0] - a[0]; });
          for (var m = 0; m < n; m++) {
            var dzm = ord[m][0], q = F[ord[m][1]]; if (dzm < 40) continue;
            var lw = 7 * q.w * f / dzm, al = cl(1.15 - dzm / 3200) * k;
            if (lw > 4) al *= Math.pow(4 / lw, .85);
            lw = Math.min(lw, 70); if (al < .01) continue;
            var p = new Path2D(), x0, y0, x1, y1, first = true;
            for (var j = 0; j < K; j++) {
              var x = -X + 2 * X * j / (K - 1);
              if (pt(q, x, t, o) < 25) { first = true; continue; }
              if (first) { p.moveTo(o[0], o[1]); x0 = o[0]; y0 = o[1]; first = false; } else p.lineTo(o[0], o[1]);
              x1 = o[0]; y1 = o[1];
            }
            if (x0 === undefined) continue;
            cx.globalCompositeOperation = 'source-over';
            cx.strokeStyle = 'rgba(' + (q.g ? (LT ? '196,140,10' : '118,92,44') : (LT ? '92,102,118' : '88,100,122')) + ',' + (al * .95).toFixed(3) + ')';
            cx.lineWidth = lw; cx.stroke(p);
            cx.globalCompositeOperation = ADD;
            var gp = ((q.gp + t * q.sp) % 1 + 1) % 1, gr = cx.createLinearGradient(x0, y0, x1, y1), hl = q.g ? '255,232,160' : (LT ? '250,252,255' : '225,236,255');
            gr.addColorStop(0, 'rgba(' + hl + ',' + (al * .22) + ')');
            gr.addColorStop(Math.max(0, gp - .09), 'rgba(' + hl + ',' + (al * .22) + ')');
            gr.addColorStop(gp, 'rgba(255,255,255,' + Math.min(1, al * 1.1) + ')');
            gr.addColorStop(Math.min(1, gp + .09), 'rgba(' + hl + ',' + (al * .22) + ')');
            gr.addColorStop(1, 'rgba(' + hl + ',' + (al * .22) + ')');
            cx.strokeStyle = gr; cx.lineWidth = Math.max(.6, lw * .3);
            cx.save(); cx.translate(0, -lw * .2); cx.stroke(p); cx.restore();
          }
          /* 加捻成线后，线芯发光 */
          if (g > .2) {
            cx.globalCompositeOperation = ADD;
            var gl = cx.createLinearGradient(0, -170, 0, 170);
            var gc = LT ? '255,200,0' : '150,190,255'; gl.addColorStop(0, 'rgba(' + gc + ',0)'); gl.addColorStop(.5, 'rgba(' + gc + ',' + (.18 * g * k) + ')'); gl.addColorStop(1, 'rgba(' + gc + ',0)');
            cx.save(); cx.translate(W / 2, H / 2); cx.rotate(rot(t)); cx.fillStyle = gl; cx.fillRect(-W, -170, W * 2, 340); cx.restore();
          }
          /* SEM 取景：准星、四角框、扫描线、比例尺、放大倍数 */
          cx.globalCompositeOperation = 'source-over';
          var ha = .55 * k, rr = mobile ? 18 : 26;
          cx.strokeStyle = (LT ? 'rgba(40,40,50,' : 'rgba(255,255,255,') + ha + ')'; cx.lineWidth = 1;
          cx.save(); cx.translate(W / 2, H / 2); cx.rotate(t * .8);
          for (var a = 0; a < 4; a++) { cx.beginPath(); cx.arc(0, 0, rr, a * TAU / 4 + .25, (a + 1) * TAU / 4 - .25); cx.stroke(); }
          cx.restore();
          cx.beginPath(); cx.moveTo(W / 2 - rr - 12, H / 2); cx.lineTo(W / 2 - rr - 4, H / 2); cx.moveTo(W / 2 + rr + 4, H / 2); cx.lineTo(W / 2 + rr + 12, H / 2); cx.stroke();
          var bw = Math.min(W, H) * .32, bh = bw * .62, bl = 16;
          [[-1, -1], [1, -1], [-1, 1], [1, 1]].forEach(function (s) {
            var bx = W / 2 + s[0] * bw, by = H / 2 + s[1] * bh;
            cx.beginPath(); cx.moveTo(bx - s[0] * bl, by); cx.lineTo(bx, by); cx.lineTo(bx, by - s[1] * bl); cx.stroke();
          });
          var sl = ((t * .75) % 1) * H, sg = cx.createLinearGradient(0, sl - 60, 0, sl + 60);
          var sc = LT ? '255,190,0' : '160,200,255'; sg.addColorStop(0, 'rgba(' + sc + ',0)'); sg.addColorStop(.5, 'rgba(' + sc + ',' + ((LT ? .14 : .06) * k) + ')'); sg.addColorStop(1, 'rgba(' + sc + ',0)');
          cx.fillStyle = sg; cx.fillRect(0, sl - 60, W, 120);
          cx.fillStyle = (LT ? 'rgba(40,40,50,' : 'rgba(255,255,255,') + ha + ')';
          cx.font = '500 11px "JetBrains Mono",ui-monospace,Menlo,Consolas,monospace'; cx.textBaseline = 'middle';
          var mag = Math.round(200 * Math.pow(25, eio(t / 2.0)) / 10) * 10;
          cx.textAlign = 'right'; cx.fillText('\u00d7' + mag + '  \u00b7  WD 8.2mm  \u00b7  15kV', W - L.hm, L.hm + 26);
          if (!mobile) {
            var sbw = 90, sbx = L.hm, sby = H - L.hm - 34;
            cx.fillRect(sbx, sby, sbw, 2); cx.fillRect(sbx, sby - 4, 1, 10); cx.fillRect(sbx + sbw - 1, sby - 4, 1, 10);
            cx.textAlign = 'left'; cx.fillText((mag < 1000 ? '100' : '10') + ' \u03bcm', sbx + sbw + 10, sby + 1);
          }
        },
        src: function (i, t, out) {
          f = Math.max(W, H * 1.3) * .85;
          var q = F[i % n], xw = (((i * .618034) % 1) * 2 - 1) * (W * .6) * 1100 / f;
          pt(q, xw, t, out);
        }
      };
    }

    /* ---------------- 场景 2：导电织网 ---------------- */
    function sceneGrid() {
      var G = mobile ? 17 : 27, S = 1000, sp = 2 * S / (G - 1), c = (G - 1) / 2, N = G * G, f;
      var act = new Float32Array(N), PX = new Float32Array(N), PY = new Float32Array(N), PR = new Float32Array(N);
      for (var j = 0; j < G; j++) for (var i = 0; i < G; i++) {
        var d = Math.hypot(i - c, j - c) / c;
        act[j * G + i] = .42 + d * .95 + rnd(0, .07);
        PR[j * G + i] = Math.hypot(-S + i * sp, -S + j * sp);
      }
      var SEG = [];
      for (j = 0; j < G; j++) for (i = 0; i < G - 1; i++) SEG.push(j * G + i, j * G + i + 1);
      for (i = 0; i < G; i++) for (j = 0; j < G - 1; j++) SEG.push(j * G + i, (j + 1) * G + i);
      var TR = 1.2, bolt = [], boltAt = -1;
      function proj(t) {
        f = Math.max(W, H) * .8;
        var e = eio(t / 2.0), ax = 1.08 - .32 * e, az = -.55 + .5 * e, Dd = 3300 - 800 * e;
        var ca = Math.cos(ax), sa = Math.sin(ax), cz = Math.cos(az), sz = Math.sin(az), tr = t - TR;
        for (var n2 = 0; n2 < N; n2++) {
          var x = -S + (n2 % G) * sp, y = -S + (n2 / G | 0) * sp, z = 0;
          if (tr > 0) { var front = tr * 1500; z = -45 * Math.sin(PR[n2] * .014 - tr * 20) * Math.exp(-Math.pow((PR[n2] - front) / 240, 2)) * cl(1.6 - tr); }
          var X2 = x * cz - y * sz, Y = x * sz + y * cz, Y2 = Y * ca - z * sa, Z2 = Y * sa + z * ca, dz = Dd + Z2;
          PX[n2] = W / 2 + X2 * f / dz; PY[n2] = H * .54 + Y2 * f / dz;
        }
      }
      var cen = (c | 0) * G + (c | 0);
      return {
        n: N,
        pc: LT ? ['240,160,0', '200,40,50', '70,80,96'] : ['120,230,255', '235,250,255', '170,150,255'],
        hud: 'CONDUCTIVE \u00b7 EMI SHIELD',
        steps: [[.35, ['01', '导电', '电流沿金属纤维传导']], [1.2, ['02', '屏蔽', '织成网，挡住电磁干扰']]],
        draw: function (t, k) {
          proj(t);
          var tr = t - TR, front = tr * 1500;
          cx.globalCompositeOperation = 'source-over';
          var bg = cx.createRadialGradient(W / 2, H * .55, 0, W / 2, H * .55, Math.max(W, H) * .7);
          bg.addColorStop(0, (LT ? 'rgba(255,212,0,' : 'rgba(20,60,110,') + (.3 * k) + ')'); bg.addColorStop(1, 'rgba(0,0,0,0)');
          cx.fillStyle = bg; cx.fillRect(0, 0, W, H);
          /* 底网 */
          cx.beginPath();
          for (var s = 0; s < SEG.length; s += 2) { cx.moveTo(PX[SEG[s]], PY[SEG[s]]); cx.lineTo(PX[SEG[s + 1]], PY[SEG[s + 1]]); }
          cx.strokeStyle = (LT ? 'rgba(70,78,92,' : 'rgba(150,165,190,') + ((LT ? .4 : .3) * k) + ')'; cx.lineWidth = 1; cx.stroke();
          /* 通电的纤维：按亮度分桶批量描边 */
          cx.globalCompositeOperation = ADD; cx.lineCap = 'round';
          var B = [[], [], [], [], []], heads = [];
          for (s = 0; s < SEG.length; s += 2) {
            var a = SEG[s], b = SEG[s + 1], ta = act[a], tb = act[b], nr = ta < tb ? a : b, fr = ta < tb ? b : a, tn = Math.min(ta, tb), tf = Math.max(ta, tb);
            if (t < tn) continue;
            var u = cl((t - tn) / (tf - tn + 1e-3)), lv = t < tf ? 1 : .22 + .78 * Math.exp(-(t - tf) * 3);
            if (tr > 0) lv += Math.exp(-Math.pow(((PR[a] + PR[b]) / 2 - front) / 130, 2)) * .9 * cl(1.5 - tr);
            var x2 = PX[nr] + (PX[fr] - PX[nr]) * u, y2 = PY[nr] + (PY[fr] - PY[nr]) * u;
            B[Math.min(4, (lv * 4.99) | 0)].push(PX[nr], PY[nr], x2, y2);
            if (u < 1) heads.push(x2, y2);
          }
          for (var q = 0; q < 5; q++) {
            if (!B[q].length) continue;
            cx.beginPath();
            for (var z = 0; z < B[q].length; z += 4) { cx.moveTo(B[q][z], B[q][z + 1]); cx.lineTo(B[q][z + 2], B[q][z + 3]); }
            cx.strokeStyle = (BG ? 'rgba(214,96,0,' : LT ? 'rgba(240,160,0,' : 'rgba(110,225,255,') + (((q + 1) / 5) * .9 * k).toFixed(3) + ')'; cx.lineWidth = LT ? 2.4 : 1.7; cx.stroke();
            if (q >= 3) { cx.strokeStyle = (LT ? 'rgba(255,252,235,' : 'rgba(255,255,255,') + (.7 * k) + ')'; cx.lineWidth = .8; cx.stroke(); }
          }
          var hs = mobile ? 10 : 14;
          for (z = 0; z < heads.length; z += 2) cx.drawImage(SPW, heads[z] - hs / 2, heads[z + 1] - hs / 2, hs, hs);
          for (var n2 = 0; n2 < N; n2++) {
            var dt = t - act[n2]; if (dt < 0 || dt > .35) continue;
            var ns = (LT ? 18 : 30) * (1 - dt / .35); cx.globalAlpha = LT ? k * .6 : k; cx.drawImage(SPC, PX[n2] - ns / 2, PY[n2] - ns / 2, ns, ns); cx.globalAlpha = 1;
          }
          /* 电磁波冲击：平面上的扩散环 */
          if (tr > 0 && tr < 1.3) {
            var ra = .7 * (1 - tr / 1.3) * k, e = eio(t / 2.0), ax = 1.08 - .32 * e, az = -.55 + .5 * e, Dd = 3300 - 800 * e;
            cx.beginPath();
            for (var w = 0; w <= 72; w++) {
              var an = w / 72 * TAU, x = Math.cos(an) * front, y = Math.sin(an) * front;
              var X2 = x * Math.cos(az) - y * Math.sin(az), Y = x * Math.sin(az) + y * Math.cos(az), Y2 = Y * Math.cos(ax), dz = Dd + Y * Math.sin(ax);
              if (dz < 50) continue;
              var sx = W / 2 + X2 * f / dz, sy = H * .54 + Y2 * f / dz;
              if (w) cx.lineTo(sx, sy); else cx.moveTo(sx, sy);
            }
            cx.strokeStyle = (LT ? 'rgba(220,40,50,' : 'rgba(200,170,255,') + ra + ')'; cx.lineWidth = 2; cx.stroke();
            cx.strokeStyle = (LT ? 'rgba(255,200,0,' : 'rgba(255,255,255,') + ra * .6 + ')'; cx.lineWidth = .8; cx.stroke();
          }
          /* 闪电击中中心 */
          if (t > .1 && t < .62) {
            if (t - boltAt > .045) {
              boltAt = t; bolt = [];
              var bx0 = W / 2 + rnd(-.08, .08) * W, by0 = -20, bx1 = PX[cen], by1 = PY[cen], segs = 16;
              for (w = 0; w <= segs; w++) {
                var uu = w / segs, jit = (w && w < segs) ? rnd(-1, 1) * Math.min(W, H) * .05 * Math.sin(uu * Math.PI) : 0;
                bolt.push(bx0 + (bx1 - bx0) * uu + jit, by0 + (by1 - by0) * uu + jit * .3);
              }
            }
            var grow = cl((t - .1) / .3), last = Math.max(2, Math.ceil(grow * (bolt.length / 2))), fade = t < .42 ? 1 : 1 - (t - .42) / .2;
            cx.beginPath(); cx.moveTo(bolt[0], bolt[1]);
            for (w = 1; w < last; w++) cx.lineTo(bolt[w * 2], bolt[w * 2 + 1]);
            cx.strokeStyle = (LT ? 'rgba(255,190,0,' : 'rgba(120,200,255,') + ((LT ? .4 : .28) * fade) + ')'; cx.lineWidth = 9; cx.stroke();
            if (LT) { cx.strokeStyle = 'rgba(235,120,0,' + fade + ')'; cx.lineWidth = 3.2; cx.stroke(); }
            cx.strokeStyle = 'rgba(255,252,240,' + fade + ')'; cx.lineWidth = LT ? 1.2 : 2; cx.stroke();
            var tx = bolt[(last - 1) * 2], ty = bolt[(last - 1) * 2 + 1];
            cx.drawImage(SPC, tx - 40, ty - 40, 80, 80);
          }
          if (t > .4 && t < .75) { cx.fillStyle = (LT ? 'rgba(255,255,255,' : 'rgba(150,215,255,') + ((LT ? .6 : .28) * (1 - (t - .4) / .35)) + ')'; cx.fillRect(0, 0, W, H); }
          cx.globalCompositeOperation = 'source-over';
        },
        src: function (i, t, out) { proj(t); var n2 = i % N; out[0] = PX[n2]; out[1] = PY[n2]; }
      };
    }

    /* ---------------- 场景 3：高温拉丝 ---------------- */
    function sceneHeat() {
      var M = mobile ? 70 : 150, K = mobile ? 18 : 24, F = [], SP = [], lastT = 0;
      function bh() { return Math.min(H * .3, 280); }
      for (var i = 0; i < M; i++) F.push({ s: i % 2 ? 1 : -1, v: rnd(-1, 1), d: rnd(0, .35), lm: rnd(.6, 1.08), c: rnd(-1, 1), ph: rnd(0, TAU), w: Math.random() < .2 ? 1.6 : 1 });
      function len(q, t) { return q.lm * W * .56 * eo3((t - .2 - q.d) / 1.25); }
      function heat(t) { return 1 - eio((t - 1.25) / .75); }
      function P(q, t, kk, out) {
        var Lq = len(q, t), s = Lq * kk / (K - 1), y0 = H / 2 + q.v * bh() * .9;
        out[0] = W / 2 + q.s * (8 + s);
        out[1] = y0 + q.v * s * .32 + q.c * s * s / W * .25 + 7 * Math.sin(s * .02 + q.ph + t * 3) * (s / (W * .5));
        return Lq;
      }
      var o = [0, 0];
      return {
        n: mobile ? 420 : 900,
        pc: LT ? ['255,150,0', '230,90,0', '80,90,108'] : ['255,190,80', '255,120,40', '235,240,255'],
        hud: 'HEAT \u00b7 DRAW \u00b7 SINTER',
        steps: [[.25, ['01', '高温', '金属纤维，耐得住高温']], [1.25, ['02', '烧结', '铺网烧结，成毡成芯']]],
        draw: function (t, k) {
          var h = heat(t), dt = Math.max(0, Math.min(.05, t - lastT)); lastT = t;
          var z = 1.12 - .12 * eio(t / 2.0);
          cx.save(); cx.translate(W / 2, H / 2); cx.scale(z, z); cx.translate(-W / 2, -H / 2);
          var bg = cx.createRadialGradient(W / 2, H / 2, 0, W / 2, H / 2, Math.max(W, H) * .6);
          bg.addColorStop(0, (LT ? 'rgba(255,150,30,' : 'rgba(120,40,10,') + (.35 * h * k) + ')'); bg.addColorStop(1, 'rgba(0,0,0,0)');
          cx.fillStyle = bg; cx.fillRect(0, 0, W, H);
          cx.globalCompositeOperation = ADD; cx.lineCap = 'round';
          /* 纤维：根部白热 → 橙红 → 冷却成银 */
          for (var i = 0; i < M; i++) {
            var q = F[i], Lq = len(q, t); if (Lq < 4) continue;
            cx.beginPath();
            for (var kk = 0; kk < K; kk++) { P(q, t, kk, o); if (kk) cx.lineTo(o[0], o[1]); else { cx.moveTo(o[0], o[1]); var x0 = o[0], y0 = o[1]; } }
            var g = cx.createLinearGradient(x0, y0, o[0], o[1]), hl = 260 * h + 10;
            var s1 = Math.min(.97, 40 * h / Lq), s2 = Math.min(.98, Math.max(s1 + .01, 140 * h / Lq)), s3 = Math.min(.99, Math.max(s2 + .01, hl / Lq));
            g.addColorStop(0, h > .05 ? (LT ? 'rgba(255,120,0,' + k + ')' : 'rgba(255,250,225,' + k + ')') : (LT ? 'rgba(70,80,96,' + .8 * k + ')' : 'rgba(210,222,240,' + .8 * k + ')'));
            g.addColorStop(s1, (LT ? 'rgba(255,170,0,' : 'rgba(255,200,80,') + (.95 * h + .6 * (1 - h)) * k + ')');
            g.addColorStop(s2, 'rgba(255,' + (90 + 120 * (1 - h)) + ',' + (30 + 200 * (1 - h)) + ',' + .8 * k + ')');
            g.addColorStop(s3, (LT ? 'rgba(80,90,108,' : 'rgba(175,192,215,') + .7 * k + ')');
            g.addColorStop(1, (LT ? 'rgba(120,130,148,' : 'rgba(215,228,245,') + .55 * k + ')');
            cx.strokeStyle = g; cx.lineWidth = q.w; cx.stroke();
          }
          /* 炽热金属棒 */
          var bhh = bh(), ba = (.35 + .65 * h) * k, fl = 1 + .06 * Math.sin(t * 40);
          cx.globalAlpha = ba * .9; cx.drawImage(SPO, W / 2 - bhh * 1.1, H / 2 - bhh * 1.4, bhh * 2.2, bhh * 2.8);
          cx.globalAlpha = 1;
          var rg = cx.createLinearGradient(W / 2 - 9, 0, W / 2 + 9, 0);
          rg.addColorStop(0, 'rgba(255,110,20,' + ba + ')'); rg.addColorStop(.5, 'rgba(255,' + (200 + 55 * h) + ',' + (120 + 120 * h) + ',' + ba + ')'); rg.addColorStop(1, 'rgba(255,110,20,' + ba + ')');
          cx.fillStyle = rg; cx.fillRect(W / 2 - 9 * fl, H / 2 - bhh, 18 * fl, bhh * 2);
          cx.globalAlpha = ba * (LT ? .45 : .7); cx.drawImage(LT ? SPO : SPW, W / 2 - 60, H / 2 - bhh * .9, 120, bhh * 1.8); cx.globalAlpha = 1;
          /* 火花 */
          if (t > .15 && t < 1.7) for (var e = 0; e < (mobile ? 3 : 7); e++)
            SP.push({ x: W / 2 + rnd(-8, 8), y: H / 2 + rnd(-1, 1) * bhh, vx: (Math.random() < .5 ? -1 : 1) * rnd(250, 950), vy: rnd(-380, 160), l: rnd(.35, .9), a: 0 });
          cx.lineWidth = 1.3;
          for (i = SP.length - 1; i >= 0; i--) {
            var p = SP[i]; p.a += dt; if (p.a > p.l) { SP.splice(i, 1); continue; }
            p.vy += 900 * dt; p.x += p.vx * dt; p.y += p.vy * dt;
            var fa = (1 - p.a / p.l) * k;
            cx.strokeStyle = 'rgba(' + (LT ? 240 : 255) + ',' + ((LT ? 110 : 150) + 90 * fa | 0) + ',' + (LT ? 0 : 60) + ',' + fa + ')';
            cx.beginPath(); cx.moveTo(p.x, p.y); cx.lineTo(p.x - p.vx * .025, p.y - p.vy * .025); cx.stroke();
          }
          cx.restore();
          cx.globalCompositeOperation = 'source-over';
          /* 右上角温度条（只示意冷热，不写数值） */
          var tw = mobile ? 70 : 120, tx = W - L.hm - tw, ty = L.hm + 26;
          cx.fillStyle = LT ? 'rgba(0,0,0,.1)' : 'rgba(255,255,255,.12)'; cx.fillRect(tx, ty, tw, 2);
          var tg = cx.createLinearGradient(tx, 0, tx + tw, 0); tg.addColorStop(0, '#9fb4d0'); tg.addColorStop(.6, '#ff7a20'); tg.addColorStop(1, '#fff3c0');
          cx.fillStyle = tg; cx.fillRect(tx, ty, tw * (.15 + .85 * h * cl(t / .4)), 2);
        },
        src: function (i, t, out) {
          var z = 1.12 - .12 * eio(t / 2.0), q = F[i % M], kk = ((i / M | 0) * 7 + i) % K;
          P(q, t, kk, out); out[0] = W / 2 + (out[0] - W / 2) * z; out[1] = H / 2 + (out[1] - H / 2) * z;
        }
      };
    }

    var scene = mode === 'grid' ? sceneGrid() : mode === 'heat' ? sceneHeat() : sceneMicro();

    /* ---------------- 汇聚成 logo ---------------- */
    var NP = scene.n, SX = new Float32Array(NP), SY = new Float32Array(NP), TX = new Float32Array(NP), TY = new Float32Array(NP),
      CX = new Float32Array(NP), CY = new Float32Array(NP), PD = new Float32Array(NP), PC = new Uint8Array(NP), srcOK = false;
    function buildTargets() {
      var img = el.querySelector('.qi-mark img'), s = Math.round(L.r * .86), oc = document.createElement('canvas'), pts = [];
      oc.width = oc.height = s;
      try {
        var o = oc.getContext('2d'); o.drawImage(img, 0, 0, s, s);
        var dd = o.getImageData(0, 0, s, s).data;
        for (var y = 0; y < s; y++) for (var x = 0; x < s; x++) { var p = (y * s + x) * 4; if (dd[p + 3] > 120 && dd[p] > 120 && dd[p + 1] < 110) pts.push(x, y); }
      } catch (e) {}
      if (pts.length < 40) { pts = []; for (var a = 0; a < 400; a++) { var an = a / 400 * TAU; pts.push(s / 2 + Math.cos(an) * s * .46, s / 2 + Math.sin(an) * s * .46); } }
      for (var i = 0; i < NP; i++) {
        var id = (Math.random() * pts.length / 2 | 0) * 2;
        TX[i] = W / 2 - s / 2 + pts[id] + rnd(-.4, .4); TY[i] = L.ly - s / 2 + pts[id + 1] + rnd(-.4, .4);
        PD[i] = Math.random() * SPREAD; PC[i] = Math.random() < .55 ? 0 : Math.random() < .7 ? 1 : 2;
      }
    }
    function captureSrc(t) {
      var o = [0, 0];
      for (var i = 0; i < NP; i++) {
        scene.src(i, t, o); SX[i] = o[0] + rnd(-1.5, 1.5); SY[i] = o[1] + rnd(-1.5, 1.5);
        var mx = (SX[i] + TX[i]) / 2, my = (SY[i] + TY[i]) / 2, dx = TX[i] - SX[i], dy = TY[i] - SY[i], sw = rnd(-.45, .45);
        CX[i] = mx - dy * sw; CY[i] = my + dx * sw;
      }
      srcOK = true;
    }
    function bez(i, e, out) {
      var a = (1 - e) * (1 - e), b = 2 * (1 - e) * e, c = e * e;
      out[0] = a * SX[i] + b * CX[i] + c * TX[i]; out[1] = a * SY[i] + b * CY[i] + c * TY[i];
    }
    function drawParticles(t) {
      var fade = 1 - cl((t - TNAME - .1) / .5); if (fade <= 0) return;
      var o = [0, 0], q = [0, 0], land = 0;
      cx.globalCompositeOperation = ADD; cx.lineCap = 'round';
      for (var col = 0; col < 3; col++) {
        cx.beginPath();
        for (var i = 0; i < NP; i++) {
          if (PC[i] !== col) continue;
          var p = (t - TCONV - PD[i]) / FLY; if (p >= 1) continue;
          var e1 = eio(Math.max(0, p)), e0 = eio(Math.max(0, p - .14));
          bez(i, e0, q); bez(i, e1, o); cx.moveTo(q[0], q[1]); cx.lineTo(o[0] + .01, o[1]);
        }
        cx.strokeStyle = 'rgba(' + scene.pc[col] + ',' + (.9 * fade) + ')'; cx.lineWidth = mobile ? 1.2 : 1.4; cx.stroke();
      }
      var ds = mobile ? 1.6 : 1.9;
      cx.fillStyle = 'rgba(255,45,60,' + fade + ')';
      for (i = 0; i < NP; i++) if ((t - TCONV - PD[i]) / FLY >= 1) { land++; if (i % 5) cx.fillRect(TX[i] - ds / 2, TY[i] - ds / 2, ds, ds); }
      cx.fillStyle = (LT ? 'rgba(230,160,0,' : 'rgba(255,255,255,') + fade + ')';
      for (i = 0; i < NP; i += 5) if ((t - TCONV - PD[i]) / FLY >= 1) cx.fillRect(TX[i] - ds / 2, TY[i] - ds / 2, ds, ds);
      var lf = land / NP;
      if (lf > 0) { var gs = L.r * 2.6; cx.globalAlpha = .55 * lf * fade; cx.drawImage(SPR, W / 2 - gs / 2, L.ly - gs / 2, gs, gs); cx.globalAlpha = 1; }
      /* 落定时的冲击环 */
      var tl = TCONV + FLY + SPREAD * .6, rt = (t - tl) / .7;
      if (rt > 0 && rt < 1) {
        cx.beginPath(); cx.arc(W / 2, L.ly, L.r * .5 + eo3(rt) * Math.max(W, H) * .5, 0, TAU);
        cx.strokeStyle = (LT ? 'rgba(230,160,0,' : 'rgba(255,255,255,') + (.5 * (1 - rt)) + ')'; cx.lineWidth = 1.5; cx.stroke();
        cx.beginPath(); cx.arc(W / 2, L.ly, L.r * .5 + eo3(rt) * Math.max(W, H) * .32, 0, TAU);
        cx.strokeStyle = 'rgba(255,60,70,' + (.35 * (1 - rt)) + ')'; cx.lineWidth = 1; cx.stroke();
      }
      cx.globalCompositeOperation = 'source-over';
    }
    function drawHUD(t) {
      var hp = cl(t / TEND), hm = L.hm, hf = LT ? 'rgba(30,32,38,.55)' : 'rgba(255,255,255,.45)';
      cx.globalCompositeOperation = 'source-over';
      cx.font = '500 11px "JetBrains Mono",ui-monospace,Menlo,Consolas,monospace'; cx.fillStyle = hf; cx.textBaseline = 'middle';
      cx.textAlign = 'left'; cx.fillText('QL / METAL FIBER', hm, hm + 6);
      if (!mobile) { cx.textAlign = 'right'; cx.fillText(scene.hud, W - hm - 70, hm + 6); }
      if (!mobile) { cx.textAlign = 'left'; cx.fillText('EST. 2002 \u00b7 NEEQ 872336', hm, H - hm - 8); cx.textAlign = 'right'; cx.fillText(String(Math.round(hp * 100)).padStart(3, '0') + ' %', W - hm, H - hm - 8); }
      cx.fillStyle = LT ? 'rgba(0,0,0,.08)' : 'rgba(255,255,255,.10)'; cx.fillRect(hm, H - hm + 4, W - hm * 2, 1);
      var pg = cx.createLinearGradient(hm, 0, hm + (W - hm * 2) * hp, 0); pg.addColorStop(0, LT ? 'rgba(255,196,0,.5)' : 'rgba(255,255,255,.15)'); pg.addColorStop(1, 'rgba(255,45,60,1)');
      cx.fillStyle = pg; cx.fillRect(hm, H - hm + 3, (W - hm * 2) * hp, 2);
    }

    /* 文字说明 */
    var curStep = -1;
    function setStep(n) {
      if (!stepEl || n === curStep) return; curStep = n;
      stepEl.classList.remove('on'); if (n < 0) return;
      var st = scene.steps[n][1];
      tm.push(setTimeout(function () {
        if (done) return;
        stepEl.querySelector('b').textContent = st[0]; stepEl.querySelector('em').textContent = st[1]; stepEl.querySelector('span').textContent = st[2];
        stepEl.classList.add('on');
      }, n ? 160 : 0));
    }

    function frame(now) {
      if (!T0) T0 = now;
      var t = (now - T0) / 1000;
      cx.setTransform(dpr, 0, 0, dpr, 0, 0);
      cx.globalCompositeOperation = 'source-over'; cx.globalAlpha = 1;
      if (BG) {
        cx.clearRect(0, 0, W, H);
      } else if (LT) {
        var bgl = cx.createLinearGradient(0, 0, W * .6, H * 1.1);
        bgl.addColorStop(0, '#ffffff'); bgl.addColorStop(.45, '#fffbe8'); bgl.addColorStop(.78, '#fff1b0'); bgl.addColorStop(1, '#ffd84a');
        cx.fillStyle = bgl; cx.fillRect(0, 0, W, H);
        var bgr = cx.createRadialGradient(W * .5, H * .45, 0, W * .5, H * .45, Math.max(W, H) * .55);
        bgr.addColorStop(0, 'rgba(255,255,255,.9)'); bgr.addColorStop(1, 'rgba(255,255,255,0)');
        cx.fillStyle = bgr; cx.fillRect(0, 0, W, H);
      } else { cx.fillStyle = '#020306'; cx.fillRect(0, 0, W, H); }
      var k = 1 - eio((t - TCONV + .05) / .45);
      if (k > .002) scene.draw(t, k);
      if (t >= TCONV) { if (!srcOK) captureSrc(TCONV); drawParticles(t); }
      drawHUD(t);
      var sn = -1; for (var i = 0; i < scene.steps.length; i++) if (t >= scene.steps[i][0]) sn = i;
      if (t > TCONV) sn = -1;
      setStep(sn);
      if (!done) raf = requestAnimationFrame(frame);
    }

    function start() {
      buildTargets();
      el.classList.add('qi-go');
      raf = requestAnimationFrame(frame);
      tm.push(setTimeout(function () { el.classList.add('qi-s2'); }, TNAME * 1000));
      tm.push(setTimeout(finish, TEND * 1000));
    }
    function finish() {
      if (done) return; done = true;
      tm.forEach(clearTimeout); cancelAnimationFrame(raf);
      el.classList.add('qi-out');
      if (opt.onEnd) opt.onEnd();
      setTimeout(function () { el.remove(); }, 700);
    }
    var img = el.querySelector('.qi-mark img'), waits = [];
    if (img && !img.complete) waits.push(new Promise(function (r) { img.onload = img.onerror = r; }));
    if (document.fonts && document.fonts.load) waits.push(document.fonts.load('700 60px "Noto Sans SC"', '福建强纶新材料股份有限公司').catch(function () {}));
    Promise.race([Promise.all(waits), new Promise(function (r) { setTimeout(r, 700); })]).then(start);
    tm.push(setTimeout(finish, 7000));

    el.querySelector('.qi-skip').onclick = function (e) { e.stopPropagation(); finish(); };
    el.addEventListener('click', finish);
    function onResize() { if (!done) { size(); buildTargets(); if (srcOK) srcOK = false; } }
    addEventListener('resize', onResize);
    return { finish: finish };
  }

  window.QLIntro = run;

  /* 正式站自动播放（预览页设置 QL_INTRO_PREVIEW 时不自动播） */
  if (!window.QL_INTRO_PREVIEW) {
    var el = document.getElementById('qlintro');
    if (!el) return;
    var qm = (location.search.match(/[?&]intro=([a-z0-9]+)/) || [])[1], force = !!qm, seen = false;
    try { seen = sessionStorage.getItem('qlIntro8') === '1'; } catch (e) {}
    if ((seen && !force) || matchMedia('(prefers-reduced-motion: reduce)').matches) { el.remove(); return; }
    el.style.display = '';
    document.documentElement.classList.add('qi-lock');
    var qk = qm && qm.charAt(0), qv = qm && qm.charAt(1), md = ({ a: 'micro', b: 'grid', c: 'heat' })[qk] || el.getAttribute('data-mode') || 'micro';
    var ctl = run(el, md, { light: qm ? (qv === '2' || qv === '3') : el.getAttribute('data-theme') === 'light',
      bg: qm ? (qv === '3' ? 'img/intro-bg-' + ({ micro: 'a', grid: 'b', heat: 'c' })[md] + '.webp' : '') : (el.getAttribute('data-bg') || ''), onEnd: function () {
      try { sessionStorage.setItem('qlIntro8', '1'); } catch (e) {}
      document.documentElement.classList.remove('qi-lock');
    } });
    addEventListener('keydown', ctl.finish, { once: true });
    addEventListener('wheel', ctl.finish, { once: true, passive: true });
    addEventListener('touchmove', ctl.finish, { once: true, passive: true });
  }
})();
