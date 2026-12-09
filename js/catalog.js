/* catalog.js — только для каталога: зеркало «телефон», переключатели фона/отступов.
   К самим блокам отношения не имеет: блок = разметка + blocks.css. */
(function () {
  var BG = [["default", "Как в примере"], ["color", "Цвет"], ["photo", "Фото"], ["photo-dark", "Фото с затемнением"], ["gradient", "Градиент"], ["transparent", "Прозрачный"]];
  var root = document.documentElement;

  // 1. Телефон = копия разметки компьютера (контент в HTML пишется один раз)
  document.querySelectorAll(".variant").forEach(function (v) {
    var d = v.querySelector(".desktop .frame"), p = v.querySelector(".phone .frame");
    if (d && p) p.innerHTML = d.innerHTML;
    v.querySelectorAll(".blk").forEach(function (b) { b.dataset.bgDefault = b.dataset.bg; });
    // 2. Переключатель фона у каждого вида
    var bar = document.createElement("div"); bar.className = "vbg";
    bar.innerHTML = "<span>Фон:</span>";
    BG.forEach(function (o) {
      var b = document.createElement("button"); b.type = "button"; b.className = "seg"; b.textContent = o[1]; b.dataset.v = o[0];
      b.setAttribute("aria-pressed", o[0] === "default" ? "true" : "false");
      b.onclick = function () { setBg(v, o[0]); };
      bar.appendChild(b);
    });
    if (!v.classList.contains("entity") && !v.classList.contains("tpl")) v.querySelector("header").appendChild(bar);
  });

  function setBg(v, val) {
    v.querySelectorAll(".blk").forEach(function (b) { b.dataset.bg = val === "default" ? b.dataset.bgDefault : val; });
    v.querySelectorAll(".vbg .seg").forEach(function (s) { s.setAttribute("aria-pressed", String(s.dataset.v === val)); });
  }

  // 3. Глобальная панель
  var tb = document.querySelector("#bgGlobal");
  if (!tb) { document.addEventListener("submit", function (e) { e.preventDefault(); }); return; }
  BG.forEach(function (o) {
    var b = document.createElement("button"); b.type = "button"; b.className = "seg"; b.textContent = o[1]; b.dataset.v = o[0];
    b.setAttribute("aria-pressed", o[0] === "default" ? "true" : "false");
    b.onclick = function () {
      tb.querySelectorAll(".seg").forEach(function (s) { s.setAttribute("aria-pressed", String(s === b)); });
      document.querySelectorAll(".variant").forEach(function (v) { setBg(v, o[0]); });
    };
    tb.appendChild(b);
  });
  var ov = document.querySelector("#ov"), ovv = document.querySelector("#ovv");
  ov.oninput = function () { root.style.setProperty("--ov", ov.value / 100); ovv.textContent = ov.value + "%"; };
  document.querySelectorAll("#padGlobal .seg").forEach(function (b) {
    b.onclick = function () {
      document.querySelectorAll("#padGlobal .seg").forEach(function (s) { s.setAttribute("aria-pressed", String(s === b)); });
      root.style.setProperty("--pad", b.dataset.v + "px");
    };
  });
  // формы в каталоге не отправляются
  document.addEventListener("submit", function (e) { e.preventDefault(); });
})();
