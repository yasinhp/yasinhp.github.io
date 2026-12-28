(function () {
  "use strict";
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Fade sections in as they enter the viewport */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduce) {
    var ro = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add("in"); ro.unobserve(e.target); }
      });
    }, { threshold: 0.12 });
    reveals.forEach(function (el) { ro.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("in"); });
  }

  /* Run a callback each time an element comes into view */
  function onView(el, cb, threshold) {
    if (!el) return;
    if (!("IntersectionObserver" in window)) { cb(); return; }
    new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { if (e.isIntersecting) cb(); });
    }, { threshold: threshold || 0.4 }).observe(el);
  }

  /* Animate a point along an SVG path. step(pt, angleDeg, t) is called each frame. */
  function along(path, duration, step, done) {
    var len = path.getTotalLength(), t0 = null;
    function frame(ts) {
      if (t0 === null) t0 = ts;
      var t = Math.min(1, (ts - t0) / duration);
      var e = t < 0.5 ? 2 * t * t : 1 - Math.pow(-2 * t + 2, 2) / 2; // ease in-out
      var d = e * len, p = path.getPointAtLength(d);
      var q = path.getPointAtLength(Math.min(len, d + 1)), r = path.getPointAtLength(Math.max(0, d - 1));
      var ang = Math.atan2(q.y - r.y, q.x - r.x) * 180 / Math.PI;
      step(p, ang, e);
      if (t < 1) requestAnimationFrame(frame); else if (done) done();
    }
    requestAnimationFrame(frame);
  }

  /* ---- Jackal: drives around the cones when the arena comes into view ---- */
  var jpath = document.getElementById("jpath"), jtrail = document.getElementById("jtrail"),
      jackal = document.getElementById("jackalbot"), replay = document.getElementById("replay");
  if (jpath && jackal) {
    var jlen = jpath.getTotalLength(), running = false;
    jtrail.style.strokeDasharray = jlen;
    function place(p, a) { jackal.setAttribute("transform", "translate(" + p.x + "," + p.y + ") rotate(" + a + ")"); }
    function drive() {
      if (running) return;
      running = true;
      if (reduce) { place(jpath.getPointAtLength(jlen), 0); jtrail.style.strokeDashoffset = 0; running = false; return; }
      along(jpath, 5200, function (p, a, e) { place(p, a); jtrail.style.strokeDashoffset = jlen * (1 - e); },
        function () { running = false; });
    }
    place(jpath.getPointAtLength(0), -60);
    jtrail.style.strokeDashoffset = jlen;
    var driven = false;
    onView(document.getElementById("arena"), function () { if (!driven) { driven = true; drive(); } }, 0.5);
    replay.addEventListener("click", drive);
  }

  /* ---- Bio-printer: nozzle traces the lattice, T and P bars settle to setpoint ---- */
  var lattice = document.getElementById("lattice"), nozzle = document.getElementById("nozzle"),
      gantry = document.getElementById("gantry"), barT = document.getElementById("barT"), barP = document.getElementById("barP");
  if (lattice && nozzle) {
    var llen = lattice.getTotalLength(), printing = false;
    lattice.style.strokeDasharray = llen;
    lattice.style.strokeDashoffset = llen;
    function printLoop() {
      if (printing) return;
      printing = true;
      if (reduce) { lattice.style.strokeDashoffset = 0; nozzle.setAttribute("transform", "translate(210,246)"); return; }
      var tStart = performance.now();
      along(lattice, 9000, function (p, a, e) {
        nozzle.setAttribute("transform", "translate(" + p.x + "," + (p.y - 4) + ")");
        gantry.setAttribute("transform", "translate(0," + (p.y - 4 - 74 - 132) + ")");
        lattice.style.strokeDashoffset = llen * (1 - e);
        // simple damped response toward the setpoint (illustrative)
        var k = (performance.now() - tStart) / 1000;
        var damp = Math.exp(-1.3 * k) * Math.cos(5 * k);
        barT.setAttribute("width", Math.max(4, 42 * (1 - damp)));
        barP.setAttribute("width", Math.max(4, 36 * (1 - damp * 0.9)));
      }, function () { printing = false; setTimeout(function () { lattice.style.strokeDashoffset = llen; printLoop(); }, 1500); });
    }
    nozzle.setAttribute("transform", "translate(100,246)");
    var started = false;
    onView(document.getElementById("printer"), function () { if (!started) { started = true; printLoop(); } }, 0.3);
  }

  /* ---- Solar robot: sweeps the panel, dust disappears behind it ---- */
  var cleaner = document.getElementById("cleaner"), dirt = document.getElementById("dirtclip"), outbar = document.getElementById("outbar");
  if (cleaner && dirt) {
    var sweeping = false;
    function sweep() {
      if (sweeping) return;
      sweeping = true;
      if (reduce) { dirt.setAttribute("x", 420); dirt.setAttribute("width", 0); outbar.setAttribute("width", 420); return; }
      var t0 = null, dur = 5000;
      function frame(ts) {
        if (t0 === null) t0 = ts;
        var t = Math.min(1, (ts - t0) / dur), x = t * 400;
        cleaner.setAttribute("transform", "translate(" + x + ",0)");
        dirt.setAttribute("x", x + 40);
        dirt.setAttribute("width", Math.max(0, 420 - x - 40));
        outbar.setAttribute("width", 120 + 300 * t);
        if (t < 1) requestAnimationFrame(frame);
        else setTimeout(function () {
          cleaner.setAttribute("transform", "translate(0,0)"); dirt.setAttribute("x", 0); dirt.setAttribute("width", 420);
          outbar.setAttribute("width", 120); sweeping = false; sweep();
        }, 1800);
      }
      requestAnimationFrame(frame);
    }
    var swept = false;
    onView(document.getElementById("solarsvg"), function () { if (!swept) { swept = true; sweep(); } }, 0.3);
  }
})();

