/* 3D versions of the small quadrotor and the Clearpath Jackal in the About hero, built from CSS 3D faces (no libraries).
   They replace the flat SVGs inside .fl-micro and .fl-jackal; without JavaScript the SVGs stay. */
(function () {
  "use strict";
  var micro = document.querySelector(".fl-micro"), jack = document.querySelector(".fl-jackal");
  if (!micro && !jack) return;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function el(cls, css, parent, html) {
    var d = document.createElement("div");
    d.className = cls;
    if (css) d.style.cssText = css;
    if (html) d.innerHTML = html;
    if (parent) parent.appendChild(d);
    return d;
  }
  function shade(hex, f) {
    var n = parseInt(hex.slice(1), 16), r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
    return "rgb(" + Math.round(Math.min(255, r * f)) + "," + Math.round(Math.min(255, g * f)) + "," + Math.round(Math.min(255, b * f)) + ")";
  }

  // Model space: a 220 x 220 px plane (x right, y down in the top view), z up via translateZ.
  // Box with its top-view centre (cx, cy), size w (x) by d (y), from height z0 to z1.
  function box(m, cx, cy, w, d, z0, z1, col, rad, topHtml) {
    var h = z1 - z0, r = rad || 0;
    el("f3", "left:" + (cx - w / 2) + "px;top:" + (cy - d / 2) + "px;width:" + w + "px;height:" + d + "px;border-radius:" + r + "px;" +
       "background:" + col + ";transform:translateZ(" + z1 + "px)", m, topHtml);
    el("f3", "left:" + (cx - w / 2) + "px;top:" + (cy - d / 2) + "px;width:" + w + "px;height:" + d + "px;border-radius:" + r + "px;" +
       "background:" + shade(col, 0.35) + ";transform:translateZ(" + z0 + "px)", m);
    [cy - d / 2, cy + d / 2].forEach(function (y, i) {          // faces with normal -y / +y
      el("f3", "left:" + (cx - w / 2 + r) + "px;top:" + y + "px;width:" + (w - 2 * r) + "px;height:" + h + "px;transform-origin:0 0;" +
         "background:" + shade(col, i ? 0.62 : 0.8) + ";transform:translateZ(" + z1 + "px) rotateX(-90deg)", m);
    });
    [cx - w / 2, cx + w / 2].forEach(function (x, i) {          // faces with normal -x / +x
      el("f3", "left:" + x + "px;top:" + (cy - d / 2 + r) + "px;width:" + h + "px;height:" + (d - 2 * r) + "px;transform-origin:0 0;" +
         "background:" + shade(col, i ? 0.9 : 0.55) + ";transform:translateZ(" + z1 + "px) rotateY(90deg)", m);
    });
  }
  // Vertical cylinder: stacked discs.
  function cyl(m, cx, cy, r, z0, z1, col, topCol) {
    for (var z = z0; z <= z1; z += 1.2) {
      var f = 0.5 + 0.5 * (z - z0) / Math.max(1, z1 - z0);
      el("f3", "left:" + (cx - r) + "px;top:" + (cy - r) + "px;width:" + 2 * r + "px;height:" + 2 * r + "px;border-radius:50%;" +
         "background:" + (z + 1.2 > z1 && topCol ? topCol : shade(col, f)) + ";transform:translateZ(" + z + "px)", m);
    }
  }
  // Wheel with its axle along y: stacked discs in the x-z plane.
  function wheel(m, cx, cy, cz, r, wid, outer) {
    var n = Math.ceil(wid / 1.5);
    for (var i = 0; i <= n; i++) {
      var y = cy - wid / 2 + (wid * i) / n, face = (i === 0 && outer < 0) || (i === n && outer > 0);
      el("f3 tyre" + (face ? " face" : ""), "left:" + (cx - r) + "px;top:" + (y - r) + "px;width:" + 2 * r + "px;height:" + 2 * r + "px;" +
         "transform:translateZ(" + cz + "px) rotateX(90deg)", m);
    }
  }

  function scene(host, tilt) {
    host.innerHTML = "";
    host.classList.add("f3host");
    var sc = el("f3-scene", "", host), model = el("f3-model", "", sc);
    el("f3-shadow", "", model);
    return { host: host, scene: sc, model: model, tilt: tilt };
  }

  var items = [];

  // ---- Small quadrotor: grey body, X frame, four motors, two-blade propellers.
  function buildMicro(host) {
    var q = scene(host, 56), m = q.model;
    var ARM = [[-62, -62], [62, -62], [-62, 62], [62, 62]];
    for (var z = 8; z <= 13; z += 1.2) {
      var L = el("f3-layer", "transform:translateZ(" + z + "px)", m);
      el("f3-arm", "background:" + shade("#2e2e2e", 0.6 + 0.4 * (z - 8) / 5) + ";transform:translate(-50%,-50%) rotate(45deg)", L);
      el("f3-arm", "background:" + shade("#2e2e2e", 0.6 + 0.4 * (z - 8) / 5) + ";transform:translate(-50%,-50%) rotate(-45deg)", L);
    }
    box(m, 110, 110, 46, 60, 4, 24, "#d9dde1", 6,
        '<i style="left:0;right:0;top:14px;height:3px;background:#222"></i><i style="left:0;right:0;top:30px;height:3px;background:#222"></i>' +
        '<i style="left:0;right:0;top:44px;height:3px;background:#222"></i><i class="cam"></i>');
    box(m, 110, 138, 18, 6, 10, 18, "#151515", 2);              // camera at the front (+y)
    ARM.forEach(function (a, i) {
      cyl(m, 110 + a[0], 110 + a[1], 12, 6, 18, "#1e1e1e", "#a8844f");
      el("f3-led", "left:" + (110 + a[0] * 0.58 - 3) + "px;top:" + (110 + a[1] * 0.58 - 3) + "px;transform:translateZ(14px)", m);
      var p = el("f3-prop" + (i === 1 || i === 2 ? " ccw" : ""), "left:" + (110 + a[0]) + "px;top:" + (110 + a[1]) + "px;transform:translateZ(20px)", m);
      el("disc", "", p); el("blade", "", p); el("blade b2", "", p); el("hub", "", p);
    });
    return q;
  }
  if (micro) items.push({ v: buildMicro(micro), yaw0: 20, amp: 35, per: 9000 });

  // ---- Clearpath Jackal: yellow chassis, black top plate, payload box, four wheels, rubber duck.
  if (jack) {
    var j = scene(jack, 60), n = j.model;
    [[-52, -1], [52, -1], [-52, 1], [52, 1]].forEach(function (w) {
      wheel(n, 110 + w[0], 110 + w[1] * 61, 24, 24, 20, w[1]);
    });
    box(n, 110, 110, 172, 104, 16, 52, "#f2b705", 10,
        '<i style="left:8px;top:8px;right:8px;bottom:8px;background:#2b2b2b;border-radius:7px"></i>');
    box(n, 196, 110, 6, 84, 20, 46, "#2a2a2a", 2);              // front bumper face (+x)
    box(n, 24, 110, 6, 84, 20, 46, "#2a2a2a", 2);               // rear bumper face
    box(n, 128, 106, 58, 60, 52, 74, "#1f1f1f", 4,
        '<i style="left:6px;top:6px;right:6px;bottom:6px;border:2px solid #3a3a3a;border-radius:3px"></i>');
    box(n, 186, 104, 12, 36, 52, 62, "#e3e3e3", 3);             // white sensor strip, front
    box(n, 34, 114, 12, 30, 52, 60, "#e3e3e3", 3);              // white panel, rear
    cyl(n, 172, 146, 7, 52, 60, "#111", "#c62828");             // e-stop
    // rubber duck on the payload box
    cyl(n, 126, 104, 15, 74, 88, "#e0b800", "#ffd60a");
    cyl(n, 136, 100, 9, 88, 104, "#e0b800", "#ffd60a");
    el("f3 beak", "left:143px;top:97px;transform:translateZ(97px)", n);
    items.push({ v: j, yaw0: -28, amp: 22, per: 11000 });
  }

  function fit() {
    items.forEach(function (it) {
      var w = it.v.host.clientWidth || 1, s = w / 220;
      it.v.scene.style.transform = "scale(" + s + ")";
      it.v.host.style.height = Math.round(w * 0.8) + "px";
      it.v.scene.style.top = Math.round(w * 0.4 - 110 * s) + "px";
    });
  }
  fit();
  window.addEventListener("resize", fit);

  // ---- Safety scene: each robot heads for the person, the shield lights up at the keep-out edge,
  // the robot stops there and changes course (Jackal: turns a little and drives round the person; quadrotor: climbs and backs off).
  var human = document.querySelector(".fl-human");
  var J = null, M = null;
  items.forEach(function (it) { if (it.v.host === jack) J = it; if (it.v.host === micro) M = it; });
  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ease(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function seg(u, a, b) { return ease(clamp((u - a) / (b - a), 0, 1)); }
  function hat(u, a, b, c) { return u < a || u > c ? 0 : (u < b ? (u - a) / (b - a) : 1 - (u - b) / (c - b)); }
  // Straight-line approach: each robot drives (or flies) along the line from its start point to the person,
  // facing along that line, and stops where the line meets the keep-out edge.
  var G = {}, TILT_J = J ? J.v.tilt : 60;
  function line(sx, sy, tx, ty, stopDx) {          // stop where the horizontal gap to the person is stopDx
    var dx = tx - sx, dy = ty - sy, k = Math.max(0, (Math.abs(dx) - stopDx) / Math.max(1, Math.abs(dx)));
    return { x: dx * k, y: dy * k, ang: Math.atan2(dy / Math.cos(TILT_J * Math.PI / 180), dx) * 180 / Math.PI };
  }
  function geom() {
    if (!human) return;
    var hw = human.offsetWidth, hh = human.offsetHeight, hx = human.offsetLeft + hw / 2, R = hw * 66 / 140;
    if (J) {
      // Work on the ground plane (screen y stretched by 1/cos(tilt)), then map back to the screen.
      var w = jack.offsetWidth, cz = Math.cos(TILT_J * Math.PI / 180);
      var S = [jack.offsetLeft + w / 2, (jack.offsetTop + 0.6 * w) / cz];
      var H = [hx, (human.offsetTop + hh * 150 / 160) / cz];
      var D = [H[0] - S[0], H[1] - S[1]], dl = Math.hypot(D[0], D[1]); D = [D[0] / dl, D[1] / dl];
      var Nb = [D[1], -D[0]]; if (Nb[1] < 0) Nb = [-Nb[0], -Nb[1]];        // sideways, toward the front of the scene (passes in front of the person)
      var stop = (0.7 * R + 0.25 * w) / Math.max(0.3, Math.abs(D[0])), pass = 1.15 * R + 0.5 * w;
      var P = [H[0] - D[0] * stop, H[1] - D[1] * stop];                    // reaches the shield
      var B = [H[0] + Nb[0] * pass, H[1] + Nb[1] * pass];                  // passes beside the person
      var E = [B[0] + D[0] * 0.55 * w, B[1] + D[1] * 0.55 * w];            // carries on past
      var turn = 38 * Math.PI / 180, sg = (D[0] * Nb[1] - D[1] * Nb[0]) > 0 ? 1 : -1;
      var T = [Math.cos(sg * turn) * D[0] - Math.sin(sg * turn) * D[1], Math.sin(sg * turn) * D[0] + Math.cos(sg * turn) * D[1]];
      G.J = { S: S, P: P, B: B, E: E, D: D, T: T, cz: cz, k: 0.45 * Math.hypot(B[0] - P[0], B[1] - P[1]) };
    }
    if (M) {
      var mw = micro.offsetWidth;
      G.M = line(micro.offsetLeft + mw / 2, micro.offsetTop + 0.4 * mw, hx, human.offsetTop + hh * 62 / 160, R + 0.32 * mw);
    }
  }
  geom();
  window.addEventListener("resize", geom);

  var microAway = false;
  var t0 = performance.now(), PER = 12000;
  function frame(now) {
    var t = now - t0, u = (t % PER) / PER, u2 = ((t + PER / 2) % PER) / PER, act = 0;
    if (J && G.J) {
      var g = G.J, pt, dir;
      function bez(p0, p1, p2, p3, q) {
        var r = 1 - q;
        return [[r*r*r*p0[0] + 3*r*r*q*p1[0] + 3*r*q*q*p2[0] + q*q*q*p3[0], r*r*r*p0[1] + 3*r*r*q*p1[1] + 3*r*q*q*p2[1] + q*q*q*p3[1]],
                [3*r*r*(p1[0]-p0[0]) + 6*r*q*(p2[0]-p1[0]) + 3*q*q*(p3[0]-p2[0]), 3*r*r*(p1[1]-p0[1]) + 6*r*q*(p2[1]-p1[1]) + 3*q*q*(p3[1]-p2[1])]];
      }
      if (u < 0.36) {                                              // drive straight at the person
        var a1 = seg(u, 0.04, 0.36);
        pt = [g.S[0] + (g.P[0] - g.S[0]) * a1, g.S[1] + (g.P[1] - g.S[1]) * a1]; dir = g.D;
      } else if (u < 0.44) {                                       // shield: brake and rotate a little
        var r1 = seg(u, 0.37, 0.44); pt = g.P;
        dir = [g.D[0] + (g.T[0] - g.D[0]) * r1, g.D[1] + (g.T[1] - g.D[1]) * r1];
      } else if (u < 0.70) {                                       // steer round the keep-out zone
        var c1 = (u - 0.44) / 0.26, bz = bez(g.P, [g.P[0] + g.T[0] * g.k, g.P[1] + g.T[1] * g.k],
                                              [g.B[0] - g.D[0] * g.k, g.B[1] - g.D[1] * g.k], g.B, c1);
        pt = bz[0]; dir = bz[1];
      } else {                                                     // carry on past
        var e1 = clamp((u - 0.70) / 0.2, 0, 1);
        pt = [g.B[0] + (g.E[0] - g.B[0]) * e1, g.B[1] + (g.E[1] - g.B[1]) * e1]; dir = g.D;
      }
      var op = Math.min(clamp(u / 0.05, 0, 1), 1 - clamp((u - 0.82) / 0.08, 0, 1));
      var yaw = Math.atan2(dir[1], dir[0]) * 180 / Math.PI;
      var brake = hat(u, 0.33, 0.37, 0.44);                                  // nose dips as it stops
      jack.style.transform = "translate(" + (pt[0] - g.S[0]) + "px," + (pt[1] - g.S[1]) * g.cz + "px)";
      jack.style.opacity = op.toFixed(3);
      J.v.model.style.transform = "rotateX(" + (J.v.tilt + 4 * brake) + "deg) rotateZ(" + yaw + "deg)";
      act = Math.max(act, hat(u, 0.30, 0.37, 0.66));
    }
    if (M && G.M) {
      var ma = seg(u2, 0.04, 0.32), mb = seg(u2, 0.44, 0.78);
      var hov = Math.sin(t / 500) * 4;
      var mx = G.M.x * ma * (1 - mb);
      var my = G.M.y * ma * (1 - mb) - Math.sin(Math.PI * mb) * 0.6 * micro.offsetWidth;
      var pitch = 10 * hat(u2, 0.28, 0.36, 0.5) - 6 * hat(u2, 0.06, 0.18, 0.3);
      micro.style.transform = "translate(" + mx + "px," + (my + hov) + "px)";
      M.v.model.style.transform = "rotateX(" + M.v.tilt + "deg) rotateY(" + pitch + "deg) rotateZ(" + (20 + 15 * Math.sin(t / 2600)) + "deg)";
      if (!microAway) act = Math.max(act, hat(u2, 0.26, 0.34, 0.52));
    }
    if (human) human.style.setProperty("--act", act.toFixed(3));
    if (!reduce) requestAnimationFrame(frame);
  }
  if (reduce) {
    items.forEach(function (it) { it.v.model.style.transform = "rotateX(" + it.v.tilt + "deg) rotateZ(" + it.yaw0 + "deg)"; });
  } else requestAnimationFrame(frame);
  // ---- Tour guide: a small quadrotor waits just below the tabs (About, Education, ...). As the page is scrolled it
  // flies to key parts of the page and marks them with a red laser cone: About (also once on load), Safety & control
  // in Skills, Research interests, and the Aerial & ground robots tile in Explore. It always hovers outside the
  // words and outside the card it marks.
  var T = {
    about: document.querySelector("#about h2"),
    skill: [].filter.call(document.querySelectorAll(".skill h3"), function (h) { return /Safety/.test(h.textContent); })[0],
    inter: document.querySelector(".interests h2"),
    tile: document.querySelector('.tile[href="sas-lab.html"] strong')
  };
  if (T.about && !reduce) {
    var SVGNS = "http://www.w3.org/2000/svg";
    var beam = document.createElementNS(SVGNS, "svg");
    beam.setAttribute("class", "guide-beam");
    beam.innerHTML = '<defs><radialGradient id="beamg" gradientUnits="userSpaceOnUse" r="300">' +
      '<stop offset="0" stop-color="#ff2a2a" stop-opacity="0.55"/><stop offset="1" stop-color="#ff2a2a" stop-opacity="0.12"/></radialGradient></defs>' +
      '<polygon class="cone" fill="url(#beamg)"/><rect class="spot" rx="6"/><line class="core"/><circle class="dot" r="3"/>';
    document.body.appendChild(beam);
    var cone = beam.querySelector(".cone"), spotR = beam.querySelector(".spot"), core = beam.querySelector(".core"),
        dot = beam.querySelector(".dot"), grad = beam.querySelector("#beamg");
    var gHost = el("guide", "", document.body), gBody = el("guide-drone", "", gHost), gv = buildMicro(gBody);
    var navH = (document.querySelector("nav.top") || { offsetHeight: 58 }).offsetHeight;
    var g = { x: 0, y: 0, s: 0, lit: null, beam: 0, yaw: -90 }, t00 = performance.now(), introFrom = t00 + 1800, introEnd = t00 + 9000;

    function textRect(e) { var r = document.createRange(); r.selectNodeContents(e); return r.getBoundingClientRect(); }
    function size() { return window.innerWidth < 900 ? 58 : 80; }
    function corner(S) { return { x: 12 + S / 2, y: navH + 14 + S * 0.4 }; }
    function underTabs(S) {                                          // the empty blue space below the hero buttons
      var L = document.querySelector(".home .links");
      if (!L) return corner(S);
      var r = L.getBoundingClientRect();
      return { x: r.left + S * 0.9, y: r.bottom + 30 + S * 0.4 };
    }
    function pick() {
      var vh = window.innerHeight, now = performance.now();
      if (window.scrollY < 40) {
        return (now > introFrom && now < introEnd && T.about.getBoundingClientRect().bottom < vh - 30) ? T.about : null;
      }
      var best = null;
      ["about", "skill", "inter", "tile"].forEach(function (k) {
        var e = T[k]; if (!e) return;
        var r = e.getBoundingClientRect();
        if (r.top < vh * 0.7) best = r.bottom > navH + 20 ? e : null;
      });
      return best;
    }
    // Where to hover. Headings: to the right of the words. Card titles: above the card, outside its box.
    function spot(e, S0) {
      var b = textRect(e), card = e.closest(".skill, .tile"), vw = window.innerWidth;
      if (!card) {
        var right = Math.min(e.closest(".wrap").getBoundingClientRect().right, vw) - 6;
        var S = S0, cx = b.right + 40 + S / 2;
        if (cx + S / 2 > right) { S = S0 * 0.75; cx = Math.min(b.right + 30 + S / 2, right - S / 2); }
        return { x: cx, y: b.top + b.height / 2 - S * 0.35, s: S, hit: b };
      }
      var c = card.getBoundingClientRect(), S2 = S0 * 0.85;
      return { x: Math.min(c.right - S2 / 2 - 4, vw - S2 / 2 - 4), y: c.top - S2 * 0.45 - 8, s: S2, hit: b };
    }

    var last = t00;
    function tick(now) {
      var dt = Math.min(50, now - last); last = now;
      var S = size(), tgt = pick(), P = null, tx, ty, ts;
      if (tgt) { P = spot(tgt, S); tx = P.x; ty = P.y; ts = P.s; }
      else {
        var C = window.scrollY < 40 ? underTabs(S) : corner(S); tx = C.x; ty = C.y; ts = S;
        // after scrolling, a narrow screen has no empty corner: wait just off the left edge instead
        if (window.scrollY >= 40 && window.innerWidth < 900) tx = -S;
      }
      if (!g.s) { g.x = tx; g.y = ty; g.s = ts; gHost.style.display = "block"; }
      var k = 1 - Math.pow(1 - 0.08, dt / 16.7), vx = (tx - g.x) * k;
      g.x += vx; g.y += (ty - g.y) * k; g.s += (ts - g.s) * k;
      var dist = Math.hypot(tx - g.x, ty - g.y), hov = Math.sin(now / 420) * 3;
      var faceLeft = tgt && tgt !== T.about;                            // faces right for the start and About, left from Skills on
      if (!tgt && window.scrollY >= 40) faceLeft = g.yaw > 0;
      g.yaw += ((faceLeft ? 90 : -90) - g.yaw) * Math.min(1, dt / 220);
      gHost.style.transform = "translate(" + (g.x - g.s / 2) + "px," + (g.y - g.s * 0.4 + hov) + "px)";
      gBody.style.width = g.s + "px"; gBody.style.height = g.s * 0.8 + "px";
      gv.scene.style.transform = "scale(" + g.s / 220 + ")";
      gv.scene.style.top = (g.s * 0.4 - 110 * g.s / 220) + "px";
      gv.model.style.transform = "rotateX(56deg) rotateY(" + Math.max(-14, Math.min(14, vx * 1.2)) + "deg) rotateZ(" + (g.yaw + 6 * Math.sin(now / 2600)) + "deg)";

      // red laser cone from the drone's camera to the words it marks
      var want = P && dist < 16 ? 1 : 0;
      g.beam += (want - g.beam) * Math.min(1, dt / 160);
      if (g.beam > 0.02 && P) {
        var ax = g.x, ay = g.y + hov + g.s * 0.12, h = P.hit, pad = 5;
        var R = [h.left - pad, h.top - pad, h.right + pad, h.bottom + pad];
        var pts = [[R[0], R[1]], [R[2], R[1]], [R[2], R[3]], [R[0], R[3]]];
        var base = Math.atan2((R[1] + R[3]) / 2 - ay, (R[0] + R[2]) / 2 - ax), lo = null, hi = null;
        pts.forEach(function (p) {
          var a = Math.atan2(p[1] - ay, p[0] - ax) - base;
          a = Math.atan2(Math.sin(a), Math.cos(a));
          if (!lo || a < lo.a) lo = { a: a, p: p };
          if (!hi || a > hi.a) hi = { a: a, p: p };
        });
        cone.setAttribute("points", ax + "," + ay + " " + lo.p.join(",") + " " + hi.p.join(","));
        grad.setAttribute("cx", ax); grad.setAttribute("cy", ay);
        grad.setAttribute("r", Math.hypot((R[0] + R[2]) / 2 - ax, (R[1] + R[3]) / 2 - ay) + 40);
        spotR.setAttribute("x", R[0]); spotR.setAttribute("y", R[1]);
        spotR.setAttribute("width", R[2] - R[0]); spotR.setAttribute("height", R[3] - R[1]);
        var mx = (R[0] + R[2]) / 2, my = (R[1] + R[3]) / 2;
        core.setAttribute("x1", ax); core.setAttribute("y1", ay); core.setAttribute("x2", mx); core.setAttribute("y2", my);
        dot.setAttribute("cx", ax); dot.setAttribute("cy", ay);
        beam.style.opacity = (g.beam * (0.85 + 0.15 * Math.sin(now / 90))).toFixed(3);
      } else beam.style.opacity = "0";
      var lit = g.beam > 0.5 && tgt ? (tgt.closest(".skill, .tile") || tgt) : null;
      if (lit !== g.lit) { if (g.lit) g.lit.classList.remove("guided"); if (lit) lit.classList.add("guided"); g.lit = lit; }
      requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
})();
