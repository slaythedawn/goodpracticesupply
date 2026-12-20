// Recalculate from the label counts, even after the navigation replaces the DOM.
document.addEventListener('input', (event) => {
  const panel = event.target.closest('#pack-count');
  if (!panel) return;
  const counts = Array.from(panel.querySelectorAll('input'), (input) => {
    const value = input.value.trim();
    const valid = /^\d{1,4}$/.test(value) && Number(value) > 0;
    input.setAttribute('aria-invalid', String(!valid));
    return valid ? Number(value) : 0;
  });
  const total = counts[0] * counts[1];
  panel.querySelector('output').textContent = total
    ? total.toLocaleString('en-AU')
    : 'Enter whole numbers from 1 to 9,999';
});
