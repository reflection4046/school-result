document.addEventListener('DOMContentLoaded', function() {
  const form = document.getElementById('student-form');
  if (!form) return;

  form.addEventListener('submit', function(e) {
    const inputs = form.querySelectorAll('input[type="number"]');
    let hasInvalid = false;
    inputs.forEach(function(inp) {
      const name = inp.name || inp.id || 'field';
      const val = inp.value;
      const container = inp.closest('.col-md-3') || inp.parentNode;
      let feedback = null;
      if (container) feedback = container.querySelector('.invalid-feedback');
      if (!feedback) {
        feedback = document.createElement('div');
        feedback.className = 'invalid-feedback';
        if (container) container.appendChild(feedback);
      }

      if (val === '') {
        // clear previous state
        inp.classList.remove('is-invalid');
        inp.classList.remove('is-valid');
        feedback.textContent = '';
        return;
      }
      const iv = Number(val);
      if (!Number.isFinite(iv) || iv < 0 || iv > 100) {
        hasInvalid = true;
        inp.classList.add('is-invalid');
        inp.classList.remove('is-valid');
        const msg = (window.VALIDATION_MESSAGES && window.VALIDATION_MESSAGES.range) || '০ থেকে ১০০ এর মধ্যে একটি সংখ্যা দিন';
        feedback.textContent = msg;
      } else {
        inp.classList.remove('is-invalid');
        inp.classList.add('is-valid');
        feedback.textContent = '';
      }
    });

    if (hasInvalid) {
      e.preventDefault();
      // focus the first invalid field
      const first = form.querySelector('.is-invalid');
      if (first) first.focus();
      return false;
    }
  });
});
