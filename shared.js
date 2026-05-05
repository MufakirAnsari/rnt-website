// ========== SHARED COMPONENTS LOADER ==========
function getNavbar(activePage) {
  const links = [
    { href: 'index.html', label: 'Home', id: 'home' },
    { href: 'about.html', label: 'About Us', id: 'about' },
    {
      href: 'services.html', label: 'Our Services', id: 'services', dropdown: [
        { href: 'ssd.html', label: 'Structural Steel Detailing' },
        { href: 'msd.html', label: 'Miscellaneous Steel Detailing' },
        { href: 'estimation.html', label: 'Estimation & Material Take-off' },
        { href: 'connection.html', label: 'Connection Design' },
        { href: 'rnd.html', label: 'R & D' },
        { href: 'cnc.html', label: 'CNC & BIM Support' },
      ]
    },
    { href: 'projects.html', label: 'Projects', id: 'projects' },
    { href: 'contact.html', label: 'Contact Us', id: 'contact', cta: true },
  ];

  let navHtml = links.map(l => {
    const isActive = activePage === l.id ? ' active' : '';
    if (l.dropdown) {
      const dd = l.dropdown.map(d => `<li><a href="${d.href}">${d.label}</a></li>`).join('');
      return `<li class="dropdown"><a href="${l.href}" class="${isActive}">${l.label} <i class="fas fa-chevron-down"></i></a><ul class="dropdown-menu">${dd}</ul></li>`;
    }
    if (l.cta) return `<li><a href="${l.href}" class="nav-cta">${l.label}</a></li>`;
    return `<li><a href="${l.href}" class="${isActive}">${l.label}</a></li>`;
  }).join('');

  return `<nav id="navbar"><div class="nav-container">
    <a href="index.html" class="nav-logo"><img src="logo.png" alt="RNT Steel Detail" width="160" height="64"></a>
    <ul class="nav-links" id="navLinks">${navHtml}
      <li class="mobile-theme-toggle" id="mobileThemeToggle"><i class="fas fa-moon"></i> <span>Toggle Theme</span></li>
    </ul>
    <div class="nav-right">
      <a href="tel:+19403382006" class="nav-phone"><i class="fas fa-phone"></i> +1(940)338-2006</a>
      <button class="theme-toggle" id="themeToggle" title="Toggle theme"><i class="fas fa-moon"></i></button>
    </div>
    <button class="hamburger" id="hamburger"><span></span><span></span><span></span></button>
  </div></nav>`;
}

function getFooter() {
  return `<footer id="footer"><div class="container">
    <div class="footer-grid">
      <div class="footer-about">
        <div class="footer-logo"><img src="logo.png" alt="RNT Steel Detail" width="140" height="56"></div>
        <p>Your premier Design & Detailing Solution Company in the global market. Built on honesty, discipline, and hard work since 2012.</p>
        <div class="social-links">
          <a href="https://www.linkedin.com/company/rnt-steel-detailing-inc" target="_blank"><i class="fab fa-linkedin-in"></i></a>
          <a href="https://wa.me/+14092230421" target="_blank"><i class="fab fa-whatsapp"></i></a>
          <a href="#"><i class="fab fa-facebook-f"></i></a>
          <a href="#"><i class="fab fa-twitter"></i></a>
          <a href="#"><i class="fab fa-instagram"></i></a>
        </div>
      </div>
      <div class="footer-links"><h4>Our Services</h4><ul>
        <li><a href="ssd.html">Structural Steel Detailing</a></li>
        <li><a href="msd.html">Miscellaneous Steel Detailing</a></li>
        <li><a href="estimation.html">Estimation & Material Take-off</a></li>
        <li><a href="connection.html">Connection Design</a></li>
        <li><a href="rnd.html">R & D</a></li>
        <li><a href="cnc.html">CNC & BIM Support</a></li>
      </ul></div>
      <div class="footer-links"><h4>Quick Links</h4><ul>
        <li><a href="index.html">Home</a></li>
        <li><a href="about.html">About Us</a></li>
        <li><a href="services.html">Services</a></li>
        <li><a href="projects.html">Projects</a></li>
        <li><a href="contact.html">Contact</a></li>
      </ul></div>
      <div class="footer-contact"><h4>Contact Us</h4>
        <p><i class="fas fa-map-marker-alt"></i> 17350 State Highway 249, Ste 220, Houston, Texas 77064, US</p>
        <p><i class="fas fa-phone"></i> <a href="tel:+19403382006">+1 (940) 338-2006</a></p>
        <p><i class="fas fa-envelope"></i> <a href="mailto:sales@rntsteeldetail.com">sales@rntsteeldetail.com</a></p>
      </div>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2024 RNT Steel Detailing Inc. Built in the USA. All rights reserved.</p>
      <a href="#" class="back-to-top" onclick="window.scrollTo({top:0,behavior:'smooth'});return false;"><i class="fas fa-arrow-up"></i></a>
    </div>
  </div></footer>`;
}

