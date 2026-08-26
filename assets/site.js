/* Studio Legale Lizzani — progressive enhancement, no dependencies */
(function () {
  'use strict';

  var $ = function (selector, root) { return (root || document).querySelector(selector); };
  var $$ = function (selector, root) { return Array.prototype.slice.call((root || document).querySelectorAll(selector)); };
  var isEnglish = document.documentElement.lang === 'en';
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Desktop panels used by legacy internal pages. */
  $$('[data-panel-toggle]').forEach(function (button) {
    var panel = document.getElementById(button.getAttribute('data-panel-toggle'));
    if (!panel) return;
    function close() {
      panel.classList.remove('is-open');
      button.setAttribute('aria-expanded', 'false');
    }
    button.addEventListener('click', function (event) {
      event.stopPropagation();
      var opening = button.getAttribute('aria-expanded') !== 'true';
      $$('.nav-panel.is-open').forEach(function (item) { item.classList.remove('is-open'); });
      $$('[data-panel-toggle][aria-expanded="true"]').forEach(function (item) { item.setAttribute('aria-expanded', 'false'); });
      panel.classList.toggle('is-open', opening);
      button.setAttribute('aria-expanded', String(opening));
    });
    panel.addEventListener('click', function (event) { event.stopPropagation(); });
    document.addEventListener('click', close);
    document.addEventListener('keydown', function (event) { if (event.key === 'Escape') close(); });
  });

  /* Accessible mobile drawer. */
  var drawerToggle = $('[data-drawer-toggle]');
  var drawer = $('#site-drawer');
  if (drawerToggle && drawer) {
    var previousFocus = null;
    function setDrawer(open) {
      drawer.classList.toggle('is-open', open);
      drawerToggle.setAttribute('aria-expanded', String(open));
      drawerToggle.setAttribute('aria-label', open ? (isEnglish ? 'Close menu' : 'Chiudi il menu') : (isEnglish ? 'Open menu' : 'Apri il menu'));
      document.body.style.overflow = open ? 'hidden' : '';
      var menuIcon = $('.ico-menu', drawerToggle);
      var closeIcon = $('.ico-close', drawerToggle);
      if (menuIcon) { menuIcon.hidden = open; menuIcon.style.display = open ? 'none' : ''; }
      if (closeIcon) { closeIcon.hidden = !open; closeIcon.style.display = open ? '' : 'none'; }
      [$('#main'), $('.site-foot')].forEach(function (element) {
        if (!element) return;
        if (open) element.setAttribute('inert', '');
        else element.removeAttribute('inert');
      });
      if (open) {
        previousFocus = document.activeElement;
        var first = drawer.querySelector('a, button');
        if (first) first.focus();
      } else if (previousFocus && previousFocus.focus) {
        previousFocus.focus();
      }
    }
    drawerToggle.addEventListener('click', function () { setDrawer(!drawer.classList.contains('is-open')); });
    drawer.addEventListener('click', function (event) { if (event.target.closest('a')) setDrawer(false); });
    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && drawer.classList.contains('is-open')) setDrawer(false);
    });
  }

  /* Reveal is decorative; content remains visible when unsupported. */
  var reveals = $$('.reveal');
  if (reduceMotion || !('IntersectionObserver' in window)) {
    reveals.forEach(function (item) { item.classList.add('is-in'); });
  } else {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add('is-in');
        revealObserver.unobserve(entry.target);
      });
    }, { rootMargin: '0px 0px -7% 0px', threshold: 0.05 });
    reveals.forEach(function (item) { revealObserver.observe(item); });
  }

  /* Current-section indicator for legacy article navigation. */
  var pageLinks = $$('.pagenav a[href^="#"]');
  if (pageLinks.length && 'IntersectionObserver' in window) {
    var pageMap = {};
    var targets = pageLinks.map(function (link) {
      var target = document.getElementById(link.getAttribute('href').slice(1));
      if (target) pageMap[target.id] = link;
      return target;
    }).filter(Boolean);
    var pageObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        pageLinks.forEach(function (link) { link.classList.remove('is-active'); });
        if (pageMap[entry.target.id]) pageMap[entry.target.id].classList.add('is-active');
      });
    }, { rootMargin: '-22% 0px -68% 0px' });
    targets.forEach(function (target) { pageObserver.observe(target); });
  }

  var toTop = $('.to-top');
  if (toTop) {
    function updateTop() { toTop.classList.toggle('is-shown', window.scrollY > 700); }
    window.addEventListener('scroll', updateTop, { passive: true });
    updateTop();
    toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: reduceMotion ? 'auto' : 'smooth' }); });
  }

  $$('[data-year]').forEach(function (item) { item.textContent = String(new Date().getFullYear()); });

  /* Language controls on legacy pages: real English URLs take precedence. */
  $$('.lang-switch button').forEach(function (button) {
    button.addEventListener('click', function () {
      var language = button.getAttribute('data-lang');
      var explicit = button.getAttribute('data-href');
      try { localStorage.setItem('sll-lang', language); } catch (error) {}
      if (explicit) {
        window.location.href = explicit;
      } else if (language === 'en') {
        window.location.href = 'index-en.html';
      } else {
        window.location.href = '/';
      }
    });
  });

  /* Contact forms use fetch when available, normal POST otherwise. */
  $$('[data-contact-form]').forEach(function (form) {
    if (!window.fetch || !window.FormData) return;
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var status = $('[data-form-status]', form);
      var button = $('button[type="submit"]', form);
      if (!form.reportValidity()) return;
      if (status) {
        status.className = 'form-status';
        status.textContent = isEnglish ? 'Sending…' : 'Invio in corso…';
      }
      if (button) button.disabled = true;
      fetch(form.action, {
        method: 'POST',
        body: new FormData(form),
        headers: { 'Accept': 'application/json' },
        credentials: 'same-origin'
      }).then(function (response) {
        return response.json().catch(function () { return {}; }).then(function (data) {
          if (!response.ok || !data.ok) throw new Error(data.error || (isEnglish ? 'The request could not be sent.' : 'Non è stato possibile inviare la richiesta.'));
          return data;
        });
      }).then(function (data) {
        form.reset();
        if (status) {
          status.className = 'form-status is-success';
          status.textContent = isEnglish ? 'Thank you. Your enquiry has been received.' : (data.message || 'Richiesta ricevuta. Lo Studio ti ricontatterà.');
        }
        if (window.fbq) window.fbq('track', 'Lead');
      }).catch(function (error) {
        if (status) {
          status.className = 'form-status is-error';
          status.textContent = error.message;
        }
      }).finally(function () {
        if (button) button.disabled = false;
      });
    });
  });

  /* Consent-first Meta Pixel. No third-party request occurs beforehand. */
  var consentBox = $('#cookie-consent');
  if (consentBox) {
    var consentKey = 'slz-consenso-v1';
    var pixelId = '2816065722067998';
    var choices = $('#cc-choices');
    var marketing = $('#cc-marketing');
    var saveButton = $('[data-cc="save"]', consentBox);
    function readConsent() {
      try { return JSON.parse(localStorage.getItem(consentKey) || 'null'); } catch (error) { return null; }
    }
    function writeConsent(value) {
      try { localStorage.setItem(consentKey, JSON.stringify(value)); } catch (error) {}
    }
    function enablePixel() {
      if (window.fbq) return;
      (function (f, b, e, v, n, t, s) {
        if (f.fbq) return;
        n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
        if (!f._fbq) f._fbq = n;
        n.push = n; n.loaded = true; n.version = '2.0'; n.queue = [];
        t = b.createElement(e); t.async = true; t.src = v;
        s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s);
      })(window, document, 'script', 'https://connect.facebook.net/en_US/fbevents.js');
      window.fbq('init', pixelId);
      window.fbq('track', 'PageView');
    }
    function openConsent(showChoices) {
      consentBox.hidden = false;
      if (showChoices && choices) choices.hidden = false;
      if (showChoices && saveButton) saveButton.hidden = false;
      var chooseButton = $('[data-cc="choose"]', consentBox);
      if (showChoices && chooseButton) chooseButton.hidden = true;
      var saved = readConsent();
      if (saved && marketing) marketing.checked = !!saved.marketing;
    }
    var initialConsent = readConsent();
    if (initialConsent && initialConsent.marketing) enablePixel();
    if (!initialConsent) openConsent(false);
    consentBox.addEventListener('click', function (event) {
      var control = event.target.closest('[data-cc]');
      if (!control) return;
      var action = control.getAttribute('data-cc');
      if (action === 'choose') { openConsent(true); return; }
      var consent = { necessary: true, marketing: action === 'all' || (action === 'save' && !!(marketing && marketing.checked)), date: new Date().toISOString() };
      writeConsent(consent);
      if (consent.marketing) enablePixel();
      consentBox.hidden = true;
    });
    document.addEventListener('click', function (event) {
      var opener = event.target.closest('[data-cookie-open]');
      if (!opener) return;
      event.preventDefault();
      openConsent(true);
    });
  }
})();
