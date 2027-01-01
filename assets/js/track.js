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

// --- Games tracking (AQOOL Games integration) ---
// Pages declare data-game="<key>" to enable game analytics. Auto-fires game_visit
// on page load; data-game-action="play|outbound" buttons fire the matching event.
(function () {
  var GAMES = {
    'aqool-daily-word': {
      id: 'k1954l1f65wmqe3ohvj5c4j2x3f41p6h',
      title: 'AQOOL Daily Word (عقول)',
      provider: 'GameMonetize'
    }
  };

  function gameMeta() {
    var el = document.querySelector('[data-game]');
    if (!el) { return null; }
    var key = el.getAttribute('data-game');
    var known = GAMES[key] || { id: key, title: key, provider: 'unknown' };
    return {
      game_key: key,
      game_id: known.id,
      game_title: known.title,
      game_provider: known.provider,
      page: window.location.pathname
    };
  }

  function captureGame(event, extra) {
    if (!window.posthog) { return; }
    var meta = gameMeta();
    if (!meta) { return; }
    try {
      var props = {};
      var k;
      for (k in meta) { props[k] = meta[k]; }
      var extraProps = extra || {};
      for (k in extraProps) { props[k] = extraProps[k]; }
      window.posthog.capture(event, props);
    } catch (err) { /* analytics down */ }
  }

  window.AoraFlowTrack = window.AoraFlowTrack || {};
  window.AoraFlowTrack.game = {
    visit: function () { captureGame('game_visit'); },
    play: function () { captureGame('game_play_click'); },
    outbound: function (target) { captureGame('game_session_outbound', { target: target || 'unknown' }); }
  };

  document.addEventListener('DOMContentLoaded', function () {
    if (gameMeta()) {
      window.AoraFlowTrack.game.visit();
    }
  });

  // Delegate clicks on data-game-action buttons (play / outbound)
  document.addEventListener('click', function (e) {
    var el = e.target;
    while (el && el !== document) {
      if (el.hasAttribute && el.hasAttribute('data-game-action')) {
        var action = el.getAttribute('data-game-action');
        if (action === 'play') {
          window.AoraFlowTrack.game.play();
        } else if (action === 'outbound') {
          window.AoraFlowTrack.game.outbound(el.getAttribute('data-game-target') || 'unknown');
        }
        break;
      }
      el = el.parentNode;
    }
  }, true);
})();

// --- Test-mode separation (analytics honesty rule) ---
// Sessions opened with ?test=1 or ?posthog_test=1 are TEST sessions. A persistent
// test_mode super property is registered so EVERY event fired in that session
// (utm_touch, cta_click, newsletter attribution, game_*) carries test_mode=true
// and is excluded from real-traffic dashboards. Sessions without the parameter
// are never tagged. Backward compatible: no event shape changes.
(function () {
  var isTest = false;
  try {
    var q = new URLSearchParams(window.location.search);
    if (q.get('test') === '1' || q.get('posthog_test') === '1') {
      localStorage.setItem('aoraflow_test_mode', '1');
    }
    isTest = localStorage.getItem('aoraflow_test_mode') === '1';
  } catch (e) { /* storage unavailable */ }
  if (window.posthog && isTest) {
    try { window.posthog.register({ test_mode: true }); } catch (e) { /* analytics down */ }
  }
  window.AoraFlowTrack = window.AoraFlowTrack || {};
  window.AoraFlowTrack.isTestSession = isTest;
})();
