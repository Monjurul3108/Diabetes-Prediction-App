/**
 * DiabetesCare AI - Main Application Controller
 * Handles Theme Toggling (Dark/Light), Mobile Navigation, and Global UI
 */

document.addEventListener("DOMContentLoaded", () => {
  // 1. Dark Mode Management
  const themeToggleBtn = document.getElementById("themeToggleBtn");
  const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
  const savedTheme = localStorage.getItem("app_theme");

  if (savedTheme === "dark" || (!savedTheme && prefersDark)) {
    document.body.classList.add("dark-mode");
    updateThemeIcon(true);
  } else {
    document.body.classList.remove("dark-mode");
    updateThemeIcon(false);
  }

  if (themeToggleBtn) {
    themeToggleBtn.addEventListener("click", () => {
      const isDark = document.body.classList.toggle("dark-mode");
      localStorage.setItem("app_theme", isDark ? "dark" : "light");
      updateThemeIcon(isDark);
      
      // Notify chart controllers to refresh palette colors
      window.dispatchEvent(new CustomEvent("themeChanged", { detail: { isDark } }));
    });
  }

  function updateThemeIcon(isDark) {
    if (!themeToggleBtn) return;
    themeToggleBtn.innerHTML = isDark ? "☀️" : "🌙";
    themeToggleBtn.setAttribute("title", isDark ? "Switch to Light Mode" : "Switch to Dark Mode");
  }

  // 2. Mobile Navigation Toggle
  const mobileToggleBtn = document.getElementById("mobileNavToggle");
  const navLinksContainer = document.querySelector(".nav-links");

  if (mobileToggleBtn && navLinksContainer) {
    mobileToggleBtn.addEventListener("click", () => {
      const isVisible = navLinksContainer.style.display === "flex";
      navLinksContainer.style.display = isVisible ? "none" : "flex";
      navLinksContainer.style.flexDirection = "column";
      navLinksContainer.style.position = "absolute";
      navLinksContainer.style.top = "4.5rem";
      navLinksContainer.style.left = "0";
      navLinksContainer.style.width = "100%";
      navLinksContainer.style.background = "var(--bg-surface)";
      navLinksContainer.style.padding = "1.5rem";
      navLinksContainer.style.boxShadow = "var(--shadow-lg)";
      navLinksContainer.style.borderBottom = "1px solid var(--border-light)";
    });
  }

  // 3. Highlight current route in navigation
  const currentPath = window.location.pathname;
  document.querySelectorAll(".nav-link").forEach(link => {
    const href = link.getAttribute("href");
    if (href === currentPath || (href !== "/" && currentPath.startsWith(href))) {
      link.classList.add("active");
    } else {
      link.classList.remove("active");
    }
  });
});
