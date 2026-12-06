(function () {
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");
  var closeBtn = document.querySelector(".nav-close");
  var backdrop = document.querySelector("[data-nav-close]");
  var lastFocus = null;

  function setStuck() {
    if (!header) return;
    if (document.body.classList.contains("home")) {
      header.classList.toggle("is-stuck", window.scrollY > 24);
      return;
    }
    var overlay = header.getAttribute("data-overlay") === "true";
    if (!overlay) {
      header.classList.add("is-solid");
      return;
    }
    header.classList.toggle("is-stuck", window.scrollY > 24);
  }

  if (header) {
    setStuck();
    window.addEventListener("scroll", setStuck, { passive: true });
  }

  function getFocusable() {
    if (!nav) return [];
    return Array.prototype.slice.call(
      nav.querySelectorAll('a[href], button:not([disabled]), [tabindex]:not([tabindex="-1"])')
    ).filter(function (el) {
      return !el.hasAttribute("disabled") && el.offsetParent !== null;
    });
  }

  function closeDrawer() {
    if (!document.body.classList.contains("nav-open")) return;
    document.body.classList.remove("nav-open");
    document.body.style.overflow = "";
    if (nav) nav.setAttribute("aria-hidden", "true");
    if (toggle) {
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Open menu");
    }
    if (lastFocus && typeof lastFocus.focus === "function") {
      lastFocus.focus();
    }
  }

  function openDrawer() {
    lastFocus = document.activeElement;
    document.body.classList.add("nav-open");
    document.body.style.overflow = "hidden";
    if (nav) nav.setAttribute("aria-hidden", "false");
    if (toggle) {
      toggle.setAttribute("aria-expanded", "true");
      /* Drawer owns the visible close control; hamburger stays an open control */
      toggle.setAttribute("aria-label", "Open menu");
    }
    var focusables = getFocusable();
    var target = closeBtn || focusables[0];
    if (target) {
      window.setTimeout(function () {
        target.focus();
      }, 40);
    }
  }

  if (toggle) {
    toggle.addEventListener("click", function () {
      if (document.body.classList.contains("nav-open")) closeDrawer();
      else openDrawer();
    });
  }

  if (closeBtn) closeBtn.addEventListener("click", closeDrawer);
  if (backdrop) backdrop.addEventListener("click", closeDrawer);

  document.querySelectorAll(".site-nav a").forEach(function (link) {
    link.addEventListener("click", closeDrawer);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") {
      closeDrawer();
      return;
    }
    if (event.key !== "Tab" || !document.body.classList.contains("nav-open")) return;
    var focusables = getFocusable();
    if (!focusables.length) return;
    var first = focusables[0];
    var last = focusables[focusables.length - 1];
    if (event.shiftKey && document.activeElement === first) {
      event.preventDefault();
      last.focus();
    } else if (!event.shiftKey && document.activeElement === last) {
      event.preventDefault();
      first.focus();
    }
  });

  if (nav) nav.setAttribute("aria-hidden", "true");

  var waDock = document.getElementById("wa-dock");
  function setWaLabel() {
    if (!waDock) return;
    waDock.classList.toggle("is-labeled", window.scrollY > 120);
  }
  if (waDock) {
    setWaLabel();
    window.addEventListener("scroll", setWaLabel, { passive: true });
  }

  var heroVideo = document.querySelector(".hero__video");
  if (heroVideo) {
    var playPromise = heroVideo.play();
    if (playPromise && typeof playPromise.catch === "function") {
      playPromise.catch(function () {
        /* Autoplay blocked — poster remains visible */
      });
    }
  }

  function splitWords(el) {
    if (!el || el.dataset.split === "true") return;
    var text = el.textContent.trim();
    if (!text) return;
    var words = text.split(/(\s+)/);
    el.textContent = "";
    var index = 0;
    words.forEach(function (part) {
      if (/^\s+$/.test(part)) {
        el.appendChild(document.createTextNode(part));
        return;
      }
      var span = document.createElement("span");
      span.className = "word";
      span.textContent = part;
      span.style.animationDelay = 80 + index * 55 + "ms";
      el.appendChild(span);
      index += 1;
    });
    el.dataset.split = "true";
    el.classList.add("is-ready");
  }

  /* Hero / above-fold headlines animate immediately */
  document.querySelectorAll('.hero [data-anim="words"], .invite [data-anim="words"]').forEach(function (el) {
    var delay = parseInt(el.getAttribute("data-anim-delay") || "0", 10);
    window.setTimeout(function () {
      splitWords(el);
    }, delay);
  });

  if ("IntersectionObserver" in window) {
    var revealNodes = document.querySelectorAll(".reveal");
    if (revealNodes.length) {
      /* threshold must stay at 0: tall blocks (e.g. full package pages) can never
         meet a fractional threshold when height * threshold > viewport height,
         which left content stuck at opacity:0 / blank under the hero. */
      var revealIo = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (!entry.isIntersecting) return;
            entry.target.classList.add("is-in");
            entry.target.querySelectorAll('[data-anim="words"]').forEach(splitWords);
            revealIo.unobserve(entry.target);
          });
        },
        { threshold: 0, rootMargin: "0px 0px -6% 0px" }
      );
      revealNodes.forEach(function (node) {
        revealIo.observe(node);
      });
    }
  } else {
    document.querySelectorAll(".reveal").forEach(function (node) {
      node.classList.add("is-in");
      node.querySelectorAll('[data-anim="words"]').forEach(splitWords);
    });
  }

  /* Swipe galleries: arrow keys nudge the snap strip when focused */
  document.querySelectorAll(".photo-gallery--swipe").forEach(function (gallery) {
    gallery.addEventListener("keydown", function (event) {
      if (event.key !== "ArrowRight" && event.key !== "ArrowLeft") return;
      event.preventDefault();
      var delta = event.key === "ArrowRight" ? Math.round(gallery.clientWidth * 0.78) : -Math.round(gallery.clientWidth * 0.78);
      gallery.scrollBy({ left: delta, behavior: "smooth" });
    });
  });
})();
