/* Project CLEAR interactive illustration. No camera, AI model, or measurement input is connected. */
(() => {
  const range = document.getElementById('heightRange');
  const output = document.getElementById('heightReadout');
  const diff = document.getElementById('differenceReadout');
  const result = document.getElementById('resultPanel');
  const title = document.getElementById('resultTitle');
  const explanation = document.getElementById('resultExplanation');
  const sign = document.getElementById('digitalSign');
  const box = document.getElementById('vehicleBox');
  const vehicle = document.getElementById('vehicleVisual');
  const tagBg = document.getElementById('detectTagBg');
  const presets = [...document.querySelectorAll('.preset')];
  const colors = { safe: '#73f3d2', warning: '#ffca7e', danger: '#ff8982' };
  const feetInches = inches => `${Math.floor(inches / 12)}′ ${String(inches % 12)}″`;

  function update(inches) {
    inches = Number(inches);
    range.value = String(inches);
    output.textContent = feetInches(inches);
    const difference = inches - 102;
    diff.textContent = `${difference > 0 ? '+' : difference < 0 ? '−' : ''}${Math.abs(difference)} IN`;
    // WARNING is an illustrative zone around the limit, not a measured confidence interval.
    const classification = inches > 102 ? 'danger' : inches >= 96 ? 'warning' : 'safe';
    const label = classification === 'danger' ? 'TOO TALL' : classification === 'warning' ? 'WARNING' : 'SAFE';
    const details = {
      safe: 'The manually entered height is below the demonstration warning zone.',
      warning: 'The manually entered height is within 6 inches of the bridge limit. Check clearance.',
      danger: 'The manually entered height exceeds the 8′6″ limit. Show a stop warning.'
    };
    title.innerHTML = `<span class="result-dot"></span> ${label}`;
    explanation.textContent = details[classification];
    result.className = `result-panel${classification === 'warning' ? ' warn' : classification === 'danger' ? ' danger' : ''}`;
    sign.className = `digital-sign${classification === 'warning' ? ' warning' : classification === 'danger' ? ' danger' : ''}`;
    sign.textContent = classification === 'danger' ? 'TOO TALL — STOP' : classification === 'warning' ? 'CHECK HEIGHT' : 'CLEAR AHEAD';
    const color = colors[classification];
    box.setAttribute('stroke', color);
    tagBg.setAttribute('fill', color);
    // Concept visualization only: approximate truck height scales with slider.
    const scale = 0.70 + (inches - 60) / 96 * 0.72;
    vehicle.setAttribute('transform', `translate(0 ${319 * (1 - scale)}) scale(1 ${scale})`);
    const y = 229 - (inches - 96) * .66;
    const height = 112 + (inches - 96) * .66;
    box.setAttribute('y', String(y));
    box.setAttribute('height', String(height));
    tagBg.setAttribute('y', String(y - 22));
    document.getElementById('detectTagText').setAttribute('y', String(y - 6));
    presets.forEach(preset => preset.classList.toggle('active', Number(preset.dataset.height) === inches));
  }
  range?.addEventListener('input', e => update(e.target.value));
  presets.forEach(preset => preset.addEventListener('click', () => update(preset.dataset.height)));
  document.getElementById('resetDemo')?.addEventListener('click', () => update(96));
  update(96);
  const menu = document.getElementById('menuBtn');
  const nav = document.querySelector('.nav');
  menu?.addEventListener('click', () => {
    const open = !nav.classList.contains('open');
    nav.classList.toggle('open', open);
    menu.setAttribute('aria-expanded', String(open));
    menu.setAttribute('aria-label', open ? 'Close navigation' : 'Open navigation');
    menu.textContent = open ? '×' : '☰';
  });
  nav?.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
    nav.classList.remove('open');
    menu.setAttribute('aria-expanded', 'false');
    menu.setAttribute('aria-label', 'Open navigation');
    menu.textContent = '☰';
  }));
})();
