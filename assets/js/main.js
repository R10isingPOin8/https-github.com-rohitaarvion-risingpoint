(function () {
  "use strict";

  var nav = document.getElementById("site-nav");
  var onScroll = function () {
    if (window.scrollY > 12) nav.classList.add("scrolled");
    else nav.classList.remove("scrolled");
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var burger = document.querySelector(".burger");
  if (burger) {
    burger.setAttribute("aria-label", "Toggle navigation");
    burger.addEventListener("click", function () {
      document.body.classList.toggle("menu-open");
      burger.setAttribute("aria-expanded", document.body.classList.contains("menu-open"));
    });
    document.querySelectorAll(".mobile-panel a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("menu-open");
        burger.setAttribute("aria-expanded", "false");
      });
    });
  }

  document.querySelectorAll(".has-dropdown > .nav-item").forEach(function (item) {
    item.addEventListener("click", function (e) {
      if (window.matchMedia("(hover: none)").matches || window.innerWidth <= 1024) {
        e.preventDefault();
        var li = item.parentElement;
        var wasOpen = li.classList.contains("open");
        document.querySelectorAll(".has-dropdown.open").forEach(function (o) { o.classList.remove("open"); });
        if (!wasOpen) li.classList.add("open");
      }
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".has-dropdown")) {
      document.querySelectorAll(".has-dropdown.open").forEach(function (o) { o.classList.remove("open"); });
    }
  });

  var reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  var revealEls = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    revealEls.forEach(function (el, i) {
      if (!el.style.getPropertyValue("--d")) el.style.setProperty("--d", (i % 4) * 90 + "ms");
    });
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) {
          en.target.classList.add("in-view");
          io.unobserve(en.target);
        }
      });
    }, { threshold: 0.14, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add("in-view"); });
  }

  function animateCount(el) {
    var target = parseFloat(el.getAttribute("data-count"));
    var decimals = (el.getAttribute("data-count").split(".")[1] || "").length;
    var prefix = el.getAttribute("data-prefix") || "";
    var suffix = el.getAttribute("data-suffix") || "";
    var dur = 1600;
    var start = null;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min((ts - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 3);
      var val = (target * eased).toFixed(decimals);
      el.textContent = prefix + val + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }

  var counters = document.querySelectorAll("[data-count]");
  if (counters.length) {
    if ("IntersectionObserver" in window && !reduceMotion) {
      var cio = new IntersectionObserver(function (entries) {
        entries.forEach(function (en) {
          if (en.isIntersecting) {
            animateCount(en.target);
            cio.unobserve(en.target);
          }
        });
      }, { threshold: 0.5 });
      counters.forEach(function (c) { cio.observe(c); });
    } else {
      counters.forEach(function (c) {
        c.textContent = (c.getAttribute("data-prefix") || "") + c.getAttribute("data-count") + (c.getAttribute("data-suffix") || "");
      });
    }
  }

  document.querySelectorAll(".filter-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      document.querySelectorAll(".filter-btn").forEach(function (b) { b.classList.remove("active"); });
      btn.classList.add("active");
      var cat = btn.getAttribute("data-filter");
      document.querySelectorAll(".faq-item").forEach(function (item) {
        var show = cat === "all" || item.getAttribute("data-cat") === cat;
        item.classList.toggle("hidden", !show);
      });
    });
  });

  var drawer = document.getElementById("drawer");
  var overlay = document.getElementById("overlay");
  if (drawer && overlay) {
    var closeDrawer = function () {
      drawer.classList.remove("open");
      overlay.classList.remove("show");
      document.body.style.overflow = "";
    };
    document.querySelectorAll(".inspect-row").forEach(function (row) {
      row.addEventListener("click", function () {
        drawer.querySelector("#d-title").textContent = row.getAttribute("data-title");
        drawer.querySelector("#d-input").textContent = row.getAttribute("data-input");
        drawer.querySelector("#d-model").textContent = row.getAttribute("data-model");
        drawer.querySelector("#d-logic").textContent = row.getAttribute("data-logic");
        drawer.querySelector("#d-hash").textContent = row.getAttribute("data-hash");
        drawer.querySelector("#d-metric").textContent = row.getAttribute("data-metric");
        drawer.classList.add("open");
        overlay.classList.add("show");
        document.body.style.overflow = "hidden";
      });
    });
    overlay.addEventListener("click", closeDrawer);
    drawer.querySelector(".drawer-close").addEventListener("click", closeDrawer);
    document.addEventListener("keydown", function (e) { if (e.key === "Escape") closeDrawer(); });
  }

  var prices = document.querySelectorAll("[data-price]");
  if (prices.length && !reduceMotion) {
    setInterval(function () {
      prices.forEach(function (p) {
        var base = parseFloat(p.getAttribute("data-price"));
        var drift = (Math.random() - 0.48) * base * 0.02;
        var next = Math.max(base * 0.9, Math.min(base * 1.1, parseFloat(p.textContent.replace(/[^0-9.]/g, "")) + drift));
        var up = next >= parseFloat(p.textContent.replace(/[^0-9.]/g, ""));
        p.textContent = "$" + next.toFixed(2);
        var d = p.parentElement.querySelector(".delta");
        d.textContent = (up ? "▲ " : "▼ ") + Math.abs(drift / base * 100).toFixed(2) + "%";
        d.classList.toggle("up", up);
        d.classList.toggle("down", !up);
      });
    }, 2600);
  }

  var ideTerm = document.getElementById("ide-term-line");
  if (ideTerm && !reduceMotion) {
    var lines = [
      "> npm run build",
      "vite v6.3.1 building for production...",
      "✓ 128 modules transformed.",
      "BUILD: SUCCESSFUL (100% TESTS PASSED — 99.9% SLA VERIFIED)",
      "> deploying to client-vpc [sovereign] ...",
      "✓ live · monitoring active · drift=none"
    ];
    var idx = 0;
    var typeLine = function (line) {
      var i = 0;
      var t = setInterval(function () {
        ideTerm.innerHTML = '<span class="ok">➜</span> ' + line.slice(0, ++i).replace(/</g, "&lt;");
        if (i >= line.length) clearInterval(t);
      }, 28);
    };
    typeLine(lines[0]);
    setInterval(function () {
      idx++;
      typeLine(lines[idx % lines.length]);
    }, 3400);
  } else if (ideTerm) {
    ideTerm.innerHTML = '<span class="ok">➜</span> BUILD: SUCCESSFUL (100% TESTS PASSED — 99.9% SLA VERIFIED)';
  }

  document.querySelectorAll(".marquee-track").forEach(function (track) {
    track.innerHTML += track.innerHTML;
  });
})();
