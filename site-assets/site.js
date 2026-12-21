/* Studio Legale Lizzani — progressive enhancement, no dependencies */
(function () {
  'use strict';

  var $ = function (selector, root) { return (root || document).querySelector(selector); };
  var $$ = function (selector, root) { return Array.prototype.slice.call((root || document).querySelectorAll(selector)); };
  var isEnglish = document.documentElement.lang === 'en';
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* Practice hero images with empty alt inherit the page title. */
  $$('.page-hero__media img[alt=""]').forEach(function (img) {
    var title = $('#page-title');
    if (title && title.textContent) img.alt = title.textContent.trim();
  });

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
    var fields = $$('input, select, textarea, button', form);
    function setLoading(on) {
      form.classList.toggle('is-loading', on);
      form.setAttribute('aria-busy', on ? 'true' : 'false');
      fields.forEach(function (el) {
        if (el.type === 'hidden') return;
        if (on) el.setAttribute('disabled', '');
        else el.removeAttribute('disabled');
      });
    }
    function clearFieldErrors() {
      $$('.field.is-invalid', form).forEach(function (field) {
        field.classList.remove('is-invalid');
        var hint = $('[data-field-error]', field);
        if (hint) hint.textContent = '';
      });
    }
    form.addEventListener('invalid', function (event) {
      var target = event.target;
      if (!target || !target.closest) return;
      var field = target.closest('.field');
      if (field) field.classList.add('is-invalid');
    }, true);
    form.addEventListener('input', function (event) {
      var target = event.target;
      if (!target || !target.closest) return;
      var field = target.closest('.field');
      if (field && target.checkValidity && target.checkValidity()) field.classList.remove('is-invalid');
    });
    form.addEventListener('submit', function (event) {
      event.preventDefault();
      var status = $('[data-form-status]', form);
      var button = $('button[type="submit"]', form);
      clearFieldErrors();
      if (!form.reportValidity()) {
        if (status) {
          status.className = 'form-status is-error';
          status.textContent = isEnglish
            ? 'Check the highlighted fields and try again.'
            : 'Controlla i campi evidenziati e riprova.';
        }
        return;
      }
      if (status) {
        status.className = 'form-status is-loading';
        status.textContent = isEnglish ? 'Sending…' : 'Invio in corso…';
      }
      if (button) {
        button.dataset.label = button.textContent;
        button.textContent = isEnglish ? 'Sending…' : 'Invio…';
      }
      /* Snapshot before disable: disabled controls are omitted from FormData. */
      var payload = new FormData(form);
      setLoading(true);
      fetch(form.action, {
        method: 'POST',
        body: payload,
        headers: { 'Accept': 'application/json' },
        credentials: 'same-origin'
      }).then(function (response) {
        return response.json().catch(function () { return {}; }).then(function (data) {
          if (!response.ok || !data.ok) throw new Error(data.error || (isEnglish ? 'The request could not be sent. Please try again or call the firm.' : 'Non è stato possibile inviare la richiesta. Riprova o chiama lo Studio.'));
          return data;
        });
      }).then(function (data) {
        form.reset();
        clearFieldErrors();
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
        setLoading(false);
        if (button && button.dataset.label) {
          button.textContent = button.dataset.label;
          delete button.dataset.label;
        }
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
    var consentReturnFocus = null;
    function consentFocusables() {
      return $$('a[href], button:not([disabled]), input:not([disabled]), select:not([disabled]), textarea:not([disabled]), [tabindex]:not([tabindex="-1"])', consentBox)
        .filter(function (el) { return !el.hidden && el.offsetParent !== null; });
    }
    function closeConsent() {
      consentBox.hidden = true;
      consentBox.removeAttribute('aria-modal');
      if (consentReturnFocus && typeof consentReturnFocus.focus === 'function') {
        try { consentReturnFocus.focus(); } catch (e) {}
      }
      consentReturnFocus = null;
    }
    function openConsent(showChoices) {
      consentReturnFocus = document.activeElement;
      consentBox.hidden = false;
      consentBox.setAttribute('aria-modal', 'true');
      if (showChoices && choices) choices.hidden = false;
      if (showChoices && saveButton) saveButton.hidden = false;
      var chooseButton = $('[data-cc="choose"]', consentBox);
      if (showChoices && chooseButton) chooseButton.hidden = true;
      var saved = readConsent();
      if (saved && marketing) marketing.checked = !!saved.marketing;
      var first = $('[data-cc="all"]', consentBox) || consentFocusables()[0];
      if (first) setTimeout(function () { first.focus(); }, 0);
    }
    var initialConsent = readConsent();
    if (initialConsent && initialConsent.marketing) enablePixel();
    /* Defer first paint so Competenze/hero land before the sheet (refuse/choose unchanged). */
    if (!initialConsent) {
      var consentShown = false;
      function showConsentOnce() {
        if (consentShown) return;
        consentShown = true;
        openConsent(false);
        window.removeEventListener('scroll', onConsentScroll);
      }
      function onConsentScroll() {
        if (window.scrollY > 100) showConsentOnce();
      }
      window.addEventListener('scroll', onConsentScroll, { passive: true });
      setTimeout(showConsentOnce, 4200);
    }
    consentBox.addEventListener('click', function (event) {
      var control = event.target.closest('[data-cc]');
      if (!control) return;
      var action = control.getAttribute('data-cc');
      if (action === 'choose') { openConsent(true); return; }
      var consent = { necessary: true, marketing: action === 'all' || (action === 'save' && !!(marketing && marketing.checked)), date: new Date().toISOString() };
      writeConsent(consent);
      if (consent.marketing) enablePixel();
      closeConsent();
    });
    consentBox.addEventListener('keydown', function (event) {
      if (consentBox.hidden) return;
      if (event.key === 'Escape') {
        event.preventDefault();
        closeConsent();
        return;
      }
      if (event.key !== 'Tab') return;
      var nodes = consentFocusables();
      if (!nodes.length) return;
      var first = nodes[0];
      var last = nodes[nodes.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    });
    document.addEventListener('click', function (event) {
      var opener = event.target.closest('[data-cookie-open]');
      if (!opener) return;
      event.preventDefault();
      openConsent(true);
    });
  }
})();
