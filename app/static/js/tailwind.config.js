// Tailwind Play CDN configuration. Must be loaded AFTER the CDN script.
// Not needed once Tailwind is compiled into a static stylesheet.
tailwind.config = {
    theme: {
        extend: {
            colors: {
                navy: { 100: "#dbe4f0", 800: "#0f2a4a", 900: "#081628" },
                accent: "#2dd4bf",
            },
            boxShadow: {
                soft: "0 4px 24px -8px rgba(8, 22, 40, 0.12)",
                lift: "0 20px 50px -20px rgba(8, 22, 40, 0.45)",
                glow: "0 8px 30px -8px rgba(45, 212, 191, 0.55)",
            },
        },
    },
};
