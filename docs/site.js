'use strict';
const controls = document.querySelector('.controls');
const search = document.querySelector('#search');
const lanes = [...document.querySelectorAll('.lane')];
const filters = [...document.querySelectorAll('[data-filter]')];
const results = document.querySelector('#results');
const preview = document.querySelector('#preview');
let track = 'all';
let active = null;
let closeTimer = 0;
let dismissed = null;
const normalize = value => value.toLowerCase().replace(/[μµ]/g, 'mu').normalize('NFKD');

function closePreview() {
  window.clearTimeout(closeTimer);
  active = null;
  preview.hidden = true;
}

function update() {
  closePreview();
  const terms = normalize(search.value.trim()).split(/\s+/).filter(Boolean);
  let total = 0;
  for (const lane of lanes) {
    const chosen = track === 'all' || lane.dataset.lane === track;
    let count = 0;
    for (const card of lane.querySelectorAll('.card')) {
      const haystack = normalize(card.dataset.search);
      card.hidden = !chosen || !terms.every(term => haystack.includes(term));
      if (!card.hidden) count++;
    }
    lane.querySelector('.lane-count').textContent = count;
    lane.hidden = !count;
    total += count;
  }
  document.querySelector('.landscape').classList.toggle('filtered', track !== 'all');
  document.querySelector('.empty').hidden = total > 0;
  results.textContent = total + (total === 1 ? ' work' : ' works');
}

function showPreview(anchor) {
  window.clearTimeout(closeTimer);
  if (dismissed === anchor) return;
  active = anchor;
  preview.textContent = document.getElementById(anchor.getAttribute('aria-describedby')).textContent;
  preview.hidden = false;
  const rect = anchor.getBoundingClientRect();
  const panel = preview.getBoundingClientRect();
  const left = Math.max(12, Math.min(rect.left, innerWidth - panel.width - 12));
  const y = rect.bottom + panel.height + 8 <= innerHeight ? rect.bottom + 5 : rect.top - panel.height - 5;
  preview.style.left = left + 'px';
  preview.style.top = Math.max(8, y) + 'px';
}
for (const anchor of document.querySelectorAll('.work-link')) {
  anchor.addEventListener('pointerenter', event => {
    if (event.pointerType === 'mouse' || event.pointerType === 'pen') showPreview(anchor);
  });
  anchor.addEventListener('pointerleave', () => {
    if (dismissed === anchor) dismissed = null;
    if (active === anchor && !anchor.matches(':focus-visible')) closeTimer = window.setTimeout(closePreview, 180);
  });
  anchor.addEventListener('focus', () => {
    if (anchor.matches(':focus-visible')) showPreview(anchor);
  });
  anchor.addEventListener('blur', () => {
    if (active === anchor) closePreview();
    if (dismissed === anchor) dismissed = null;
  });
}
preview.addEventListener('pointerenter', () => window.clearTimeout(closeTimer));
preview.addEventListener('pointerleave', () => {
  if (active && !active.matches(':focus-visible')) closeTimer = window.setTimeout(closePreview, 180);
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && active) {
    dismissed = active;
    closePreview();
  }
});
window.addEventListener('resize', closePreview);
window.addEventListener('scroll', closePreview, {passive: true});
for (const filter of filters) {
  filter.addEventListener('click', () => {
    track = filter.dataset.filter;
    for (const item of filters) item.setAttribute('aria-pressed', String(item === filter));
    update();
  });
}
search.addEventListener('input', update);
controls.hidden = false;
