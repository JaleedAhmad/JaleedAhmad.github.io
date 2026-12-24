const navbar = document.getElementById('navbar');
const scrollProgress = document.getElementById('scroll-progress');
const motionPreference = window.matchMedia('(prefers-reduced-motion: reduce)');

// Native anchors preserve hashes, browser history, and keyboard navigation.
// CSS scroll-margin-top keeps destinations clear of the fixed navigation.
function updateScrollUI() {
    navbar?.classList.toggle('scrolled', window.scrollY > 50);
    const range = document.documentElement.scrollHeight - document.documentElement.clientHeight;
    if (scrollProgress) scrollProgress.style.width = `${range > 0 ? window.scrollY / range * 100 : 0}%`;
}
window.addEventListener('scroll', updateScrollUI, { passive: true });
window.addEventListener('resize', updateScrollUI);
updateScrollUI();

// Reveal once; leave content visible when motion is reduced or the API is absent.
let revealObserver;
if ('IntersectionObserver' in window && !motionPreference.matches) {
    revealObserver = new IntersectionObserver(entries => {
        for (const entry of entries) {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                revealObserver.unobserve(entry.target);
            }
        }
    }, { threshold: 0.1 });
    document.querySelectorAll('.project-card, .experience-item, .section-header, .about-content').forEach(element => {
        element.classList.add('scroll-reveal');
        revealObserver.observe(element);
    });
}
motionPreference.addEventListener('change', () => {
    if (motionPreference.matches) {
        revealObserver?.disconnect();
        document.querySelectorAll('.scroll-reveal').forEach(element => element.classList.add('is-visible'));
    }
});

const menuButton = document.getElementById('mobile-menu');
const navLinks = document.getElementById('navigation-links');
const mobileViewport = window.matchMedia('(max-width: 768px)');
if (menuButton && navLinks) {
    menuButton.dataset.enhanced = '';
    navLinks.dataset.enhanced = '';
    function setMenu(open, restoreFocus = false) {
        const expanded = mobileViewport.matches && open;
        navLinks.classList.toggle('active', expanded);
        navLinks.inert = mobileViewport.matches && !expanded;
        menuButton.setAttribute('aria-expanded', String(expanded));
        menuButton.setAttribute('aria-label', expanded ? 'Close navigation' : 'Open navigation');
        menuButton.querySelector('.menu-symbol').textContent = expanded ? '×' : '☰';
        if (restoreFocus) menuButton.focus();
    }
    menuButton.addEventListener('click', () => setMenu(menuButton.getAttribute('aria-expanded') !== 'true'));
    navLinks.addEventListener('click', event => {
        if (event.target.closest('a')) setMenu(false, mobileViewport.matches);
    });
    document.addEventListener('keydown', event => {
        if (event.key === 'Escape' && menuButton.getAttribute('aria-expanded') === 'true') setMenu(false, true);
    });
    document.addEventListener('click', event => {
        if (!navbar.contains(event.target) && menuButton.getAttribute('aria-expanded') === 'true') {
            setMenu(false, navLinks.contains(document.activeElement));
        }
    });
    mobileViewport.addEventListener('change', () => {
        const focusWasInMenu = navLinks.contains(document.activeElement);
        const focusWasOnButton = document.activeElement === menuButton;
        setMenu(false, mobileViewport.matches && focusWasInMenu);
        if (!mobileViewport.matches && focusWasOnButton) navLinks.querySelector('a').focus();
    });
    setMenu(false);
}

// A quiet oscilloscope trace sits behind the bench instead of a particle field.
const canvas = document.getElementById('scope-canvas');
const ctx = canvas?.getContext('2d');
if (ctx) {
    let width = 0;
    let height = 0;
    let frameId = null;
    let phase = 0;

    function resizeCanvas() {
        width = window.innerWidth;
        height = window.innerHeight;
        const scale = Math.min(window.devicePixelRatio || 1, 2);
        canvas.width = Math.round(width * scale);
        canvas.height = Math.round(height * scale);
        ctx.setTransform(scale, 0, 0, scale, 0, 0);
        draw();
    }

    function draw() {
        ctx.clearRect(0, 0, width, height);
        const mid = height * 0.72;
        ctx.beginPath();
        ctx.lineWidth = 1.5;
        ctx.strokeStyle = 'rgba(232, 168, 74, 0.28)';
        for (let x = 0; x <= width; x += 4) {
            const y = mid
                + Math.sin((x + phase) * 0.012) * 18
                + Math.sin((x + phase) * 0.031) * 7;
            if (x === 0) ctx.moveTo(x, y);
            else ctx.lineTo(x, y);
        }
        ctx.stroke();
    }

    function animate() {
        if (document.hidden || motionPreference.matches) {
            frameId = null;
            return;
        }
        phase += 1.4;
        draw();
        frameId = requestAnimationFrame(animate);
    }

    function syncAnimation() {
        if (frameId !== null) cancelAnimationFrame(frameId);
        frameId = null;
        draw();
        if (!document.hidden && !motionPreference.matches) frameId = requestAnimationFrame(animate);
    }

    window.addEventListener('resize', resizeCanvas);
    document.addEventListener('visibilitychange', syncAnimation);
    motionPreference.addEventListener('change', syncAnimation);
    resizeCanvas();
    syncAnimation();
}
