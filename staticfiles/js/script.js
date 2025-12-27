// ================================
// GENERAL JS FOR BUS PASS APP
// ================================

// Smooth scroll for anchor links
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        document.querySelector(this.getAttribute('href')).scrollIntoView({
            behavior: 'smooth'
        });
    });
});

// ================================
// QR CODE SCANNING PLACEHOLDER
// ================================

function scanQRCode() {
    alert("QR scanning feature will be integrated here!");
}

// Example usage: call scanQRCode() on button click
// <button onclick="scanQRCode()" class="btn btn-primary">Scan QR</button>

// ================================
// BUTTON HOVER EFFECT
// ================================

const buttons = document.querySelectorAll('.btn');
buttons.forEach(btn => {
    btn.addEventListener('mouseenter', () => {
        btn.style.transform = 'scale(1.05)';
        btn.style.transition = '0.2s';
    });
    btn.addEventListener('mouseleave', () => {
        btn.style.transform = 'scale(1)';
    });
});
