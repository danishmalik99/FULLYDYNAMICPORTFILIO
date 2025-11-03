document.addEventListener('DOMContentLoaded', function() {
    initNavbar();
    initScrollAnimations();
    initContactForm();
    initNavbarLinks();
    initParallaxBg();
    animateHeroTitle();
});

function animateHeroTitle() {
    const heroTitle = document.querySelector('.hero-title-animate');
    if (!heroTitle) return;
    const spans = heroTitle.querySelectorAll('span');
    spans.forEach((el, i) => {
        el.style.setProperty('--hero-delay', (i * 120) + 'ms');
    });
    heroTitle.classList.add('hero-animate-play');
}

function initNavbar() {
    const navbar = document.getElementById('navbar');
    
    window.addEventListener('scroll', function() {
        if (window.scrollY > 50) {
            navbar.classList.add('scrolled');
        } else {
            navbar.classList.remove('scrolled');
        }
    });
}

function initScrollAnimations() {
    // Ensure all sections get the fade-in behavior
    document.querySelectorAll('section').forEach(sec => {
        if (!sec.classList.contains('fade-in-section'))
            sec.classList.add('fade-in-section');
    });
    // Stagger children helper
    document.querySelectorAll('.stagger-children').forEach(parent => {
        Array.from(parent.children).forEach((ch,i) => {
            ch.style.setProperty('--stagger-delay', (i*90)+'ms');
        });
    });

    const fadeSections = document.querySelectorAll('.fade-in-section');
    const staggerParents = document.querySelectorAll('.stagger-children');
    const observerOptions = {
        threshold: 0.17,
        rootMargin: '0px 0px -70px 0px'
    };

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.classList.add('is-visible');
                if (entry.target.classList.contains('stagger-children')) {
                    entry.target.classList.add('stagger-in');
                }
            }
        });
    }, observerOptions);

    fadeSections.forEach(sec => observer.observe(sec));
    staggerParents.forEach(parent => observer.observe(parent));
}

function initContactForm() {
    const contactForm = document.getElementById('contact-form');
    
    if (contactForm) {
        contactForm.addEventListener('submit', async function(e) {
            e.preventDefault();
            
            const formData = new FormData(contactForm);
            const submitBtn = contactForm.querySelector('button[type="submit"]');
            const originalBtnText = submitBtn.innerHTML;
            
            submitBtn.disabled = true;
            submitBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-2"></span>Sending...';
            
            try {
                const response = await fetch('/api/contact/', {
                    method: 'POST',
                    body: formData,
                    headers: {
                        'X-CSRFToken': getCookie('csrftoken')
                    }
                });
                
                const data = await response.json();
                
                if (data.ok) {
                    showToast(data.message || 'Your message has been sent successfully!', 'success');
                    contactForm.reset();
                } else {
                    showToast(data.error || 'Failed to send message. Please try again.', 'error');
                }
            } catch (error) {
                console.error('Error:', error);
                showToast('An error occurred. Please try again later.', 'error');
            } finally {
                submitBtn.disabled = false;
                submitBtn.innerHTML = originalBtnText;
            }
        });
    }
}

function initNavbarLinks() {
    const navbarNav = document.getElementById('navbarNav');
    if (!navbarNav) return;

    const collapse = bootstrap.Collapse.getOrCreateInstance(navbarNav, { toggle: false });
    navbarNav.addEventListener('click', function(e) {
        const target = e.target;
        if (target && target.classList.contains('nav-link') && navbarNav.classList.contains('show')) {
            collapse.hide();
        }
    });
}

function showToast(message, type = 'success') {
    const toastContainer = document.getElementById('toast-container');
    
    const toastId = 'toast-' + Date.now();
    const bgClass = type === 'success' ? 'bg-success' : 'bg-danger';
    
    const toastHTML = `
        <div id="${toastId}" class="toast align-items-center text-white ${bgClass} border-0" role="alert" aria-live="assertive" aria-atomic="true">
            <div class="d-flex">
                <div class="toast-body">
                    <i class="fas fa-${type === 'success' ? 'check-circle' : 'exclamation-circle'} me-2"></i>
                    ${message}
                </div>
                <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast" aria-label="Close"></button>
            </div>
        </div>
    `;
    
    toastContainer.insertAdjacentHTML('beforeend', toastHTML);
    
    const toastElement = document.getElementById(toastId);
    const toast = new bootstrap.Toast(toastElement, {
        autohide: true,
        delay: 5000
    });
    
    toast.show();
    
    toastElement.addEventListener('hidden.bs.toast', function() {
        toastElement.remove();
    });
}

function getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    return cookieValue;
}

function initParallaxBg() {
    const bg = document.querySelector('.site-bg');
    if (!bg) return;
    bg.classList.add('parallax');

    const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    if (reduceMotion) return;

    const update = () => {
        const y = window.scrollY || window.pageYOffset;
        const translate = Math.min(y * 0.06, 120); // cap movement
        bg.style.transform = `translateY(${translate}px) scale(1.06)`;
    };

    update();
    window.addEventListener('scroll', update, { passive: true });
}
