/* The Last Shelter — 汉化改版页面逻辑 */
(function () {
  'use strict';

  /* ---------- Ruffle ---------- */
  var host = document.getElementById('player-host');
  var loader = document.getElementById('loader');
  var player = null;

  window.RufflePlayer = window.RufflePlayer || {};
  window.RufflePlayer.config = {
    autoplay: 'on',
    unmuteOverlay: 'hidden',
    letterbox: 'on',
    scale: 'showAll',
    splashScreen: false,
    contextMenu: 'off',
    allowScriptAccess: true,
    quality: 'high',
    warnOnUnsupportedContent: false,
    logLevel: 'error'
  };

  function hideLoader() {
    if (loader) {
      loader.classList.add('done');
      setTimeout(function () { loader.style.display = 'none'; }, 550);
    }
  }

  function fitPlayer() {
    if (!player || !host) return;
    var w = host.clientWidth;
    var h = host.clientHeight;
    if (!w || !h) return;
    var s = Math.min(w / 800, h / 600);
    player.style.transform = 'scale(' + s + ')';
    player.style.left = Math.max(0, (w - 800 * s) / 2) + 'px';
    player.style.top = Math.max(0, (h - 600 * s) / 2) + 'px';
  }

  function bootGame() {
    if (!window.RufflePlayer || !window.RufflePlayer.newest) {
      loader.querySelector('.loader-text').textContent = 'Ruffle 加载失败，请刷新页面重试。';
      return;
    }
    var ruffle = window.RufflePlayer.newest();
    player = ruffle.createPlayer();
    player.id = 'ruffle-player';
    host.appendChild(player);
    try {
      var result = player.ruffle().load('game.swf');
      if (result && typeof result.then === 'function') {
        result.then(hideLoader).catch(function () {
          loader.querySelector('.loader-text').textContent = '游戏加载失败，请确认 game.swf 存在。';
        });
      }
    } catch (e) {
      loader.querySelector('.loader-text').textContent = '游戏加载失败：' + e.message;
    }
    fitPlayer();
    if (window.ResizeObserver) {
      new ResizeObserver(fitPlayer).observe(host);
    } else {
      window.addEventListener('resize', fitPlayer);
    }
    setTimeout(hideLoader, 7000);
  }

  /* ---------- 图鉴 ---------- */
  var codex = document.getElementById('codex');
  var tabButtons = Array.prototype.slice.call(document.querySelectorAll('.tab'));
  var panes = {
    turrets: document.getElementById('pane-turrets'),
    enemies: document.getElementById('pane-enemies'),
    about: document.getElementById('pane-about')
  };

  var ASSET_VER = '?v=3';
  function asset(u) { return u + ASSET_VER; }

  function fmt(n) {
    if (n === null || n === undefined) return '—';
    if (typeof n === 'number') {
      return Number.isInteger(n) ? String(n) : n.toFixed(1);
    }
    return String(n);
  }

  function statBox(k, v, cls, unit) {
    return '<div class="stat"><span class="k">' + k + '</span><span class="v ' + (cls || '') + '">' +
      fmt(v) + (unit ? '<small>' + unit + '</small>' : '') + '</span></div>';
  }

  function renderTurret(t) {
    var card = document.createElement('article');
    card.className = 'card turret-card';
    var head = document.createElement('div');
    head.className = 'turret-head';
    head.innerHTML =
      '<img alt="' + t.name + '" src="' + asset(t.levels[0].image) + '">' +
      '<div class="turret-title"><h3>' + t.name + '</h3><div class="en">' + t.en + '</div>' +
      '<span class="tag' + (t.support ? ' support' : '') + '">' + t.tag + '</span>' +
      '<div class="unlock">' + t.unlock + '</div></div>';
    card.appendChild(head);
    // Preload every level image so switching levels is instant (no stale frame).
    t.levels.forEach(function (lv) { var im = new Image(); im.src = asset(lv.image); });

    var desc = document.createElement('p');
    desc.className = 'desc';
    desc.textContent = t.desc;
    card.appendChild(desc);

    var tabs = document.createElement('div');
    tabs.className = 'level-tabs';
    var stats = document.createElement('div');
    stats.className = 'stat-grid';
    var meter = document.createElement('div');
    meter.className = 'meter';
    meter.innerHTML = '<i></i>';

    function applyLevel(idx) {
      var lv = t.levels[idx];
      var headImg = head.querySelector('img');
      headImg.src = asset(lv.image);
      tabs.querySelectorAll('.lv-btn').forEach(function (b, i) {
        b.classList.toggle('active', i === idx);
      });
      var html = '';
      if (t.support) {
        html += statBox('生命', lv.hp, '');
        html += statBox('单次产出', '+' + lv.income, 'green');
        html += statBox('产出周期', 5, '', '秒');
        html += statBox('建造造价', lv.cost, 'gold');
        html += statBox('升级造价', lv.upgrade, 'gold');
        meter.style.display = 'none';
      } else {
        var dps = lv.dmg / lv.interval;
        html += statBox('生命', lv.hp, '');
        html += statBox('攻击力', lv.dmg, 'gold');
        html += statBox('攻击间隔', lv.interval, '', '秒');
        html += statBox('射程', lv.range, 'cyan');
        html += statBox('DPS', Math.round(dps), 'green');
        html += statBox('建造造价', lv.cost, 'gold');
        html += statBox('升级造价', lv.upgrade, 'gold');
        html += statBox('等级', 'Lv.' + lv.lv, '');
        meter.style.display = '';
        meter.querySelector('i').style.width = Math.max(10, Math.min(100, lv.range / 2)) + '%';
      }
      stats.innerHTML = html;
    }

    t.levels.forEach(function (lv, i) {
      var b = document.createElement('button');
      b.className = 'lv-btn' + (i === 0 ? ' active' : '');
      b.textContent = 'Lv.' + lv.lv;
      b.addEventListener('click', function () { applyLevel(i); });
      tabs.appendChild(b);
    });

    card.appendChild(tabs);
    card.appendChild(stats);
    card.appendChild(meter);
    applyLevel(0);
    return card;
  }

  function renderEnemy(e) {
    var card = document.createElement('article');
    card.className = 'card enemy-card';

    var dps = e.dmg / e.interval;
    var dots = '';
    for (var i = 0; i < 5; i++) {
      dots += '<i class="' + (i < e.threat ? 'on' : '') + '"></i>';
    }

    card.innerHTML =
      '<img alt="' + e.name + '" src="' + asset(e.image) + '">' +
      '<h3>' + e.name + '</h3>' +
      '<div class="en">' + e.en + '</div>' +
      '<div class="chips">' +
        '<span class="chip hp">生命<b>' + e.hp + '</b></span>' +
        '<span class="chip spd">速度<b>' + e.speed + '</b></span>' +
        '<span class="chip atk">攻击<b>' + e.dmg + '</b></span>' +
        '<span class="chip">间隔<b>' + e.interval + 's</b></span>' +
      '</div>' +
      '<div class="threat">威胁度 ' + dots + '</div>' +
      '<p class="desc">' + e.desc + '<br><span style="color:#6f8ba0">理论 DPS：' + Math.round(dps) + '</span></p>';
    return card;
  }

  function buildCodex() {
    var data = window.CODEX_DATA;
    if (!data) return;
    data.enemies.forEach(function (e) { var im = new Image(); im.src = asset(e.image); });
    var tg = document.getElementById('turret-grid');
    var eg = document.getElementById('enemy-grid');
    data.turrets.forEach(function (t) { tg.appendChild(renderTurret(t)); });
    data.enemies.forEach(function (e) { eg.appendChild(renderEnemy(e)); });
  }

  function setTab(name) {
    tabButtons.forEach(function (b) {
      b.classList.toggle('active', b.dataset.tab === name);
    });
    Object.keys(panes).forEach(function (k) {
      panes[k].classList.toggle('active', k === name);
    });
    var body = document.querySelector('.codex-body');
    if (body) body.scrollTop = 0;
  }

  var gamePausedByCodex = false;

  function pauseGame() {
    // Defer: when opened from inside the SWF (ExternalInterface), Ruffle resumes
    // playback after the click event finishes, so suspend on the next tick.
    setTimeout(function () {
      if (codex.hidden) return;
      try {
        var api = player && player.ruffle && player.ruffle();
        if (api && typeof api.suspend === 'function') {
          api.suspend();
          gamePausedByCodex = true;
        }
      } catch (e) { /* ignore */ }
    }, 80);
  }

  function resumeGame() {
    if (!gamePausedByCodex) return;
    try {
      var api = player && player.ruffle && player.ruffle();
      if (api && typeof api.resume === 'function') api.resume();
    } catch (e) { /* ignore */ }
    gamePausedByCodex = false;
  }

  function openCodex(tab) {
    codex.hidden = false;
    document.body.classList.add('codex-open');
    setTab(tab || 'turrets');
    pauseGame();
    var btn = codex.querySelector('.close-btn');
    if (btn) btn.focus();
  }

  function closeCodex() {
    codex.hidden = true;
    document.body.classList.remove('codex-open');
    resumeGame();
  }

  /* ---------- events ---------- */
  var codexBtn = document.getElementById('btn-codex');
  if (codexBtn) codexBtn.addEventListener('click', function () { openCodex('turrets'); });
  document.getElementById('btn-about').addEventListener('click', function () { openCodex('about'); });
  document.getElementById('btn-full').addEventListener('click', function () {
    if (!document.fullscreenElement) {
      (document.documentElement.requestFullscreen || function () {}).call(document.documentElement);
    } else {
      document.exitFullscreen();
    }
  });

  tabButtons.forEach(function (b) {
    b.addEventListener('click', function () { setTab(b.dataset.tab); });
  });

  Array.prototype.forEach.call(codex.querySelectorAll('[data-close]'), function (el) {
    el.addEventListener('click', closeCodex);
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape' && !codex.hidden) {
      closeCodex();
      return;
    }
    if ((e.key === 'c' || e.key === 'C') && !e.ctrlKey && !e.metaKey && !e.altKey) {
      if (/^(INPUT|TEXTAREA|SELECT)$/.test(document.activeElement.tagName)) return;
      if (codex.hidden) openCodex('turrets'); else closeCodex();
      e.preventDefault();
    }
  });

  /* ---------- bridge for the in-game codex button ---------- */
  window.openCodex = function () { openCodex('turrets'); };

  /* ---------- init ---------- */
  buildCodex();
  bootGame();
})();
