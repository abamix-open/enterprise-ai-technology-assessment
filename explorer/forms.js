'use strict';

const formStylesheet = new URL('forms.css', document.currentScript.src);
let hubSpot;

function loadHubSpot() {
  if (!hubSpot) {
    hubSpot = new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = 'https://js.hsforms.net/forms/embed/v2.js';
      script.addEventListener('load', () => resolve(window.hbspt?.forms), {once: true});
      script.addEventListener('error', reject, {once: true});
      document.head.append(script);
    });
  }
  return hubSpot;
}

function styleFrame(target) {
  const iframe = target.querySelector('iframe');
  if (!iframe) return;

  iframe.title = target.dataset.formTitle;
  const frameDocument = iframe.contentDocument;
  if (!frameDocument?.body) return;

  frameDocument.body.id = target.id;
  const stylesheet = frameDocument.createElement('link');
  stylesheet.rel = 'stylesheet';
  stylesheet.href = formStylesheet.href;
  frameDocument.head.append(stylesheet);
}

async function mountForm(target) {
  const status = document.getElementById(target.dataset.status);
  status.textContent = 'Das Formular wird geladen …';
  const fallback = () => {
    status.textContent = 'Das Formular konnte hier nicht geladen werden.';
  };
  const timeout = setTimeout(fallback, 12000);

  try {
    const forms = await loadHubSpot();
    forms.create({
      portalId: '141201082',
      formId: target.dataset.hubspotForm,
      region: 'eu1',
      target: '#' + target.id,
      css: '',
      onFormReady() {
        clearTimeout(timeout);
        status.textContent = '';
        styleFrame(target);
      },
    });
  } catch {
    clearTimeout(timeout);
    fallback();
  }
}

const contact = document.querySelector('#contact-form');
if (contact) {
  function resizeContactFrame() {
    const body = contact.contentDocument?.body;
    if (!body) return;

    const resize = () => {
      contact.style.height = Math.max(40, body.offsetHeight) + 'px';
    };
    new ResizeObserver(resize).observe(body);
    resize();
  }

  contact.addEventListener('load', resizeContactFrame);
  if (contact.contentDocument?.readyState === 'complete') resizeContactFrame();
}

const targets = document.querySelectorAll('[data-hubspot-form]');
if ('IntersectionObserver' in window) {
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (entry.isIntersecting) {
        observer.unobserve(entry.target);
        mountForm(entry.target);
      }
    }
  }, {rootMargin: '200px'});
  targets.forEach(target => observer.observe(target));
} else {
  targets.forEach(mountForm);
}
