'use strict';

/* ===== Хелперы ===== */
const $  = (s, ctx = document) => ctx.querySelector(s);
const $$ = (s, ctx = document) => [...ctx.querySelectorAll(s)];

/* ===== Прелоадер ===== */
window.addEventListener('load', () => {
  setTimeout(() => $('#preloader').classList.add('is-hidden'), 500);
});

/* ===== Шапка при скролле ===== */
const header = $('#header');
window.addEventListener('scroll', () => {
  header.classList.toggle('is-scrolled', window.scrollY > 30);
});

/* ===== Бургер-меню ===== */
const burger = $('#burger');
const nav = $('#nav');
burger.addEventListener('click', () => {
  burger.classList.toggle('is-open');
  nav.classList.toggle('is-open');
});
$$('.nav__link').forEach((link) => link.addEventListener('click', () => {
  burger.classList.remove('is-open');
  nav.classList.remove('is-open');
}));

/* ===== Reveal при скролле ===== */
const observer = new IntersectionObserver((entries) => {
  entries.forEach((entry) => {
    if (entry.isIntersecting) {
      entry.target.classList.add('is-visible');
      observer.unobserve(entry.target);
    }
  });
}, { threshold: 0.12 });
$$('.reveal').forEach((el) => observer.observe(el));

/* ===== Тост ===== */
const toast = $('#toast');
let toastTimer;
function showToast(msg) {
  toast.textContent = msg;
  toast.classList.add('is-visible');
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => toast.classList.remove('is-visible'), 2600);
}

/* ===== Форма заявки ===== */
$('#form').addEventListener('submit', (e) => {
  e.preventDefault();
  const note = $('#formNote');
  note.textContent = 'Спасибо! Заявка отправлена. Мы свяжемся с вами в ближайшее время.';
  e.target.reset();
  showToast('Заявка отправлена');
  setTimeout(() => (note.textContent = ''), 5000);
});