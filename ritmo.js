(function () {
  "use strict";
  var d = document, root = d.documentElement, C = window.RITMO_CONFIG || {}, T = window.RITMO_T || {};
  var $ = function (s, c) { return (c || d).querySelector(s); };
  var $$ = function (s, c) { return Array.prototype.slice.call((c || d).querySelectorAll(s)); };
  var calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* scale of the first screen */
  function fit() {
    var w = root.clientWidth;
    root.style.setProperty("--k", Math.min(w, 2200) / 1672);
    var s = $(".scene-wrap"), r = $(".rig-wrap");
    if (s && w < 1100) {
      var ks = Math.max(s.clientWidth / 873, 0.43);
      s.style.setProperty("--ks", ks);
      $(".scene").style.marginLeft = (s.clientWidth - 873 * ks) / 2 + "px";
      var kr = r.clientWidth / 428;
      r.style.setProperty("--kr", kr);
    } else if (s) { $(".scene").style.marginLeft = ""; }
  }
  function fitArt() { $$("[data-fit]").forEach(function (el) { el.style.setProperty("--fk", el.clientWidth / +el.dataset.fit); }); }
  fit(); fitArt(); addEventListener("resize", function () { fit(); fitArt(); });

  /* header, menu, language */
  var top = $(".top"), menu = $(".menu"), burger = $(".burger");
  function onScroll() {
    top.classList.toggle("solid", scrollY > 12);
    var rail = $(".rail"); if (rail) rail.classList.toggle("show", scrollY > innerHeight * 0.6);
    if (!calm && innerWidth >= 1100 && scrollY < 900) {
      $$("[data-depth]").forEach(function (el) { el.style.translate = "0 " + (scrollY * +el.dataset.depth).toFixed(1) + "px"; });
    }
  }
  addEventListener("scroll", onScroll, { passive: true }); onScroll();
  burger.addEventListener("click", function () {
    var o = menu.classList.toggle("open"); burger.setAttribute("aria-expanded", o);
  });
  $$(".has-drop>button,.lang-btn").forEach(function (b) {
    b.addEventListener("click", function () {
      var p = b.parentNode, o = !p.classList.contains("open");
      $$(".has-drop.open,.lang.open").forEach(function (x) { x.classList.remove("open"); });
      p.classList.toggle("open", o); b.setAttribute("aria-expanded", o);
    });
  });
  d.addEventListener("click", function (e) {
    if (!e.target.closest(".has-drop,.lang")) $$(".has-drop.open,.lang.open").forEach(function (x) { x.classList.remove("open"); });
  });
  d.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    $$(".has-drop.open,.lang.open").forEach(function (x) { x.classList.remove("open"); });
    menu.classList.remove("open"); burger.setAttribute("aria-expanded", "false");
    if (d.activeElement && d.activeElement.closest(".menu,.lang")) d.activeElement.blur();
  });

  /* dialogs */
  var lead = $("#lead"), video = $("#video");
  $$("[data-lead]").forEach(function (b) {
    b.addEventListener("click", function (e) {
      e.preventDefault();
      var f = $("form", lead);
      if (b.dataset.topic) f.elements.topic.value = b.dataset.topic;
      if (b.dataset.channel) f.elements.channel.value = b.dataset.channel;
      f.dataset.t = Date.now(); lead.showModal();
    });
  });
  $$("[data-video]").forEach(function (b) {
    b.addEventListener("click", function () {
      var box = $(".video-box", video);
      if (C.videoUrl) {
        var file = /\.(mp4|webm)($|\?)/i.test(C.videoUrl), el = d.createElement(file ? "video" : "iframe");
        el.src = C.videoUrl;
        if (file) { el.controls = true; el.autoplay = true; } else { el.allowFullscreen = true; el.title = "RITMO"; }
        box.textContent = ""; box.appendChild(el);
      }
      video.showModal();
    });
  });
  $$("dialog").forEach(function (m) {
    $(".x", m).addEventListener("click", function () { m.close(); });
    m.addEventListener("click", function (e) { if (e.target === m) m.close(); });
    m.addEventListener("close", function () { var v = $("video,iframe", m); if (v) v.remove(); });
  });

  /* messengers: direct link when configured, otherwise the request form */
  $$("[data-chan]").forEach(function (a) {
    var url = C[a.dataset.chan];
    if (url && /^https:\/\//.test(url)) { a.href = url; a.target = "_blank"; a.rel = "noopener"; return; }
    a.addEventListener("click", function (e) {
      e.preventDefault();
      var f = $("form", lead); f.elements.channel.value = a.dataset.chan; f.dataset.t = Date.now(); lead.showModal();
    });
  });

  /* request form */
  $$("form.form").forEach(function (f) {
    f.dataset.t = Date.now();
    f.addEventListener("submit", function (e) {
      e.preventDefault();
      var msg = $(".form-msg", f), bad = null;
      function say(t, c) { msg.textContent = t; msg.className = "form-msg " + (c || ""); }
      $$("input,select,textarea", f).forEach(function (i) {
        if (i.name === "website") return;
        var v = (i.value || "").trim(), ok = i.checkValidity() && (!i.required || i.type === "checkbox" || v.length > 0);
        if (i.name === "phone" && v && !/^[+\d][\d\s().-]{5,}$/.test(v)) ok = false;
        if (i.name === "phone" && !v && /whatsapp|phone/.test(f.elements.channel.value)) ok = false;
        i.setAttribute("aria-invalid", !ok); if (!ok && !bad) bad = i;
      });
      if (bad) { say(T.invalid, "err"); bad.focus(); return; }
      if (f.elements.website.value || Date.now() - +f.dataset.t < 2500) { say(T.spam, "err"); return; }
      var data = {};
      new FormData(f).forEach(function (v, k) { if (k !== "website") data[k] = String(v).trim().slice(0, 3000); });
      data.lang = root.lang; data.page = location.pathname;
      var btn = $("button[type=submit]", f);
      if (C.formEndpoint) {
        btn.disabled = true; say(T.sending);
        fetch(C.formEndpoint, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(data) })
          .then(function (r) { if (!r.ok) throw 0; f.reset(); say(T.sent, "ok"); })
          .catch(function () { say(T.fail + " " + C.email, "err"); })
          .finally(function () { btn.disabled = false; });
        return;
      }
      var body = $$("[data-label]", f).map(function (i) {
        var v = i.tagName === "SELECT" ? i.options[i.selectedIndex].text : i.value;
        return i.dataset.label + ": " + v;
      }).join("\n");
      if (navigator.clipboard) navigator.clipboard.writeText(body).catch(function () {});
      location.href = "mailto:" + C.email + "?subject=" + encodeURIComponent("RITMO — " + data.name) + "&body=" + encodeURIComponent(body.slice(0, 1800));
      say(T.mail + " " + C.email, "ok");
    });
  });

  /* tab groups: [data-tabs] buttons switch [data-pane] inside the same [data-group] */
  $$("[data-group]").forEach(function (g) {
    var btns = $$("[data-tab]", g), auto = null;
    function pick(i) {
      btns.forEach(function (b, n) { b.setAttribute("aria-selected", n === i); });
      $$("[data-pane]", g).forEach(function (p) {
        var on = +p.dataset.pane === i;
        if (p.classList.contains("app")) p.classList.toggle("on", on); else p.hidden = !on;
      });
    }
    btns.forEach(function (b, i) { b.addEventListener("click", function () { clearInterval(auto); pick(i); }); });
  });

  /* messenger channel in the agent demo */
  $$("[data-ch]").forEach(function (b) {
    b.addEventListener("click", function () {
      $$("[data-ch]", b.parentNode).forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
    });
  });

  /* website showcase */
  $$("[data-sites]").forEach(function (g) {
    var btns = $$("[data-site]", g);
    btns.forEach(function (b) {
      b.addEventListener("click", function () {
        var s = JSON.parse(b.dataset.site);
        btns.forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
        $$(".site", g).forEach(function (el) {
          el.style.setProperty("--sbg", s[0]); el.style.setProperty("--sfg", s[1]); el.style.setProperty("--sart", s[2]);
          $(".sn", el).textContent = s[3]; $(".st", el).textContent = s[4];
        });
      });
    });
  });

  /* appear on scroll */
  if ("IntersectionObserver" in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } });
    }, { rootMargin: "0px 0px -8% 0px" });
    $$(".rise").forEach(function (el) { io.observe(el); });
  } else $$(".rise").forEach(function (el) { el.classList.add("in"); });
})();
