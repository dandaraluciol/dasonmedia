/* DASON — comportamento do site (sem bibliotecas): menu do celular, seletor Brasil | Portugal,
   figura de fluxo, formulário de diagnóstico. Sem rastreamento. */
(function () {
  "use strict";
  var d = document, RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  function $(s, r) { return (r || d).querySelector(s); }
  function $$(s, r) { return Array.prototype.slice.call((r || d).querySelectorAll(s)); }

  // ---------------------------------------------------------------- menu do celular (lista empilhada)
  var mb = $(".menu-btn"), mn = $("#mnav");
  if (mb && mn) {
    var lbl = [mb.textContent, mb.getAttribute("data-close")];
    function setMenu(open) {
      mn.hidden = !open; mb.setAttribute("aria-expanded", String(open)); mb.textContent = open ? lbl[1] : lbl[0];
      d.body.classList.toggle("menu-open", open);
      if (open) { var a = $("a", mn); if (a) a.focus(); }
    }
    mb.addEventListener("click", function () { setMenu(mn.hidden); });
    d.addEventListener("keydown", function (e) { if (e.key === "Escape" && !mn.hidden) { setMenu(false); mb.focus(); } });
    window.addEventListener("resize", function () { if (window.innerWidth > 960 && !mn.hidden) setMenu(false); });
  }

  // ---------------------------------------------------------------- seletor Brasil | Portugal (só existe quando os preços estão publicados)
  var KEY = "dason-market";
  function market() { try { return localStorage.getItem(KEY) === "pt" ? "pt" : "br"; } catch (e) { return "br"; } }
  function applyMarket(m) {
    $$("[data-br]").forEach(function (el) { el.textContent = el.getAttribute("data-" + m); });
    $$(".mkt button").forEach(function (b) { b.setAttribute("aria-pressed", String(b.getAttribute("data-m") === m)); });
  }
  if ($(".mkt")) {
    applyMarket(market());
    $$(".mkt button").forEach(function (b) {
      b.addEventListener("click", function () {
        var m = b.getAttribute("data-m"); try { localStorage.setItem(KEY, m); } catch (e) {}
        applyMarket(m);
      });
    });
  }

  // ---------------------------------------------------------------- FIG. 01: sequência leve (desligada com "reduzir movimento")
  var fig = $(".fig.anim");
  if (fig && !RM && "IntersectionObserver" in window) {
    var items = $$("li", fig), i = 0, timer = null;
    function tick() { items.forEach(function (li, k) { li.classList.toggle("on", k === i); }); i = (i + 1) % items.length; }
    var io = new IntersectionObserver(function (es) {
      if (es[0].isIntersecting) { if (!timer) { tick(); timer = setInterval(tick, 1800); } }
      else if (timer) { clearInterval(timer); timer = null; }
    }, { threshold: .4 });
    io.observe(fig);
  }

  // ---------------------------------------------------------------- formulário de diagnóstico
  var f = $("#diagForm");
  if (!f) return;
  var lang = (d.documentElement.lang || "pt").slice(0, 2);
  var err = $(".ferr", f), btn = $("button[type=submit]", f), ok = $("#diagOk");
  // pré-preenchimento vindo do Laboratório (apagado assim que usado)
  try {
    var pre = JSON.parse(localStorage.getItem("dason-diag") || "null");
    if (pre) {
      localStorage.removeItem("dason-diag");
      if (pre.msg && !f.message.value) f.message.value = pre.msg;
      if (pre.need) { var r = f.querySelector('input[name=need][value="' + pre.need + '"]'); if (r) r.checked = true; }
    }
  } catch (e) {}
  function val(n) { var el = f.elements[n]; if (!el) return ""; if (el.length && !el.tagName) { for (var k = 0; k < el.length; k++) if (el[k].checked) return el[k].value; return ""; } return (el.value || "").trim(); }
  f.addEventListener("submit", function (e) {
    e.preventDefault();
    var bad = [];
    ["name", "company", "email", "message"].forEach(function (n) { var el = f.elements[n]; var v = val(n); var b = !v || (n === "email" && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)); el.setAttribute("aria-invalid", String(b)); if (b) bad.push(el); });
    ["country", "size", "need"].forEach(function (n) { if (!val(n)) bad.push(f.querySelector("[name=" + n + "]")); });
    if (!f.consent.checked) bad.push(f.consent);
    if (bad.length) { err.textContent = err.getAttribute("data-err"); err.hidden = false; bad[0].focus(); return; }
    err.hidden = true;
    var data = {
      name: val("name"), company: val("company"), email: val("email"), country: val("country"), size: val("size"), need: val("need"),
      message: val("message"), lang: lang, reply_language: lang, source: "diagnostic", page: location.pathname,
      consent: "Política de Privacidade aceita em " + new Date().toISOString(), website: val("website")
    };
    var label = btn.textContent; btn.disabled = true; btn.textContent = btn.getAttribute("data-sending");
    var D = window.DASON;
    var p = D && D.submitLead ? D.submitLead(data, $(".fts", f)) : fsPost(data);
    p.then(function (res) {
      if (res === false || (res && res.ok === false)) throw new Error("x");
      f.hidden = true; ok.hidden = false; ok.setAttribute("tabindex", "-1"); ok.focus();
    }).catch(function () {
      err.textContent = err.getAttribute("data-fail"); err.hidden = false;
    }).then(function () { btn.disabled = false; btn.textContent = label; });
  });
  function fsPost(data) {
    return fetch("https://formspree.io/f/xeagleya", { method: "POST", headers: { "Content-Type": "application/json", "Accept": "application/json" }, body: JSON.stringify(data) })
      .then(function (r) { if (!r.ok) throw new Error("fs"); return { ok: true }; });
  }
})();
