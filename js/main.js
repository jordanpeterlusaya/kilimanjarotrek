(function () {
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var nav = document.getElementById("site-nav");

  function setStuck() {
    if (!header) return;
    if (document.body.classList.contains("home")) {
      /* Keep hero as the sole round logo until the brand scrolls away */
      var threshold = Math.min(Math.round(window.innerHeight * 0.42), 360);
      header.classList.toggle("is-stuck", window.scrollY > threshold);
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

  function closeDrawer() {
    document.body.classList.remove("nav-open");
    if (toggle) {
      toggle.setAttribute("aria-expanded", "false");
      toggle.setAttribute("aria-label", "Open menu");
    }
  }

  function openDrawer() {
    document.body.classList.add("nav-open");
    if (toggle) {
      toggle.setAttribute("aria-expanded", "true");
      toggle.setAttribute("aria-label", "Close menu");
    }
  }

  if (toggle) {
    toggle.addEventListener("click", function () {
      if (document.body.classList.contains("nav-open")) closeDrawer();
      else openDrawer();
    });
  }

  document.querySelectorAll(".site-nav a").forEach(function (link) {
    link.addEventListener("click", closeDrawer);
  });

  document.addEventListener("keydown", function (event) {
    if (event.key === "Escape") closeDrawer();
  });

  if ("IntersectionObserver" in window) {
    var revealNodes = document.querySelectorAll(".reveal");
    if (revealNodes.length) {
      var revealIo = new IntersectionObserver(
        function (entries) {
          entries.forEach(function (entry) {
            if (!entry.isIntersecting) return;
            entry.target.classList.add("is-in");
            revealIo.unobserve(entry.target);
          });
        },
        { threshold: 0.12, rootMargin: "0px 0px -6% 0px" }
      );
      revealNodes.forEach(function (node) {
        revealIo.observe(node);
      });
    }
  } else {
    document.querySelectorAll(".reveal").forEach(function (node) {
      node.classList.add("is-in");
    });
  }
})();
