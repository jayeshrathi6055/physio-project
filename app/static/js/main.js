// Site-wide behaviour shared by every page (loaded from base.html).

(function () {
    "use strict";

    // Mobile navigation toggle
    var btn = document.getElementById("mobile-nav-toggle");
    var menu = document.getElementById("mobile-nav");
    if (!btn || !menu) return;

    btn.addEventListener("click", function () {
        var open = menu.classList.toggle("hidden") === false;
        btn.setAttribute("aria-expanded", String(open));
        btn.setAttribute("aria-label", open ? "Close menu" : "Open menu");
    });
})();
