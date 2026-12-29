/* سلوك المكتبة. بلا مكتبة، وبلا بناء: كل ما هنا يعمل من ملف مفتوح في المتصفح.
   كل قطعة تعمل على ما تجده في الصفحة، فالمعرض وصفحة المكوّن يشتركان في الملف نفسه. */

(function () {
  "use strict";

  /* التبويبات: الأسهم تتبع اتجاه القراءة، فاليمين يرجع واليسار يتقدم هنا. */
  document.querySelectorAll('[role="tablist"]').forEach(function (list) {
    var tabs = Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));
    function select(tab) {
      tabs.forEach(function (item) {
        var on = item === tab;
        item.setAttribute("aria-selected", String(on));
        item.tabIndex = on ? 0 : -1;
        var panel = document.getElementById(item.getAttribute("aria-controls"));
        if (panel) panel.hidden = !on;
      });
      tab.focus();
    }
    list.addEventListener("click", function (event) {
      var tab = event.target.closest('[role="tab"]');
      if (tab) select(tab);
    });
    list.addEventListener("keydown", function (event) {
      var index = tabs.indexOf(document.activeElement);
      if (index < 0) return;
      var rtl = getComputedStyle(list).direction === "rtl";
      var next = null;
      if (event.key === "ArrowRight") next = rtl ? index - 1 : index + 1;
      if (event.key === "ArrowLeft") next = rtl ? index + 1 : index - 1;
      if (event.key === "Home") next = 0;
      if (event.key === "End") next = tabs.length - 1;
      if (next === null) return;
      event.preventDefault();
      select(tabs[(next + tabs.length) % tabs.length]);
    });
  });

  /* الأكورديون: الحالة في aria-expanded وفي data-open، والاثنان يتغيران معا. */
  document.querySelectorAll(".k-acc__button").forEach(function (button) {
    button.addEventListener("click", function () {
      var open = button.getAttribute("aria-expanded") === "true";
      button.setAttribute("aria-expanded", String(!open));
      var item = button.closest(".k-acc__item");
      if (item) item.dataset.open = String(!open);
    });
  });

  /* النافذة: showModal يجلب الحصر والهروب والخلفية، والباقي إغلاق. */
  document.querySelectorAll("[data-dialog-open]").forEach(function (button) {
    button.addEventListener("click", function () {
      var dialog = document.getElementById(button.dataset.dialogOpen);
      if (dialog && dialog.showModal) dialog.showModal();
    });
  });
  document.querySelectorAll("dialog.k-dialog").forEach(function (dialog) {
    dialog.querySelectorAll("[data-dialog-close]").forEach(function (button) {
      button.addEventListener("click", function () { dialog.close(); });
    });
    dialog.addEventListener("click", function (event) {
      if (event.target === dialog) dialog.close();
    });
  });

  /* الإشعار: ثماني ثوان، وثلاثة في الشاشة، والمرور والتركيز يوقفان العد. */
  function toastArea() {
    var area = document.getElementById("toast-area");
    if (area) return area;
    area = document.createElement("div");
    area.className = "k-toast-area";
    area.id = "toast-area";
    area.setAttribute("aria-live", "polite");
    document.body.appendChild(area);
    return area;
  }

  document.querySelectorAll("[data-toast]").forEach(function (button) {
    button.addEventListener("click", function () {
      var area = toastArea();
      while (area.children.length >= 3) area.firstElementChild.remove();

      var toast = document.createElement("div");
      toast.className = "k-toast";
      toast.setAttribute("role", "status");

      var text = document.createElement("span");
      text.className = "k-toast__text";
      text.textContent = button.dataset.toast;
      toast.appendChild(text);

      var timer = null;
      function dismiss() {
        toast.dataset.shown = "false";
        window.setTimeout(function () { toast.remove(); }, 240);
      }
      function start() {
        window.clearTimeout(timer);
        timer = window.setTimeout(dismiss, 8000);
      }
      function stop() { window.clearTimeout(timer); }

      if (button.dataset.undo) {
        var undo = document.createElement("button");
        undo.type = "button";
        undo.className = "k-toast__action";
        undo.textContent = button.dataset.undo;
        undo.addEventListener("click", dismiss);
        toast.appendChild(undo);
      }

      toast.addEventListener("pointerenter", stop);
      toast.addEventListener("pointerleave", start);
      toast.addEventListener("focusin", stop);
      toast.addEventListener("focusout", start);

      area.appendChild(toast);
      window.requestAnimationFrame(function () { toast.dataset.shown = "true"; });
      start();
    });
  });

  /* التنبيه: الإغلاق يزيل التنبيه من الصفحة، ولا يخفيه ويتركه في التبويب. */
  document.querySelectorAll("[data-banner-close]").forEach(function (button) {
    button.addEventListener("click", function () {
      var banner = button.closest("[data-banner]");
      if (banner) banner.remove();
    });
  });

  /* البحث: حرفان، وأسهم، وهروب يمسح، وحالة لا نتيجة تقول ما تفعله. */
  document.querySelectorAll(".k-search").forEach(function (root) {
    var input = root.querySelector(".k-search__input");
    var list = root.querySelector(".k-search__list");
    var options = Array.prototype.slice.call(list.querySelectorAll('[role="option"]'));
    var active = -1;

    function close() {
      list.hidden = true;
      input.setAttribute("aria-expanded", "false");
      input.removeAttribute("aria-activedescendant");
      options.forEach(function (option) { option.setAttribute("aria-selected", "false"); });
      active = -1;
    }

    function emptyLine(show) {
      var line = list.querySelector(".k-search__empty");
      if (show && !line) {
        line = document.createElement("li");
        line.className = "k-search__empty";
        line.textContent = "لا مدينة بهذا الاسم. جرّب حرفين من أولها.";
        list.appendChild(line);
      }
      if (line) line.hidden = !show;
    }

    function filter() {
      var query = input.value.trim();
      if (!query) { close(); return; }
      var shown = 0;
      options.forEach(function (option) {
        var hit = option.textContent.indexOf(query) !== -1;
        option.hidden = !hit;
        option.setAttribute("aria-selected", "false");
        if (hit) shown += 1;
      });
      active = -1;
      list.hidden = false;
      input.setAttribute("aria-expanded", "true");
      emptyLine(shown === 0);
    }

    function move(step) {
      var visible = options.filter(function (option) { return !option.hidden; });
      if (!visible.length) return;
      active = (active + step + visible.length) % visible.length;
      options.forEach(function (option) { option.setAttribute("aria-selected", "false"); });
      visible[active].setAttribute("aria-selected", "true");
      input.setAttribute("aria-activedescendant", visible[active].id);
    }

    input.addEventListener("input", filter);
    input.addEventListener("keydown", function (event) {
      if (event.key === "ArrowDown") { event.preventDefault(); move(1); }
      if (event.key === "ArrowUp") { event.preventDefault(); move(-1); }
      if (event.key === "Enter" && active >= 0) {
        var visible = options.filter(function (option) { return !option.hidden; });
        if (visible[active]) { input.value = visible[active].textContent; close(); }
      }
      if (event.key === "Escape") { input.value = ""; close(); }
    });
    input.addEventListener("blur", function () { window.setTimeout(close, 120); });
    options.forEach(function (option) {
      option.addEventListener("click", function () {
        input.value = option.textContent;
        close();
        input.focus();
      });
    });
  });

  /* التقويم: أسبوع يبدأ بالسبت، وأشهر بالعربية، وأرقام لاتينية. */
  /* الأرقام المعروضة هندية، والحساب لاتيني: تحويل في الطرفين. */
  var ARABIC_DIGITS = "٠١٢٣٤٥٦٧٨٩";

  function toArabicDigits(value) {
    return String(value).replace(/[0-9]/g, function (digit) {
      return ARABIC_DIGITS.charAt(Number(digit));
    });
  }

  function fromArabicDigits(text) {
    return Number(
      String(text)
        .replace(/[٠-٩]/g, function (digit) {
          return String(ARABIC_DIGITS.indexOf(digit));
        })
        .replace(/[^0-9-]/g, "")
    );
  }

  document.querySelectorAll("[data-date-picker]").forEach(function (root) {
    var grid = root.querySelector("[data-date-grid]");
    var label = root.querySelector("[data-date-month]");
    var months = ["يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو", "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"];
    var names = ["السبت", "الأحد", "الاثنين", "الثلاثاء", "الأربعاء", "الخميس", "الجمعة"];
    var today = new Date(2026, 11, 29);
    var view = new Date(2026, 11, 1);
    var picked = new Date(2026, 11, 24);

    function render() {
      grid.textContent = "";
      label.textContent = months[view.getMonth()] + " " + toArabicDigits(view.getFullYear());
      names.forEach(function (name) {
        var cell = document.createElement("span");
        cell.className = "k-date__dayname";
        cell.textContent = name;
        grid.appendChild(cell);
      });
      var first = new Date(view.getFullYear(), view.getMonth(), 1);
      var lead = (first.getDay() + 1) % 7;
      for (var blank = 0; blank < lead; blank += 1) {
        var gap = document.createElement("span");
        gap.className = "k-date__day k-date__day--blank";
        grid.appendChild(gap);
      }
      var total = new Date(view.getFullYear(), view.getMonth() + 1, 0).getDate();
      for (var day = 1; day <= total; day += 1) {
        var cell = document.createElement("button");
        cell.type = "button";
        cell.className = "k-date__day";
        cell.setAttribute("role", "gridcell");
        cell.textContent = toArabicDigits(day);
        var sameMonth = view.getMonth() === picked.getMonth() && view.getFullYear() === picked.getFullYear();
        if (sameMonth && day === picked.getDate()) cell.setAttribute("aria-selected", "true");
        if (day === today.getDate() && view.getMonth() === today.getMonth() && view.getFullYear() === today.getFullYear()) {
          cell.setAttribute("aria-current", "date");
        }
        cell.addEventListener("click", function (event) {
          picked = new Date(view.getFullYear(), view.getMonth(), fromArabicDigits(event.currentTarget.textContent));
          render();
        });
        grid.appendChild(cell);
      }
    }

    root.querySelector("[data-date-prev]").addEventListener("click", function () {
      view = new Date(view.getFullYear(), view.getMonth() - 1, 1);
      render();
    });
    root.querySelector("[data-date-next]").addEventListener("click", function () {
      view = new Date(view.getFullYear(), view.getMonth() + 1, 1);
      render();
    });
    render();
  });

  /* الخطوات: الحالة على العناصر الثلاثة، والعد مكتوب لا مرئي فقط. */
  document.querySelectorAll("[data-steps]").forEach(function (root) {
    var items = Array.prototype.slice.call(root.querySelectorAll(".k-steps__item"));
    var panels = Array.prototype.slice.call(root.querySelectorAll("[data-step-panel]"));
    var next = root.querySelector("[data-step-next]");
    var prev = root.querySelector("[data-step-prev]");
    var count = root.querySelector("[data-step-count]");
    var index = 0;

    function render() {
      panels.forEach(function (panel, at) { panel.hidden = at !== index; });
      items.forEach(function (item, at) {
        item.dataset.state = at < index ? "done" : at === index ? "current" : "";
      });
      prev.disabled = index === 0;
      next.disabled = index === panels.length - 1;
      count.textContent = "الخطوة " + toArabicDigits(index + 1) + " من " + toArabicDigits(panels.length);
    }

    next.addEventListener("click", function () { if (index < panels.length - 1) { index += 1; render(); } });
    prev.addEventListener("click", function () { if (index > 0) { index -= 1; render(); } });
    render();
  });

  /* رمز التحقق: خانة تتقدم، وحذف يرجع، ولصق يوزع الست. */
  document.querySelectorAll("[data-otp]").forEach(function (root) {
    var cells = Array.prototype.slice.call(root.querySelectorAll(".k-otp__cell"));
    cells.forEach(function (cell, index) {
      cell.addEventListener("focus", function () { cell.select(); });
      cell.addEventListener("input", function () {
        cell.value = cell.value.replace(/\D/g, "").slice(-1);
        if (cell.value && index < cells.length - 1) cells[index + 1].focus();
        root.dataset.state = "";
      });
      cell.addEventListener("keydown", function (event) {
        if (event.key === "Backspace" && !cell.value && index > 0) {
          event.preventDefault();
          cells[index - 1].value = "";
          cells[index - 1].focus();
        }
        if (event.key === "ArrowLeft" && index > 0) { event.preventDefault(); cells[index - 1].focus(); }
        if (event.key === "ArrowRight" && index < cells.length - 1) { event.preventDefault(); cells[index + 1].focus(); }
      });
      cell.addEventListener("paste", function (event) {
        event.preventDefault();
        var pasted = (event.clipboardData || window.clipboardData).getData("text").replace(/\D/g, "");
        var digits = pasted.slice(0, cells.length - index).split("");
        digits.forEach(function (digit, at) { if (cells[index + at]) cells[index + at].value = digit; });
        var last = Math.min(index + digits.length, cells.length - 1);
        cells[last].focus();
      });
    });
  });
})();
