(function () {
  var ADMIN_ORIGIN =
    window.KT_ADMIN_ORIGIN || "https://kilimanjarotrek-admin.vercel.app";

  function mediaUrl(src) {
    if (!src) return "";
    if (
      src.indexOf("http") === 0 ||
      src.indexOf("data:") === 0 ||
      src.indexOf("//") === 0
    ) {
      return src;
    }
    return ADMIN_ORIGIN.replace(/\/$/, "") + (src.charAt(0) === "/" ? src : "/" + src);
  }

  function text(el, value) {
    if (el && typeof value === "string" && value.length) el.textContent = value;
  }

  function applyHome(content) {
    var heroScript = document.querySelector(".hero__content .script-accent");
    var heroLead = document.querySelector(".hero__content .hero__lead");
    text(heroScript, content["home.hero.script"]);
    // Homepage hero H1 / brand wordmark lives in index.html (Mount Kilimanjaro Treks).
    // Do not apply home.hero.title — CMS still has a climb marketing headline.
    text(heroLead, content["home.hero.lead"]);

    // Karibu after-hero title/body live in index.html (Discover Mount Kilimanjaro).
    // Do not apply home.intro.* — stale CMS still has the old Kibo/Mawenzi headline.
    var howTitle = document.querySelector("#how-heading");
    text(howTitle, content["home.how.title"]);
    var lemoshoTitle = document.querySelector("#lemosho-heading");
    text(lemoshoTitle, content["home.lemosho.title"]);
    var routesTitle = document.querySelector("#routes-preview-heading");
    text(routesTitle, content["home.routes.title"]);
    var geoTitle = document.querySelector("#geo-heading");
    text(geoTitle, content["home.arrival.title"]);
    var galleryTitle = document.querySelector("#gallery-heading");
    text(galleryTitle, content["home.gallery.title"]);
    var blogTitle = document.querySelector("#blog-teaser-heading");
    text(blogTitle, content["home.blog.title"]);
  }

  function applyJourney(content) {
    var map = [
      ["#mountain-heading", "journey.mountain.title"],
      ["#foothills-heading", "journey.foothills.title"],
      ["#forest-heading", "journey.forest.title"],
      ["#heath-heading", "journey.heath.title"],
      ["#alpine-heading", "journey.alpine.title"],
      ["#summit-heading", "journey.summit.title"],
      ["#routes-heading", "journey.routes.title"],
      ["#preparing-heading", "journey.preparing.title"],
      ["#closing-heading", "journey.closing.title"],
    ];
    map.forEach(function (pair) {
      text(document.querySelector(pair[0]), content[pair[1]]);
    });
    var heroH1 = document.querySelector("header.hero h1");
    text(heroH1, content["journey.hero.title"]);
  }

  function renderBlog(posts) {
    var host = document.querySelector("#blog-list");
    if (!host) return;
    var emptyHead = document.querySelector("#blog-empty-heading");
    var emptyLead = document.querySelector("#blog-empty-lead");

    // Always clear first so a deleted/empty API response cannot leave stale cards
    // from a previous bfcache or in-page refresh.
    host.innerHTML = "";

    if (!posts || !posts.length) {
      if (emptyHead) emptyHead.textContent = "No posts yet";
      // Leave the static empty-lead markup from blog/index.html as-is.
      return;
    }

    var wrap = document.createElement("div");
    wrap.className = "blog-list";

    posts.forEach(function (p) {
      var article = document.createElement("article");
      article.className = "blog-card";

      if (p.coverImage) {
        var img = document.createElement("img");
        img.src = mediaUrl(p.coverImage);
        img.alt = p.title || "";
        img.loading = "lazy";
        article.appendChild(img);
      }

      var meta = document.createElement("p");
      meta.className = "blog-card__meta";
      var bits = [];
      if (p.category) bits.push(p.category);
      if (p.publishedAt) {
        bits.push(
          new Date(p.publishedAt).toLocaleDateString("en-GB", {
            timeZone: "Africa/Dar_es_Salaam",
            day: "2-digit",
            month: "short",
            year: "numeric",
          }),
        );
      }
      meta.textContent = bits.join(" · ");
      article.appendChild(meta);

      var h = document.createElement("h2");
      var a = document.createElement("a");
      a.href = "/blog/post?slug=" + encodeURIComponent(p.slug);
      a.textContent = p.title;
      h.appendChild(a);
      article.appendChild(h);

      if (p.excerpt) {
        var excerpt = document.createElement("p");
        excerpt.textContent = p.excerpt;
        article.appendChild(excerpt);
      }

      wrap.appendChild(article);
    });

    host.appendChild(wrap);
    if (emptyHead) emptyHead.textContent = "From the mountain";
    if (emptyLead) {
      emptyLead.textContent =
        "Stories and trek updates from Mount Kilimanjaro Treks.";
    }
  }

  function renderPost(post) {
    var title = document.querySelector("#post-title");
    var body = document.querySelector("#post-body");
    var meta = document.querySelector("#post-meta");
    var cover = document.querySelector("#post-cover");
    if (!post || !title || !body) return;

    document.title = (post.seoTitle || post.title) + " | Mount Kilimanjaro Treks";
    var desc = document.querySelector('meta[name="description"]');
    if (desc && (post.seoDescription || post.excerpt)) {
      desc.setAttribute("content", post.seoDescription || post.excerpt);
    }

    title.textContent = post.title;
    if (meta) {
      var bits = [];
      if (post.category) bits.push(post.category);
      if (post.publishedAt) {
        bits.push(
          new Date(post.publishedAt).toLocaleDateString("en-GB", {
            timeZone: "Africa/Dar_es_Salaam",
            day: "2-digit",
            month: "short",
            year: "numeric",
          }),
        );
      }
      meta.textContent = bits.join(" · ");
    }
    if (cover && post.coverImage) {
      cover.hidden = false;
      cover.src = mediaUrl(post.coverImage);
      cover.alt = post.title || "";
    }
    body.innerHTML = post.body || "";
  }

  function load() {
    var path = location.pathname || "";
    var fetchOpts = { cache: "no-store", credentials: "omit" };
    fetch(ADMIN_ORIGIN + "/api/public/content", fetchOpts)
      .then(function (r) {
        return r.json();
      })
      .then(function (data) {
        var content = (data && data.content) || {};
        if (path.indexOf("kilimanjaro") !== -1) applyJourney(content);
        else applyHome(content);
      })
      .catch(function () {});

    var params = new URLSearchParams(location.search || "");
    var slug = params.get("slug");
    if (path.indexOf("post.html") !== -1 || document.body.classList.contains("blog-post")) {
      if (!slug) return;
      fetch(
        ADMIN_ORIGIN + "/api/public/posts/" + encodeURIComponent(slug),
        fetchOpts,
      )
        .then(function (r) {
          return r.json().then(function (data) {
            return { ok: r.ok, data: data };
          });
        })
        .then(function (result) {
          if (!result.ok || !result.data || !result.data.post) {
            var title = document.querySelector("#post-title");
            var body = document.querySelector("#post-body");
            if (title) title.textContent = "Post not found";
            if (body) {
              body.innerHTML =
                '<p>This story is unavailable. <a href="index.html">Back to the blog</a>.</p>';
            }
            return;
          }
          renderPost(result.data.post);
        })
        .catch(function () {});
      return;
    }

    if (path.indexOf("/blog") !== -1 || document.body.classList.contains("home")) {
      fetch(ADMIN_ORIGIN + "/api/public/posts", fetchOpts)
        .then(function (r) {
          return r.json();
        })
        .then(function (data) {
          var posts = (data && data.posts) || [];
          if (path.indexOf("/blog") !== -1) renderBlog(posts);
          if (document.body.classList.contains("home") && posts.length) {
            renderBlog(posts.slice(0, 3));
          } else if (document.body.classList.contains("home") && !posts.length) {
            var homeHost = document.querySelector("#blog-list");
            if (homeHost) homeHost.innerHTML = "";
          }
        })
        .catch(function () {});
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", load);
  } else {
    load();
  }
})();
