// ==============================
// Footer Year
// ==============================
const yearEl = document.getElementById('year');
if (yearEl) yearEl.textContent = new Date().getFullYear();

// ==============================
// Toast Helper
// ==============================
const toast = document.getElementById('toast');
function showToast(msg, time = 3000) {
  toast.textContent = msg;
  toast.classList.add('show');
  clearTimeout(toast._t);
  toast._t = setTimeout(() => toast.classList.remove('show'), time);
}

// ==============================
// Contact Form Handling
// ==============================
const form = document.getElementById('contactForm');
if (form) {
  form.addEventListener('submit', e => {
    e.preventDefault();

    const data = {
      name: form.name.value.trim(),
      email: form.email.value.trim(),
      subject: form.subject.value.trim(),
      message: form.message.value.trim()
    };

    if (!data.name || !data.email || !data.subject || !data.message) {
      showToast('Please complete all fields.');
      return;
    }

    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (!re.test(data.email)) {
      showToast('Please enter a valid email address.');
      return;
    }

    showToast('Sending message...');
    setTimeout(() => {
      showToast('Message sent — we will reply within 1–2 business days.');
      form.reset();
    }, 900);
  });
}

// ==============================
// Chat Button
// ==============================
const chatBtn = document.getElementById('openChat');
if (chatBtn) {
  chatBtn.addEventListener('click', () => {
    const q = prompt('Quick chat with AirLytic — enter your question:');
    if (q && q.trim()) {
      alert('Thanks! A team member will follow up via email if you provide contact details.');
    }
  });
}

// blog

document.addEventListener('DOMContentLoaded', function() { 
  // 1. Consistent Description Length (Truncation)
  const descriptions = document.querySelectorAll('.blog-card .card-desc');
  const maxLength = 200; // Set a maximum character length for consistency

  descriptions.forEach(p => {
    const fullText = p.textContent.trim();

    if (fullText.length > maxLength) {
      // Find the last space before the maximum length
      let truncatedText = fullText.substring(0, maxLength);
      let lastSpace = truncatedText.lastIndexOf(' ');

      // Truncate at the last space for clean cutoff
      if (lastSpace !== -1) {
        truncatedText = truncatedText.substring(0, lastSpace);
      }
      
      p.textContent = truncatedText + '...';
    }
  });

  // 2. Animation on Refresh (Fade In)
  const container = document.getElementById('blogContainer');
  if (container) {
    // Use a short timeout to ensure the browser has applied the initial CSS state (opacity: 0)
    setTimeout(() => {
      container.classList.add('fade-in-on-load');
    }, 50); 
  }
});


