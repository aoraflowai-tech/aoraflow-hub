(function () {
  var KEY = 'aoraflow_utm';
  var FIELDS = ['utm_source', 'utm_medium', 'utm_campaign', 'utm_content', 'utm_term', 'ref'];

  function read() {
    var p = new URLSearchParams(window.location.search);
    var out = {};
    FIELDS.forEach(function (k) {
      var v = p.get(k);
      if (v) { out[k] = v; }
    });
    if (Object.keys(out).length) { out.landing = window.location.pathname; }
    return out;
  }

  function store(current) {
    try {
      if (Object.keys(current).length) {
        var first = JSON.parse(localStorage.getItem(KEY + '_first') || 'null');
        if (!first || !Object.keys(first).length) {
          localStorage.setItem(KEY + '_first', JSON.stringify(current));
        }
        localStorage.setItem(KEY + '_latest', JSON.stringify(current));
      }
    } catch (e) { /* storage unavailable */ }
  }

  function load(key) {
    try { return JSON.parse(localStorage.getItem(key) || '{}'); } catch (e) { return {}; }
  }

  var current = read();
  store(current);

  window.AoraFlowTrack = {
    firstTouch: function () { return load(KEY + '_first'); },
    latestTouch: function () { return load(KEY + '_latest'); }
  };

  document.addEventListener('DOMContentLoaded', function () {
    if (window.posthog && Object.keys(current).length) {
      try { window.posthog.capture('utm_touch', current); } catch (e) { /* analytics down */ }
    }
    var form = document.getElementById('newsletter-form');
    if (form) {
      form.addEventListener('submit', function () {
        var emailInput = form.querySelector('[name="email"]');
        var email = emailInput ? emailInput.value : '';
        var attribution = 'Attribution: ' + JSON.stringify(window.AoraFlowTrack.firstTouch());
        var action = form.getAttribute('action') || '';
        if (action.indexOf('mailto:') === 0) {
          var sep = action.indexOf('?') === -1 ? '?' : '&';
          form.setAttribute('action', action + sep + 'body=' + encodeURIComponent(email + '\n\n' + attribution));
        }
      });
    }
  });

  // Capture every click on tagged CTAs (buttons and links with data-attr)
  document.addEventListener('click', function (e) {
    var el = e.target;
    var link = null;
    while (el && el !== document) {
      if (el.getAttribute && el.getAttribute('data-attr')) { link = el; break; }
      el = el.parentNode;
    }
    if (link && window.posthog) {
      try {
        window.posthog.capture('cta_click', {
          attr: link.getAttribute('data-attr'),
          href: link.getAttribute('href'),
          page: window.location.pathname
        });
      } catch (err) { /* analytics down */ }
    }
  }, true);
})();