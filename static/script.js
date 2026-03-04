// ============================================================
// script.js - JavaScript for Portfolio Website
// Mansoor Ur Rehman | BS Software Engineering - 5th Semester
// ============================================================

// ============================================================
// 1. SKILL BARS ANIMATION
// When the Skills page loads, animate the progress bars
// ============================================================
function animateSkillBars() {
    // Get all skill fill elements
    const skillFills = document.querySelectorAll('.skill-fill');

    skillFills.forEach(function(bar) {
        // The target width is stored in data-width attribute (e.g. data-width="85")
        const targetWidth = bar.getAttribute('data-width');

        // Use setTimeout to delay animation slightly (looks better)
        setTimeout(function() {
            bar.style.width = targetWidth + '%';
        }, 300);
    });
}

// ============================================================
// 2. SCROLL ANIMATION (Fade-in elements as user scrolls)
// ============================================================
function setupScrollAnimation() {
    // Select all elements with class "animate-on-scroll"
    const elements = document.querySelectorAll('.animate-on-scroll');

    function checkVisibility() {
        elements.forEach(function(el) {
            // getBoundingClientRect gives position relative to viewport
            const rect = el.getBoundingClientRect();

            // If element is in the visible area (viewport)
            if (rect.top < window.innerHeight - 100) {
                el.classList.add('visible'); // Add class to trigger CSS animation
            }
        });
    }

    // Check on scroll
    window.addEventListener('scroll', checkVisibility);

    // Check once on page load too
    checkVisibility();
}

// ============================================================
// 3. CHATBOT SUGGESTION BUTTONS
// When user clicks a suggestion, put it in the input field
// ============================================================
function setupSuggestionButtons() {
    const buttons = document.querySelectorAll('.suggestion-btn');
    const input   = document.querySelector('#question-input');

    if (!input) return; // not on chatbot page, skip

    buttons.forEach(function(btn) {
        btn.addEventListener('click', function() {
            // Put the button text into the input field
            input.value = btn.textContent;
            input.focus();
        });
    });
}

// ============================================================
// 4. MOBILE NAV TOGGLE (hamburger menu for small screens)
// ============================================================
function setupMobileNav() {
    const toggle = document.querySelector('.nav-toggle');
    const navLinks = document.querySelector('.nav-links');

    if (!toggle || !navLinks) return;

    toggle.addEventListener('click', function() {
        // Toggle open class to show/hide nav on mobile
        navLinks.classList.toggle('open');
    });
}

// ============================================================
// 5. ACTIVE NAV LINK HIGHLIGHTING
// Adds "active" class to current page link in navbar
// ============================================================
function highlightCurrentPage() {
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-links a');

    navLinks.forEach(function(link) {
        // If link href matches current URL path
        if (link.getAttribute('href') === currentPath) {
            link.style.color = 'var(--primary)';
            link.style.fontWeight = 'bold';
        }
    });
}

// ============================================================
// 6. FLASH MESSAGE AUTO-HIDE
// Hides flash messages after 4 seconds
// ============================================================
function autoHideFlashMessages() {
    const flashes = document.querySelectorAll('.flash');

    flashes.forEach(function(flash) {
        setTimeout(function() {
            flash.style.transition = 'opacity 0.5s ease';
            flash.style.opacity = '0';

            // Remove from DOM after fade
            setTimeout(function() {
                flash.remove();
            }, 500);
        }, 4000); // 4 seconds
    });
}

// ============================================================
// 7. TYPING EFFECT for Hero heading
// ============================================================
function setupTypingEffect() {
    const target = document.querySelector('.typing-text');
    if (!target) return;

    const text = target.getAttribute('data-text') || target.textContent;
    target.textContent = '';

    let i = 0;
    function typeChar() {
        if (i < text.length) {
            target.textContent += text[i];
            i++;
            setTimeout(typeChar, 80); // 80ms between each character
        }
    }

    // Start after small delay
    setTimeout(typeChar, 600);
}

// ============================================================
// 8. COUNTER ANIMATION (optional, for stats)
// ============================================================
function animateCounters() {
    const counters = document.querySelectorAll('.counter');

    counters.forEach(function(counter) {
        const target = parseInt(counter.getAttribute('data-target'));
        let current = 0;
        const step = Math.ceil(target / 50); // 50 steps

        const timer = setInterval(function() {
            current += step;
            if (current >= target) {
                current = target;
                clearInterval(timer);
            }
            counter.textContent = current;
        }, 30);
    });
}

// ============================================================
// RUN EVERYTHING WHEN PAGE LOADS
// ============================================================
document.addEventListener('DOMContentLoaded', function() {
    animateSkillBars();       // Animate skill progress bars
    setupScrollAnimation();   // Fade in on scroll
    setupSuggestionButtons(); // Chatbot suggestion clicks
    setupMobileNav();         // Hamburger menu
    highlightCurrentPage();   // Active nav link
    autoHideFlashMessages();  // Auto-hide alerts
    setupTypingEffect();      // Typing animation in hero
    animateCounters();        // Number counters

    console.log("Portfolio scripts loaded! - Mansoor Ur Rehman");
});
