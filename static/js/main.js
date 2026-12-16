// Mobile navbar toggle
const navToggle = document.getElementById("navToggle");
const navLinks = document.getElementById("navLinks");
if (navToggle && navLinks) {
  navToggle.addEventListener("click", () => navLinks.classList.toggle("open"));
}

// Light / dark toggle (remembers the choice)
const themeToggle = document.getElementById("themeToggle");
const root = document.documentElement;

function currentTheme() {
  return root.dataset.theme ||
    (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
}
function paintIcon() {
  if (themeToggle) themeToggle.textContent = currentTheme() === "dark" ? "\u2600" : "\u263E";
}
paintIcon();

if (themeToggle) {
  themeToggle.addEventListener("click", () => {
    const next = currentTheme() === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("unihub-theme", next); } catch (e) {}
    paintIcon();
  });
}
