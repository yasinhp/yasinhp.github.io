/* A 3D quadrotor (modelled on the lab's VOXL drone) built from stacked CSS 3D layers, no libraries.
   <div class="drone3d" data-mode="page"> : fixed at the side, glides down as the whole page is scrolled.
   <div class="drone3d" data-mode="lane"> : inside .flightlane .stage, glides down through its section and lands. */
(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function el(cls, css, parent, html) {
    var d = document.createElement("div");
    d.className = cls;
    if (css) d.style.cssText = css;
    if (html) d.innerHTML = html;
    if (parent) parent.appendChild(d);
    return d;
  }

  // Shade a hex colour: f < 1 darkens.
  function shade(hex, f) {
    var n = parseInt(hex.slice(1), 16), r = (n >> 16) & 255, g = (n >> 8) & 255, b = n & 255;
    return "rgb(" + Math.round(r * f) + "," + Math.round(g * f) + "," + Math.round(b * f) + ")";
  }

  var C = 110;                           // model plane is 220 x 220 px, centre (110,110)
  var MOT = [[-78, -78], [78, -78], [-78, 78], [78, 78]];

  // VOXL 1 style (SAS Lab page): long narrow green board stack, four separate black arms with white motor sleeves,
  // silver motors, dark three-blade props, round GPS dome with a blue LED at the front. Front is -y.
  var V1M = [[-74, -60], [74, -60], [-74, 62], [74, 62]];
  function buildV1(host) {
    var scene = el("d3-scene", "", host);
    var model = el("d3-model v1", "", scene);
    el("d3-shadow", "", model);
    var ROOT = [[-18, -40], [18, -40], [-18, 44], [18, 44]];      // where each arm leaves the body
    for (var z = 0; z <= 22; z += 1.5) {
      var f = 0.45 + 0.55 * (z / 22);
      var L = el("d3-layer", "transform: translateZ(" + z + "px)", model);
      if (z >= 4 && z <= 10) V1M.forEach(function (m, i) {                     // arms
        var x0 = C + ROOT[i][0], y0 = C + ROOT[i][1], x1 = C + m[0], y1 = C + m[1];
        var len = Math.hypot(x1 - x0, y1 - y0), ang = Math.atan2(y1 - y0, x1 - x0) * 180 / Math.PI;
        el("v1-arm", "left:" + x0 + "px;top:" + y0 + "px;width:" + len + "px;background:" + shade("#202020", f) + ";transform:rotate(" + ang + "deg)", L);
        el("v1-sleeve", "left:" + (x0 + (x1 - x0) * 0.7) + "px;top:" + (y0 + (y1 - y0) * 0.7) + "px;background:" + shade("#e4e6e8", f) + ";transform:translate(-50%,-50%) rotate(" + ang + "deg)", L);
      });
      if (z <= 15) el("v1-body", "background:" + shade("#1a1a1a", f), L);           // frame / battery stack
      if (z <= 18) V1M.forEach(function (m) {                                     // motors: dark base, silver bell
        el("d3-motor", "left:" + (C + m[0]) + "px;top:" + (C + m[1]) + "px;width:24px;height:24px;margin:-12px 0 0 -12px;background:" +
           shade(z > 11 ? "#bfc4c9" : "#2a2a2a", f), L);
      });
      if (z >= 17) el("v1-dome", "background:" + shade("#1c1c1c", 0.7 + 0.3 * (z - 17) / 5) + ";transform:scale(" + (1 - Math.pow((z - 17) / 6, 2) * 0.5) + ")", L);
    }
    var top = el("d3-layer", "transform: translateZ(15.8px)", model);
    el("v1-pcb", "", top, '<b class="hole h1"></b><b class="hole h2"></b><b class="hole h3"></b><b class="hole h4"></b>' +
       '<b class="ic i1"></b><b class="ic i2"></b><b class="ic i3"></b><b class="cam"></b><b class="hdr"></b><span class="led g"></span><b class="tail"></b>');
    var cable = el("d3-layer", "transform: translateZ(12px)", model);
    el("v1-cable", "", cable);
    var dt = el("d3-layer", "transform: translateZ(22.6px)", model);
    el("v1-dometop", "", dt, '<span class="led b"></span>');
    V1M.forEach(function (m) {
      el("v1-cap", "left:" + (C + m[0]) + "px;top:" + (C + m[1]) + "px", el("d3-layer", "transform: translateZ(19.5px)", model));
    });
    var pl = el("d3-layer", "transform: translateZ(22px)", model);
    V1M.forEach(function (m, i) {
      var p = el("d3-prop" + (i === 1 || i === 2 ? " ccw" : ""), "left:" + (C + m[0]) + "px;top:" + (C + m[1]) + "px", pl);
      el("disc", "", p);
      for (var a = 0; a < 3; a++) el("blade", "transform: translate(-50%,-100%) rotate(" + (a * 120) + "deg)", p);
      el("hub", "", p);
    });
    return model;
  }

  function build(host) {
    if (host.getAttribute("data-model") === "voxl1") return buildV1(host);
    var scene = el("d3-scene", "", host);
    var model = el("d3-model", "", scene);
    el("d3-shadow", "", model);

    // Extruded solid: stack thin layers from z = 0 to the top of each part.
    for (var z = 0; z <= 24; z += 1.5) {
      var f = 0.45 + 0.55 * (z / 24);                           // lower layers darker
      var L = el("d3-layer", "transform: translateZ(" + z + "px)", model);
      if (z <= 9) {                                            // arms
        el("d3-arm", "background:" + shade("#2a2a2a", f) + ";transform: translate(-50%,-50%) rotate(45deg)", L);
        el("d3-arm", "background:" + shade("#2a2a2a", f) + ";transform: translate(-50%,-50%) rotate(-45deg)", L);
      }
      if (z <= 18) el("d3-body", "background:" + shade("#1b1b1b", f), L);   // frame / stack
      if (z <= 21) MOT.forEach(function (m) {                                 // motors
        el("d3-motor", "left:" + (C + m[0]) + "px;top:" + (C + m[1]) + "px;background:" + shade(z > 15 ? "#a8844f" : "#2b2b2b", f), L);
      });
      if (z >= 18) el("d3-puck", "background:" + shade("#202020", 0.7 + 0.3 * (z - 18) / 6), L);   // GPS puck
    }

    // Top details
    var top18 = el("d3-layer", "transform: translateZ(18.6px)", model);
    el("d3-pcb", "", top18, '<i class="fan"></i><b class="chip c1"></b><b class="chip c2"></b><b class="hdr"></b><span class="led g"></span>');
    var top25 = el("d3-layer", "transform: translateZ(25px)", model);
    el("d3-pucktop", "", top25, '<span class="arrow"></span>M8N<span class="led b"></span>');
    var tape = el("d3-layer", "transform: translateZ(9.5px)", model);
    MOT.forEach(function (m) {
      el("d3-tape", "left:" + (C + m[0] * 0.72) + "px;top:" + (C + m[1] * 0.72) + "px;transform: translate(-50%,-50%) rotate(" + (m[0] * m[1] > 0 ? 45 : -45) + "deg)", tape);
    });

    // Propellers
    var pl = el("d3-layer", "transform: translateZ(23px)", model);
    MOT.forEach(function (m, i) {
      var p = el("d3-prop" + (i === 1 || i === 2 ? " ccw" : ""), "left:" + (C + m[0]) + "px;top:" + (C + m[1]) + "px", pl);
      el("disc", "", p);
      for (var a = 0; a < 3; a++) el("blade", "transform: translate(-50%,-100%) rotate(" + (a * 120) + "deg)", p);
      el("hub", "", p);
    });
    return model;
  }

  var drones = [];
  document.querySelectorAll(".drone3d").forEach(function (host) {
    if (host.getAttribute("data-mode") === "page" && !(document.getElementById("voxl-slot") && document.getElementById("landing-pad"))) return;
    drones.push({ host: host, model: build(host), mode: host.getAttribute("data-mode") || "page",
                  x: 0, y: null, s: 1, tilt: 0, yaw: 0, lastScroll: window.scrollY });
  });
  if (!drones.length) return;

  function clamp(v, a, b) { return Math.max(a, Math.min(b, v)); }
  function ease(t) { return t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; }
  function lerp(a, b, t) { return a + (b - a) * t; }

  // Page mode: start exactly on the hero slot, glide down the right side, land on #landing-pad at the end of the page.
  function pageTarget(d) {
    var W = d.host.offsetWidth, vw = window.innerWidth, vh = window.innerHeight;
    var maxS = Math.max(1, document.documentElement.scrollHeight - vh);
    var p = clamp(window.scrollY / maxS, 0, 1);
    var slot = document.getElementById("voxl-slot"), pad = document.getElementById("landing-pad");
    var sr = slot.getBoundingClientRect(), pr = pad.getBoundingClientRect();
    var sDocY = sr.top + window.scrollY, pDocY = pr.top + window.scrollY;
    var s0 = slot.offsetWidth / W;
    var sMid = vw < 900 ? 0.36 : (vw < 1440 ? 0.48 : 0.62);
    var s1 = (pad.offsetWidth * 1.05) / W;
    var a = ease(clamp(p / 0.14, 0, 1)), b = ease(clamp((p - 0.86) / 0.14, 0, 1));
    var s = lerp(lerp(s0, sMid, a), s1, b);
    var midX = vw - W * sMid - (vw < 900 ? 4 : 14);
    var padX = pr.left + pr.width / 2 - (W * s1) / 2;
    var x = lerp(lerp(sr.left, midX, a), padX, b);
    var startY = sDocY;                                           // slot's screen position at scroll 0
    var endY = (pDocY - maxS) + pr.height / 2 - (W * s1) / 2;      // pad's screen position at the bottom
    var midY = vh * 0.45 - (W * sMid) / 2;
    var y = p < 0.14 ? lerp(startY, midY, a) : (p > 0.86 ? lerp(midY, endY, b) : midY + (p - 0.14) / 0.72 * (vh * 0.12));
    if (p > 0.86) y = lerp(midY + vh * 0.12, endY, b);
    return { p: p, x: x, y: y, s: s };
  }

  function laneTarget(d) {
    var stage = d.host.parentNode, lane = stage.parentNode;
    var r = lane.getBoundingClientRect();
    var moved = stage.getBoundingClientRect().top - r.top;
    var p2 = clamp(moved / Math.max(1, r.height - stage.clientHeight), 0, 1);
    var pad = stage.querySelector(".pad"), padH = pad ? pad.offsetHeight : 0;
    return { p: p2, x: 0, y: p2 * Math.max(0, stage.clientHeight - padH / 2 - d.host.offsetHeight / 2), s: 1 };
  }

  function target(d) { return d.mode === "page" ? pageTarget(d) : laneTarget(d); }

  var t0 = performance.now();
  function frame(now) {
    drones.forEach(function (d) {
      if (d.mode === "show") {                                      // Current projects picture: hover and turn in place
        var tt = (now - t0) / 1000;
        d.host.style.transform = "translateY(" + (reduce ? 0 : Math.sin(tt * 1.6) * 6) + "px)";
        d.model.style.transform = "rotateX(58deg) rotateY(" + (reduce ? 0 : 6 * Math.sin(tt * 0.9)) + "deg) rotateZ(" + (reduce ? -30 : -30 + tt * 18) + "deg)";
        return;
      }
      var t = target(d);
      if (d.y === null || reduce) { d.x = t.x; d.y = t.y; d.s = t.s; }
      var k = 0.045;                                                // slow, smooth glide
      d.x += (t.x - d.x) * k; d.y += (t.y - d.y) * k; d.s += (t.s - d.s) * k;
      var v = window.scrollY - d.lastScroll; d.lastScroll = window.scrollY;
      d.tilt += (clamp(v * 0.5, -14, 14) - d.tilt) * 0.05;          // pitch forward while moving
      var hover = reduce ? 0 : Math.sin((now - t0) / 700) * 4 * (1 - Math.pow(t.p, 6));
      var yaw = -25 + t.p * 70;                                     // slowly turns while descending
      var land = d.mode === "lane" ? 1 - 0.1 * Math.max(0, (t.p - 0.85) / 0.15) : 1;
      if (d.mode === "page") {
        var pt = document.querySelector(".proj-track"), hide = 0;
        if (pt) { var pr2 = pt.getBoundingClientRect(), vh2 = window.innerHeight; hide = pr2.top < vh2 * 0.35 && pr2.bottom > vh2 * 0.65 ? 1 : 0; }
        d.fade = (d.fade || 0) + (hide - (d.fade || 0)) * 0.08;
        d.host.style.opacity = (1 - d.fade).toFixed(3);
      }
      if (d.mode === "page") d.host.style.transform = "translate(" + d.x + "px," + (d.y + hover) + "px) scale(" + d.s + ")";
      else d.host.style.transform = "translateY(" + (d.y + hover) + "px)";
      d.model.style.transform = "rotateX(" + (58 - d.tilt) + "deg) rotateZ(" + yaw + "deg) scale(" + land + ")";
      d.model.querySelector(".d3-shadow").style.opacity = 0.25 + 0.6 * t.p;
    });
    requestAnimationFrame(frame);
  }
  requestAnimationFrame(frame);
})();