/* Education carousel: arrows, step buttons, swipe, gentle auto-advance */
(function () {
  "use strict";
  var c = document.getElementById("edu");
  if (!c) return;
  var track = c.querySelector(".track"), slides = c.querySelectorAll(".slide"), btns = c.querySelectorAll(".steps-nav button");
  var i = 0, n = slides.length, timer = null;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  function go(k) {
    i = (k + n) % n;
    track.style.transform = "translateX(" + (-100 * i) + "%)";
    slides.forEach(function (s, j) { s.classList.toggle("active", j === i); s.setAttribute("aria-hidden", j !== i); });
    btns.forEach(function (b, j) { b.classList.toggle("on", j === i); });
  }
  function auto() { clearInterval(timer); if (!reduce) timer = setInterval(function () { go(i + 1); }, 7000); }
  c.querySelector(".prev").addEventListener("click", function () { go(i - 1); auto(); });
  c.querySelector(".next").addEventListener("click", function () { go(i + 1); auto(); });
  btns.forEach(function (b) { b.addEventListener("click", function () { go(+b.getAttribute("data-i")); auto(); }); });
  c.addEventListener("mouseenter", function () { clearInterval(timer); });
  c.addEventListener("mouseleave", auto);
  var x0 = null;
  c.addEventListener("pointerdown", function (e) { x0 = e.clientX; });
  c.addEventListener("pointerup", function (e) {
    if (x0 === null) return;
    var dx = e.clientX - x0; x0 = null;
    if (Math.abs(dx) > 50) { go(i + (dx < 0 ? 1 : -1)); auto(); }
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "ArrowRight") { go(i + 1); auto(); } else if (e.key === "ArrowLeft") { go(i - 1); auto(); }
  });
  go(0); auto();
})();

