/* ============================================
   Red Hair Pirates Bot — Landing Page Script
   ============================================ */

(function () {
  'use strict';

  /* ----- Navbar scroll effect ----- */
  const navbar = document.getElementById('navbar');
  window.addEventListener('scroll', () => {
    navbar.classList.toggle('scrolled', window.scrollY > 40);
  }, { passive: true });

  /* ----- Mobile burger menu ----- */
  const burger     = document.getElementById('burger');
  const mobileMenu = document.getElementById('mobileMenu');

  burger.addEventListener('click', () => {
    const isOpen = mobileMenu.classList.toggle('open');
    burger.setAttribute('aria-expanded', String(isOpen));
  });

  // Close on link click
  mobileMenu.querySelectorAll('a').forEach(link => {
    link.addEventListener('click', () => {
      mobileMenu.classList.remove('open');
      burger.setAttribute('aria-expanded', 'false');
    });
  });

  /* ----- Intersection Observer: fade-in on scroll ----- */
  const fadeTargets = document.querySelectorAll(
    '.feature-card, .command-card, .step, .section-header'
  );

  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          entry.target.classList.add('visible');
          observer.unobserve(entry.target);
        }
      });
    },
    { threshold: 0.12, rootMargin: '0px 0px -40px 0px' }
  );

  // Add base style then observe
  fadeTargets.forEach((el, i) => {
    el.style.opacity = '0';
    el.style.transform = 'translateY(20px)';
    el.style.transition = `opacity 0.5s ease ${i * 0.04}s, transform 0.5s ease ${i * 0.04}s`;
    observer.observe(el);
  });

  // Inject the 'visible' state via JS (avoids a separate CSS rule)
  document.head.insertAdjacentHTML('beforeend', `
    <style>
      .visible { opacity: 1 !important; transform: translateY(0) !important; }
    </style>
  `);

  /* ----- Command card: copy command on click ----- */
  document.querySelectorAll('.command-card[data-cmd]').forEach(card => {
    card.style.cursor = 'pointer';
    card.title = 'Click to copy command';

    card.addEventListener('click', () => {
      const cmd = card.dataset.cmd;
      if (!navigator.clipboard) return;

      navigator.clipboard.writeText(cmd).then(() => {
        const name = card.querySelector('.command-name');
        const original = name.textContent;
        name.textContent = 'Copied!';
        name.style.color = '#4ade80';
        setTimeout(() => {
          name.textContent = original;
          name.style.color = '';
        }, 1400);
      });
    });
  });

  /* ----- Active nav link on scroll ----- */
  const sections   = document.querySelectorAll('section[id]');
  const navAnchors = document.querySelectorAll('.nav-links a[href^="#"]');

  const sectionObserver = new IntersectionObserver(
    (entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          const id = entry.target.id;
          navAnchors.forEach(a => {
            a.style.color = a.getAttribute('href') === `#${id}`
              ? 'var(--gold)'
              : '';
          });
        }
      });
    },
    { threshold: 0.4 }
  );

  sections.forEach(s => sectionObserver.observe(s));

})();
