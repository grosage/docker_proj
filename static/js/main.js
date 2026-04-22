// Live clock
function updateTime() {
  const el = document.getElementById('live-time');
  if (!el) return;
  const now = new Date();
  el.textContent = now.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit', second: '2-digit' });
}
updateTime();
setInterval(updateTime, 1000);

// Auto-dismiss messages after 4s
setTimeout(() => {
  document.querySelectorAll('.message').forEach(m => {
    m.style.transition = 'opacity .4s';
    m.style.opacity = '0';
    setTimeout(() => m.remove(), 400);
  });
}, 4000);
