/* ============================================================
   main.js — インタラクション・アニメーション
   ============================================================ */

// ---------- ナビゲーション：スクロール時に背景を付ける ----------
const navbar = document.getElementById("navbar");

window.addEventListener("scroll", () => {
  if (window.scrollY > 40) {
    navbar.classList.add("scrolled");
  } else {
    navbar.classList.remove("scrolled");
  }
});

// ---------- モバイルメニュー ----------
const burger     = document.getElementById("burger");
const mobileMenu = document.getElementById("mobile-menu");

burger.addEventListener("click", () => {
  mobileMenu.classList.toggle("open");
});

function closeMenu() {
  mobileMenu.classList.remove("open");
}

// ---------- スキルバー：スクロールで伸びるアニメーション ----------
function animateSkillBars(entries, observer) {
  entries.forEach((entry) => {
    if (!entry.isIntersecting) return;

    // data-width 属性から目標幅を取得して CSS に適用
    entry.target.querySelectorAll(".skill__fill").forEach((bar) => {
      bar.style.width = bar.dataset.width + "%";
    });

    observer.unobserve(entry.target);
  });
}

const skillObserver = new IntersectionObserver(animateSkillBars, {
  threshold: 0.3,
});

const aboutSection = document.getElementById("about");
if (aboutSection) {
  skillObserver.observe(aboutSection);
}

// ---------- タイムライン：スクロールで左からフェードイン ----------
function animateTimeline(entries) {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add("visible");
    }
  });
}

const timelineObserver = new IntersectionObserver(animateTimeline, {
  threshold: 0.2,
});

document.querySelectorAll(".timeline__item").forEach((item, index) => {
  // 少しずつ遅延させてカスケードアニメーション
  item.style.transitionDelay = index * 0.1 + "s";
  timelineObserver.observe(item);
});

// ---------- HEROセクション：文字のフェードイン ----------
const heroContent = document.querySelector(".hero__content");
if (heroContent) {
  heroContent.style.opacity = "0";
  heroContent.style.transform = "translateY(20px)";
  heroContent.style.transition = "opacity 0.8s ease, transform 0.8s ease";

  // ページ読み込み後に少し遅らせて表示
  setTimeout(() => {
    heroContent.style.opacity = "1";
    heroContent.style.transform = "none";
  }, 100);
}
