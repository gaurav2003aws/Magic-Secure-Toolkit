// Main JavaScript for Magic Secure Toolkit

document.addEventListener('DOMContentLoaded', function() {
    // Initialize loading states for all forms
    initializeFormLoading();
    
    // Add input validation helpers
    initializeInputValidation();
    
    // Initialize tooltips if any
    initializeTooltips();
    
    // Initialize enhanced AI background animations
    initializeAIBackground();
});

/**
 * Initialize loading states for form submissions
 */
function initializeFormLoading() {
    const forms = document.querySelectorAll('form');
    
    forms.forEach(form => {
        form.addEventListener('submit', function(e) {
            const submitBtn = form.querySelector('button[type="submit"]');
            if (submitBtn) {
                showLoading(submitBtn);
            }
        });
    });
}

/**
 * Show loading state on button
 */
function showLoading(button) {
    const spinner = button.querySelector('.spinner-border');
    const btnText = button.querySelector('.btn-text');
    
    if (spinner && btnText) {
        spinner.classList.remove('d-none');
        btnText.textContent = 'Processing...';
        button.disabled = true;
        button.classList.add('loading');
    }
}

/**
 * Initialize input validation helpers
 */
function initializeInputValidation() {
    // URL validation
    const urlInputs = document.querySelectorAll('input[type="url"]');
    urlInputs.forEach(input => {
        input.addEventListener('input', function() {
            validateURL(this);
        });
    });
    
    // Email validation
    const emailInputs = document.querySelectorAll('input[type="email"]');
    emailInputs.forEach(input => {
        input.addEventListener('input', function() {
            validateEmail(this);
        });
    });
    
    // Domain validation
    const domainInputs = document.querySelectorAll('input[name="domain"]');
    domainInputs.forEach(input => {
        input.addEventListener('input', function() {
            validateDomain(this);
        });
    });
    
    // IP validation
    const ipInputs = document.querySelectorAll('input[name="ip_address"]');
    ipInputs.forEach(input => {
        input.addEventListener('input', function() {
            validateIP(this);
        });
    });
}

/**
 * Validate URL input
 */
function validateURL(input) {
    const value = input.value.trim();
    const isValid = value === '' || isValidURL(value);
    
    updateInputValidation(input, isValid);
}

/**
 * Validate email input
 */
function validateEmail(input) {
    const value = input.value.trim();
    const isValid = value === '' || isValidEmail(value);
    
    updateInputValidation(input, isValid);
}

/**
 * Validate domain input
 */
function validateDomain(input) {
    const value = input.value.trim();
    const isValid = value === '' || isValidDomain(value);
    
    updateInputValidation(input, isValid);
}

/**
 * Validate IP input
 */
function validateIP(input) {
    const value = input.value.trim();
    const isValid = value === '' || isValidIP(value);
    
    updateInputValidation(input, isValid);
}

/**
 * Update input validation state
 */
function updateInputValidation(input, isValid) {
    input.classList.remove('is-valid', 'is-invalid');
    
    if (input.value.trim() !== '') {
        if (isValid) {
            input.classList.add('is-valid');
        } else {
            input.classList.add('is-invalid');
        }
    }
}

/**
 * Check if URL is valid
 */
function isValidURL(string) {
    try {
        const url = new URL(string);
        return url.protocol === 'http:' || url.protocol === 'https:';
    } catch (_) {
        return false;
    }
}

/**
 * Check if email is valid
 */
function isValidEmail(email) {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
}

/**
 * Check if domain is valid
 */
function isValidDomain(domain) {
    const domainRegex = /^[a-zA-Z0-9][a-zA-Z0-9-]*[a-zA-Z0-9]*\.([a-zA-Z]{2,})+$/;
    return domainRegex.test(domain);
}

/**
 * Check if IP address is valid
 */
function isValidIP(ip) {
    const ipv4Regex = /^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$/;
    const ipv6Regex = /^(?:[0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4}$/;
    
    return ipv4Regex.test(ip) || ipv6Regex.test(ip);
}

/**
 * Initialize Bootstrap tooltips
 */
function initializeTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showNotification('Copied to clipboard!', 'success');
    }).catch(function(err) {
        console.error('Could not copy text: ', err);
        showNotification('Failed to copy to clipboard', 'error');
    });
}

/**
 * Show notification
 */
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type === 'error' ? 'danger' : type} alert-dismissible fade show position-fixed`;
    alertDiv.style.cssText = 'top: 20px; right: 20px; z-index: 1050; min-width: 300px;';
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    document.body.appendChild(alertDiv);
    
    // Auto-remove after 3 seconds
    setTimeout(() => {
        if (alertDiv.parentNode) {
            alertDiv.remove();
        }
    }, 3000);
}

/**
 * Format JSON for better display
 */
function formatJSON(obj) {
    return JSON.stringify(obj, null, 2);
}

/**
 * Smooth scroll to element
 */
function smoothScrollTo(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({ behavior: 'smooth' });
    }
}



/**
 * Initialize AI background animations
 */
function initializeAIBackground() {
    createParticles();
    createNeuralNetwork();
}

/**
 * Create floating particles with enhanced effects
 */
function createParticles() {
    const particlesContainer = document.getElementById('particles');
    const particleCount = 80;
    
    for (let i = 0; i < particleCount; i++) {
        const particle = document.createElement('div');
        particle.className = 'particle';
        
        // Random starting position and properties
        particle.style.left = Math.random() * 100 + '%';
        particle.style.animationDelay = Math.random() * 20 + 's';
        particle.style.animationDuration = (15 + Math.random() * 15) + 's';
        
        // Add random opacity for depth effect
        particle.style.opacity = 0.3 + Math.random() * 0.7;
        
        particlesContainer.appendChild(particle);
    }
}

/**
 * Create enhanced neural network lines
 */
function createNeuralNetwork() {
    const networkContainer = document.getElementById('neural-network');
    const lineCount = 25;
    
    for (let i = 0; i < lineCount; i++) {
        const line = document.createElement('div');
        line.className = 'network-line';
        
        // Random positioning and rotation
        line.style.top = Math.random() * 100 + '%';
        line.style.left = Math.random() * 100 + '%';
        line.style.width = (30 + Math.random() * 300) + 'px';
        line.style.transform = `rotate(${Math.random() * 360}deg)`;
        line.style.animationDelay = Math.random() * 6 + 's';
        line.style.opacity = 0.1 + Math.random() * 0.2;
        
        networkContainer.appendChild(line);
    }
}