/* Current projects (About): the section is pinned; scrolling through it switches the project shown. */
(function () {
  "use strict";
  var track = document.querySelector(".proj-track");
  if (!track) return;
  var slides = track.querySelectorAll(".proj-slide"), vis = track.querySelectorAll(".proj-vis"),
      dots = track.querySelectorAll(".proj-dots button"), stage = track.querySelector(".proj-stage"), n = slides.length, cur = 0;
  function show(i) {
    if (i === cur) return;
    [slides, vis, dots].forEach(function (L) {
      L.forEach(function (e, k) { e.classList.toggle("is-on", k === i); e.classList.toggle("was", k < i); });
    });
    cur = i;
  }
  function progress() {
    var r = track.getBoundingClientRect(), span = Math.max(1, r.height - stage.offsetHeight);
    return Math.max(0, Math.min(1, -(r.top - stage.offsetTop) / span));
  }
  var phone = window.matchMedia("(max-width: 900px)");
  function onScroll() {
    if (phone.matches) {                       // stacked layout: each picture and text fades in as it comes into view
      var vh = window.innerHeight;
      [slides, vis].forEach(function (L) {
        L.forEach(function (e) { if (e.getBoundingClientRect().top < vh * 0.88) e.classList.add("is-on"); });
      });
      cur = -1;                                // re-sync if the window is widened again
      return;
    }
    show(Math.min(n - 1, Math.floor(progress() * n * 0.999)));
  }
  window.addEventListener("scroll", onScroll, { passive: true });
  window.addEventListener("resize", onScroll);
  onScroll();
  dots.forEach(function (b, i) {
    b.addEventListener("click", function () {
      var r = track.getBoundingClientRect(), span = r.height - stage.offsetHeight, top = r.top + window.scrollY - stage.offsetTop;
      window.scrollTo({ top: top + span * (i + 0.5) / n, behavior: "smooth" });
    });
  });
})();

/* Paper videos (Publications): the picture opens a player; nothing is loaded before the click. */
(function () {
  "use strict";
  var btns = document.querySelectorAll(".pvid");
  if (!btns.length) return;
  var box = document.createElement("dialog");
  box.className = "vbox";
  box.innerHTML = '<div class="vhead"><span></span><button type="button" class="vclose">Close</button></div>';
  document.body.appendChild(box);
  var foot = document.createElement("div");
  foot.className = "vfoot";
  foot.innerHTML = '<button type="button" class="vlocal">YouTube not available? Play it here</button><a target="_blank" rel="noopener">Watch on YouTube &#8599;</a>';
  var current = null;
  function clear() {
    var v = box.querySelector("video"); if (v) { v.pause(); v.removeAttribute("src"); v.load(); v.remove(); }
    var f = box.querySelector("iframe"); if (f) f.remove();
    foot.remove();
  }
  function playLocal(b) {
    var v = document.createElement("video");
    v.controls = true; v.playsInline = true; v.src = b.dataset.video;
    if (b.dataset.vtt) {
      var t = document.createElement("track");
      t.kind = "captions"; t.srclang = "en"; t.label = "English"; t.src = b.dataset.vtt;
      v.appendChild(t);
    }
    box.appendChild(v);
    var p = v.play(); if (p) p.catch(function () {});
  }
  function playYouTube(b) {
    var f = document.createElement("iframe");
    f.title = b.dataset.title;
    f.allow = "autoplay; encrypted-media; fullscreen; picture-in-picture";
    f.allowFullscreen = true;
    f.referrerPolicy = "strict-origin-when-cross-origin";
    f.src = "https://www.youtube-nocookie.com/embed/" + b.dataset.yt + "?autoplay=1&rel=0&playsinline=1";
    box.appendChild(f);
    foot.querySelector("a").href = "https://www.youtube.com/watch?v=" + b.dataset.yt;
    box.appendChild(foot);
  }
  btns.forEach(function (b) {
    b.addEventListener("click", function () {
      current = b;
      box.querySelector(".vhead span").textContent = b.dataset.title;
      box.setAttribute("aria-label", b.dataset.title);
      if (b.dataset.yt) playYouTube(b); else playLocal(b);
      box.showModal();
    });
  });
  foot.querySelector(".vlocal").addEventListener("click", function () {
    clear(); playLocal(current); box.querySelector("video").focus();
  });
  box.querySelector(".vclose").addEventListener("click", function () { box.close(); });
  box.addEventListener("click", function (e) { if (e.target === box) box.close(); });
  box.addEventListener("close", clear);
})();