// ========== INIT SHARED ==========
function initShared(activePage) {
  // Insert navbar & footer
  document.getElementById('nav-placeholder').innerHTML = getNavbar(activePage);
  document.getElementById('footer-placeholder').innerHTML = getFooter();

  // Navbar scroll
  const navbar = document.getElementById('navbar');
  window.addEventListener('scroll', () => navbar.classList.toggle('scrolled', window.scrollY > 50));
  if (window.scrollY > 50) navbar.classList.add('scrolled');

  // Hamburger
  const hamburger = document.getElementById('hamburger');
  const navLinks = document.getElementById('navLinks');
  hamburger.addEventListener('click', () => navLinks.classList.toggle('open'));
  document.querySelectorAll('.nav-links a').forEach(a => a.addEventListener('click', () => navLinks.classList.remove('open')));

  // Theme toggle
  const themeToggle = document.getElementById('themeToggle');
  const mobileToggle = document.getElementById('mobileThemeToggle');
  const saved = localStorage.getItem('theme') || 'light';
  document.documentElement.setAttribute('data-theme', saved);
  updateThemeIcon(saved);

  function toggleTheme() {
    const current = document.documentElement.getAttribute('data-theme');
    const next = current === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('theme', next);
    updateThemeIcon(next);
  }
  if (themeToggle) themeToggle.addEventListener('click', toggleTheme);
  if (mobileToggle) mobileToggle.addEventListener('click', toggleTheme);

  // Scroll reveal
  document.querySelectorAll('.card, .value-card, .service-card, .project-card, .process-step, .about-content, .about-images, .why-content, .why-image, .contact-info, .contact-form-wrap, .service-main, .service-sidebar, .how-item, .service-hero-img, .service-img-grid').forEach(el => {
    el.classList.add('reveal');
  });
  const obs = new IntersectionObserver(entries => {
    entries.forEach(e => { if (e.isIntersecting) e.target.classList.add('visible'); });
  }, { threshold: 0.08 });
  document.querySelectorAll('.reveal').forEach(el => obs.observe(el));
}

function updateThemeIcon(theme) {
  document.querySelectorAll('#themeToggle i, #mobileThemeToggle i').forEach(icon => {
    icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
  });
  const label = document.querySelector('#mobileThemeToggle span');
  if (label) label.textContent = theme === 'dark' ? 'Light Mode' : 'Dark Mode';
}

// Counter animation
function animateCounters() {
  document.querySelectorAll('[data-target]').forEach(el => {
    const target = parseInt(el.dataset.target);
    const dur = 2000, start = performance.now();
    (function update(now) {
      const p = Math.min((now - start) / dur, 1);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3)));
      if (p < 1) requestAnimationFrame(update);
    })(start);
  });
}

// Auto-apply saved theme on load before render
(function() {
  const t = localStorage.getItem('theme') || 'light';
  document.documentElement.setAttribute('data-theme', t);
})();
