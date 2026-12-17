const menuToggle = document.querySelector('.menu-toggle');
const siteNav = document.querySelector('#site-nav');

if (menuToggle && siteNav) {
  const mobileMenu = window.matchMedia('(max-width: 760px)');
  menuToggle.hidden = false;
  siteNav.classList.add('is-collapsible');

  const closeMenu = () => {
    menuToggle.setAttribute('aria-expanded', 'false');
    siteNav.classList.remove('is-open');
  };

  menuToggle.addEventListener('click', () => {
    const expanded = menuToggle.getAttribute('aria-expanded') === 'true';
    menuToggle.setAttribute('aria-expanded', String(!expanded));
    siteNav.classList.toggle('is-open', !expanded);
  });

  siteNav.addEventListener('click', (event) => {
    if (event.target.closest('a')) closeMenu();
  });

  document.addEventListener('keydown', (event) => {
    if (event.key === 'Escape' && menuToggle.getAttribute('aria-expanded') === 'true') {
      closeMenu();
      menuToggle.focus();
    }
  });

  mobileMenu.addEventListener('change', closeMenu);
}

const contents = document.querySelector('.section-nav details');
if (contents) {
  const compactContents = window.matchMedia('(max-width: 900px)');
  const updateContents = () => { contents.open = !compactContents.matches; };
  updateContents();
  compactContents.addEventListener('change', updateContents);
}
