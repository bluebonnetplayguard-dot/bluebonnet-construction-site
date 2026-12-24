/* Bluebonnet Construction Group — site behavior. No dependencies. */
(function () {
  "use strict";
  var d = document, root = d.documentElement;
  var reduce = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };

  /* Pause SVG (SMIL) water animations for people who prefer less motion */
  if (reduce) $$("svg.art").forEach(function (s) { if (s.pauseAnimations) s.pauseAnimations(); });

  /* Header: transparent over dark heroes, solid after scrolling */
  var hdr = $(".hdr");
  if (hdr && hdr.classList.contains("hdr--over")) {
    var hero = hdr.classList.contains("hdr--banner") && $(".banner");
    var onScroll = function () {
      /* on the homepage, wait until the banner's own logo has scrolled under the header */
      var at = hero ? Math.max(40, hero.offsetHeight * 0.55 - hdr.offsetHeight) : 40;
      hdr.classList.toggle("is-solid", window.scrollY > at || !!(drawer && !drawer.hidden));
    };
    onScroll(); window.addEventListener("scroll", onScroll, { passive: true });
  }

  /* Mobile drawer */
  var mb = $(".menu-btn"), drawer = $("#drawer");
  if (mb && drawer) {
    var closeDrawer = function (focus) { mb.setAttribute("aria-expanded", "false"); drawer.hidden = true; d.body.style.overflow = ""; if (focus) mb.focus(); };
    mb.addEventListener("click", function () {
      if (mb.getAttribute("aria-expanded") === "true") return closeDrawer(false);
      mb.setAttribute("aria-expanded", "true"); drawer.hidden = false; d.body.style.overflow = "hidden";
      if (hdr) hdr.classList.add("is-solid");
    });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && !drawer.hidden) closeDrawer(true); });
    window.matchMedia("(min-width: 1081px)").addEventListener("change", function (m) { if (m.matches) closeDrawer(false); });
  }

  /* Services menu */
  var sb = $(".nav__svc button"), mega = $("#mega");
  if (sb && mega) {
    var setMega = function (open) { sb.setAttribute("aria-expanded", String(open)); mega.hidden = !open; };
    sb.addEventListener("click", function (e) { e.stopPropagation(); setMega(mega.hidden); });
    d.addEventListener("click", function (e) { if (!mega.hidden && !mega.contains(e.target)) setMega(false); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && !mega.hidden) { setMega(false); sb.focus(); } });
    mega.addEventListener("focusout", function (e) { if (!mega.contains(e.relatedTarget) && e.relatedTarget !== sb) setMega(false); });
  }

  /* Drawings draw themselves the first time they scroll into view */
  var arts = $$("svg.art");
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("is-in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -12% 0px", threshold: 0.15 });
    arts.forEach(function (a) { io.observe(a); });
  } else arts.forEach(function (a) { a.classList.add("is-in"); });

  /* Service explorer (ARIA tabs) */
  $$("[data-tabs]").forEach(function (wrap) {
    var tabs = $$("[role=tab]", wrap);
    var show = function (t, focus) {
      tabs.forEach(function (x) {
        var on = x === t; x.setAttribute("aria-selected", String(on)); x.tabIndex = on ? 0 : -1;
        var p = d.getElementById(x.getAttribute("aria-controls")); p.hidden = !on;
        if (on) { var a = $("svg.art", p); if (a) { a.classList.remove("is-in"); void a.getBoundingClientRect(); requestAnimationFrame(function () { a.classList.add("is-in"); }); } }
      });
      if (focus) t.focus();
      if (t.scrollIntoView && window.innerWidth < 1000) t.scrollIntoView({ block: "nearest", inline: "center", behavior: reduce ? "auto" : "smooth" });
    };
    tabs.forEach(function (t, i) {
      t.addEventListener("click", function () { show(t, false); });
      t.addEventListener("keydown", function (e) {
        var k = e.key, n = null;
        if (k === "ArrowDown" || k === "ArrowRight") n = tabs[(i + 1) % tabs.length];
        if (k === "ArrowUp" || k === "ArrowLeft") n = tabs[(i - 1 + tabs.length) % tabs.length];
        if (k === "Home") n = tabs[0]; if (k === "End") n = tabs[tabs.length - 1];
        if (n) { e.preventDefault(); show(n, true); }
      });
    });
  });

  /* Process: the drawing follows the step you're reading */
  var proc = $("[data-process]");
  if (proc) {
    var svg = $("svg.art", proc), groups = $$("[data-on]", svg), steps = $$(".proc__step", proc), num = $(".stage-n", svg);
    var setStage = function (n) {
      groups.forEach(function (g) {
        var r = g.getAttribute("data-on").split("-"), lo = +r[0], hi = +(r[1] || r[0]);
        g.classList.toggle("off", n < lo || n > hi);
      });
      steps.forEach(function (s, i) { s.classList.toggle("is-on", i === n - 1); });
      if (num) num.textContent = n;
    };
    setStage(1);
    if ("IntersectionObserver" in window) {
      var sio = new IntersectionObserver(function (es) {
        es.forEach(function (e) { if (e.isIntersecting) setStage(steps.indexOf(e.target) + 1); });
      }, { rootMargin: "-45% 0px -45% 0px" });
      steps.forEach(function (s) { sio.observe(s); });
    }
  }

  /* Before / after slider */
  $$("[data-ba]").forEach(function (ba) {
    var r = $(".ba__range", ba);
    var set = function () { ba.style.setProperty("--pos", r.value + "%"); r.setAttribute("aria-valuetext", r.value + "% of the after drawing shown"); };
    r.addEventListener("input", set); set();
  });

  /* Service-area map */
  var map = $("[data-map]");
  if (map) {
    var btns = $$("[data-city-btn]", map), card = $(".city-card", map);
    var pick = function (b) {
      var id = b.getAttribute("data-city-btn");
      btns.forEach(function (x) { x.setAttribute("aria-pressed", String(x === b)); });
      $$(".city", map).forEach(function (c) { c.classList.toggle("is-on", c.getAttribute("data-city") === id); });
      if (card) {
        $("h3", card).textContent = b.getAttribute("data-name");
        $("[data-county]", card).textContent = b.getAttribute("data-county");
        $("[data-dist]", card).textContent = b.getAttribute("data-dist");
        $("a", card).setAttribute("href", b.getAttribute("data-href"));
      }
    };
    btns.forEach(function (b) { b.addEventListener("click", function () { pick(b); }); });
    $$(".city", map).forEach(function (c) {
      c.addEventListener("click", function () { var b = $('[data-city-btn="' + c.getAttribute("data-city") + '"]', map); if (b) { pick(b); b.focus(); } });
    });
  }

  /* Estimate form: three steps, validation, Zapier hook or email fallback */
  var form = $("#quote");
  if (!form) return;
  var q = new URLSearchParams(location.search);
  if (q.get("service")) { var r0 = form.querySelector('input[name=service][value="' + q.get("service") + '"]'); if (r0) r0.checked = true; }
  if (q.get("financing") === "yes") { var fin = $("#f-fin", form); if (fin) fin.checked = true; }

  var stepEls = $$(".step", form), bars = $$(".qf__prog span", form), cur = 0;
  var back = $("[data-back]", form), next = $("[data-next]", form), send = $("[data-send]", form);
  var status = $(".form__status", form);
  var show = function (i, focus) {
    cur = i;
    stepEls.forEach(function (s, k) { s.hidden = k !== i; });
    bars.forEach(function (b, k) { b.classList.toggle("on", k <= i); });
    back.hidden = i === 0; next.hidden = i === stepEls.length - 1; send.hidden = i !== stepEls.length - 1;
    if (focus) { var lg = $("legend", stepEls[i]); lg.setAttribute("tabindex", "-1"); lg.focus(); }
  };
  var rules = {
    "f-name": function (v) { return v.trim().length > 1; },
    "f-phone": function (v) { return v.replace(/\D/g, "").replace(/^1/, "").length === 10; },
    "f-email": function (v) { return v.trim() === "" || /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); }
  };
  var check = function (id) {
    var el = d.getElementById(id), err = d.getElementById(id + "-err"), ok = rules[id](el.value);
    if (ok) el.removeAttribute("aria-invalid"); else el.setAttribute("aria-invalid", "true");
    err.hidden = ok; return ok;
  };
  Object.keys(rules).forEach(function (id) {
    var el = d.getElementById(id);
    el.addEventListener("blur", function () { if (el.value) check(id); });
    el.addEventListener("input", function () { if (el.getAttribute("aria-invalid")) check(id); });
  });
  var stepOk = function (i) {
    if (i === 0) {
      var picked = form.querySelector("input[name=service]:checked"), e0 = $("#svc-err", form);
      e0.hidden = !!picked; if (!picked) { form.querySelector("input[name=service]").focus(); return false; }
    }
    if (i === stepEls.length - 1) {
      var bad = Object.keys(rules).filter(function (id) { return !check(id); });
      if (bad.length) { d.getElementById(bad[0]).focus(); return false; }
    }
    return true;
  };
  root.classList.add("form-steps");
  next.addEventListener("click", function () { if (stepOk(cur)) show(cur + 1, true); });
  back.addEventListener("click", function () { show(cur - 1, true); });
  show(0, false);

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    if (cur !== stepEls.length - 1) { if (stepOk(cur)) show(cur + 1, true); return; }
    if (!stepOk(0)) { show(0, true); return; }
    if (!stepOk(cur)) return;
    var data = {}; new FormData(form).forEach(function (v, k) { data[k] = data[k] ? data[k] + ", " + v : v; });
    if (data.company_website) return; /* bot trap */
    delete data.company_website;
    data.page = location.pathname; data.submitted_at = new Date().toISOString();
    var endpoint = form.getAttribute("data-endpoint");
    if (!endpoint) {
      var body = Object.keys(data).map(function (k) { return k.replace(/_/g, " ") + ": " + data[k]; }).join("\n");
      location.href = "mailto:" + form.getAttribute("data-email") + "?subject=" + encodeURIComponent("Estimate request: " + data.name) + "&body=" + encodeURIComponent(body);
      return;
    }
    var label = send.textContent; send.disabled = true; send.textContent = "Sending…"; status.hidden = true;
    fetch(endpoint, { method: "POST", body: new URLSearchParams(data) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); location.href = form.getAttribute("data-thanks"); })
      .catch(function () {
        send.disabled = false; send.textContent = label; status.hidden = false;
        status.textContent = "Your request didn't send. Call or text " + form.getAttribute("data-phone") + ", or try again.";
        status.setAttribute("tabindex", "-1"); status.focus();
      });
  });
})();
