(function () {
  "use strict";
  // Mobile menu
  var btn = document.querySelector(".menu-btn"), drawer = document.getElementById("drawer");
  if (btn && drawer) {
    var close = function (focusBtn) { btn.setAttribute("aria-expanded", "false"); drawer.hidden = true; if (focusBtn) btn.focus(); };
    btn.addEventListener("click", function () {
      var open = btn.getAttribute("aria-expanded") === "true";
      if (open) { close(false); return; }
      btn.setAttribute("aria-expanded", "true"); drawer.hidden = false;
      var first = drawer.querySelector("a"); if (first) first.focus();
    });
    document.addEventListener("keydown", function (e) { if (e.key === "Escape" && !drawer.hidden) close(true); });
    window.matchMedia("(min-width: 1101px)").addEventListener("change", function (m) { if (m.matches) close(false); });
  }

  // Before / after sliders
  document.querySelectorAll("[data-ba]").forEach(function (ba) {
    var r = ba.querySelector(".ba__range");
    var set = function () { ba.style.setProperty("--pos", r.value + "%"); r.setAttribute("aria-valuetext", r.value + "% after photo shown"); };
    r.addEventListener("input", set); set();
  });

  // Project filter
  var chips = document.querySelectorAll(".chip[data-filter]");
  if (chips.length) {
    var tiles = document.querySelectorAll("[data-tiles] [data-cat]"), live = document.querySelector("[data-count]");
    chips.forEach(function (c) {
      c.addEventListener("click", function () {
        var f = c.getAttribute("data-filter"), n = 0;
        chips.forEach(function (x) { x.setAttribute("aria-pressed", String(x === c)); });
        tiles.forEach(function (t) { var show = f === "All" || t.getAttribute("data-cat") === f; t.hidden = !show; if (show) n++; });
        if (live) live.textContent = n + " project" + (n === 1 ? "" : "s") + " shown";
      });
    });
  }

  // Quote form
  var form = document.getElementById("quote");
  if (!form) return;
  var params = new URLSearchParams(location.search);
  if (params.get("service")) { var sel = form.querySelector("#f-service"); if (sel) sel.value = params.get("service"); }
  if (params.get("financing") === "yes") { var fin = form.querySelector("#f-fin"); if (fin) fin.checked = true; }

  var rules = {
    "f-name": function (v) { return v.trim().length > 1; },
    "f-phone": function (v) { return v.replace(/\D/g, "").replace(/^1/, "").length === 10; },
    "f-email": function (v) { return /^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v.trim()); },
    "f-service": function (v) { return v !== ""; }
  };
  var check = function (id) {
    var el = document.getElementById(id), err = document.getElementById(id + "-err"), ok = rules[id](el.value);
    if (ok) { el.removeAttribute("aria-invalid"); err.hidden = true; } else { el.setAttribute("aria-invalid", "true"); err.hidden = false; }
    return ok;
  };
  Object.keys(rules).forEach(function (id) {
    var el = document.getElementById(id);
    el.addEventListener("blur", function () { if (el.value) check(id); });
    el.addEventListener("input", function () { if (el.getAttribute("aria-invalid")) check(id); });
  });
  var status = form.querySelector(".form__status");
  form.addEventListener("submit", function (e) {
    e.preventDefault();
    var bad = Object.keys(rules).filter(function (id) { return !check(id); });
    if (bad.length) { document.getElementById(bad[0]).focus(); return; }
    var data = {}; new FormData(form).forEach(function (v, k) { data[k] = v; });
    if (data.company_website) return; // bot
    delete data.company_website;
    data.page = location.pathname; data.submitted_at = new Date().toISOString();
    var endpoint = form.getAttribute("data-endpoint");
    var submit = form.querySelector("button[type=submit]"), label = submit.textContent;
    if (!endpoint) {
      var body = Object.keys(data).map(function (k) { return k + ": " + data[k]; }).join("\n");
      location.href = "mailto:" + form.getAttribute("data-email") + "?subject=" + encodeURIComponent("Estimate request — " + data.name) + "&body=" + encodeURIComponent(body);
      return;
    }
    submit.disabled = true; submit.textContent = "Sending…"; status.hidden = true;
    // Zapier Catch Hooks accept form-encoded posts without a CORS preflight.
    fetch(endpoint, { method: "POST", body: new URLSearchParams(data) })
      .then(function (r) { if (!r.ok) throw new Error(r.status); location.href = "/thank-you/"; })
      .catch(function () {
        submit.disabled = false; submit.textContent = label; status.hidden = false;
        status.textContent = "Sorry — that didn't send. Please call " + document.querySelector(".phone").getAttribute("aria-label").replace("Call ", "") + " or try again.";
        status.focus();
      });
  });
  status.setAttribute("tabindex", "-1");
})();
