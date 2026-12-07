// Search and filters for the directory pages. Plain DOM, outside the page
// component, for the same reason as search.js: every page here is a hydrated
// component and this should not have to live in all of them.
//
// Every entry is in the HTML and visible without this file. All this does is
// hide the ones that do not match. What is hidden is written as one stylesheet
// in the head, never as attributes on the entries, so a re-render of the page
// component cannot undo it and cannot be confused by it.
//
// The markup is written by gen/dirui.py:
//   [data-i]            an entry. data-f-<facet>="a|b" says which chips it answers to.
//   [data-s]            a section of entries. [data-nav] is its link in the side list.
//   [data-d="chip"]     a filter. data-facet, data-value, and data-c to style it.
//   [data-d="q"]        the search box.
//   [data-d="count"]    "12 of 56 services". data-noun carries the word.
(function () {
  'use strict';
  var doc = document;
  doc.documentElement.setAttribute('data-dir-js', '1');

  var q = '', picked = {}, sheet = null, cache = {};

  function all(sel, root) { return Array.prototype.slice.call((root || doc).querySelectorAll(sel)); }
  function norm(s) {
    return (s || '').toLowerCase().replace(/[‘’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim();
  }
  function textOf(el) {
    var k = el.getAttribute('data-i');
    if (!(k in cache)) cache[k] = ' ' + norm(el.textContent) + ' ';
    return cache[k];
  }
  function facetsOn() {
    return Object.keys(picked).filter(function (k) { return picked[k].length; });
  }

  function apply() {
    var words = norm(q).split(' ').filter(Boolean);
    var facets = facetsOn();
    var active = words.length > 0 || facets.length > 0;
    var css = [], hidden = [], shown = 0, total = 0, perSection = {};

    all('[data-i]').forEach(function (el) {
      total++;
      var ok = true, i;
      if (words.length) {
        var t = textOf(el);
        for (i = 0; i < words.length; i++) if (t.indexOf(words[i]) < 0) { ok = false; break; }
      }
      for (i = 0; ok && i < facets.length; i++) {
        var have = (el.getAttribute('data-f-' + facets[i]) || '').split('|');
        ok = picked[facets[i]].some(function (v) { return have.indexOf(v) >= 0; });
      }
      var sec = el.closest('[data-s]');
      var key = sec ? sec.getAttribute('data-s') : '';
      if (ok) { shown++; perSection[key] = (perSection[key] || 0) + 1; }
      else hidden.push('[data-i="' + el.getAttribute('data-i') + '"]');
    });
    if (hidden.length) css.push(hidden.join(',') + '{display:none!important}');

    all('[data-s]').forEach(function (sec) {
      var key = sec.getAttribute('data-s');
      var had = +sec.getAttribute('data-n') || 0;
      var now = perSection[key] || 0;
      if (had && !now) css.push('[data-s="' + key + '"],[data-nav="' + key + '"]{display:none!important}');
      var label = had && now !== had ? now + ' of ' + had : String(had);
      var n = sec.querySelector('[data-d="sec-n"]');
      if (n && n.textContent !== label) n.textContent = label;
      var link = doc.querySelector('[data-nav="' + key + '"] span');
      if (link && link.textContent !== label) link.textContent = label;
    });

    all('[data-d="chip"]').forEach(function (chip) {
      var on = (picked[chip.getAttribute('data-facet')] || []).indexOf(chip.getAttribute('data-value')) >= 0;
      chip.setAttribute('aria-pressed', on ? 'true' : 'false');
      if (on) css.push('[data-c="' + chip.getAttribute('data-c') + '"]{background:#0E0E0E!important;' +
                       'border-color:#0E0E0E!important;color:#FAFAFA!important}');
    });

    if (active) css.push('[data-d="clear"]{display:inline!important}');
    if (active && !shown) css.push('[data-d="empty"]{display:block!important}');

    all('[data-d="count"]').forEach(function (el) {
      var noun = el.getAttribute('data-noun') || 'entries';
      var label = active ? shown + ' of ' + total + ' ' + noun : total + ' ' + noun;
      if (el.textContent !== label) el.textContent = label;
    });

    if (!sheet) {
      sheet = doc.createElement('style');
      sheet.id = 'dir-state';
      doc.head.appendChild(sheet);
    }
    sheet.textContent = css.join('\n');
  }

  function reset() {
    q = ''; picked = {};
    all('[data-d="q"]').forEach(function (el) { el.value = ''; });
    apply();
  }

  doc.addEventListener('input', function (e) {
    var el = e.target;
    if (el && el.getAttribute && el.getAttribute('data-d') === 'q') { q = el.value; apply(); }
  });
  doc.addEventListener('keydown', function (e) {
    var el = e.target;
    if (e.key === 'Escape' && el && el.getAttribute && el.getAttribute('data-d') === 'q' && el.value) {
      el.value = ''; q = ''; apply();
    }
  });
  doc.addEventListener('click', function (e) {
    var el = e.target.closest ? e.target.closest('[data-d="chip"],[data-d="clear"],[data-d="expand"]') : null;
    if (!el) return;
    var kind = el.getAttribute('data-d');
    if (kind === 'clear') { reset(); return; }
    if (kind === 'expand') {
      var boxes = all('details[data-d="more"]');
      var open = boxes.some(function (d) { return !d.open; });
      boxes.forEach(function (d) { d.open = open; });
      el.textContent = open ? 'Close all' : 'Open all';
      return;
    }
    var f = el.getAttribute('data-facet'), v = el.getAttribute('data-value');
    var list = picked[f] || (picked[f] = []);
    var at = list.indexOf(v);
    if (at >= 0) list.splice(at, 1); else list.push(v);
    apply();
  });

  // A link to one entry opens it.
  function openTarget() {
    var id = decodeURIComponent((location.hash || '').slice(1));
    if (!id) return;
    var el = doc.getElementById(id);
    if (!el) return;
    var box = el.querySelector('details[data-d="more"]');
    if (box) box.open = true;
  }
  // The page component takes over the markup a moment after load and closes
  // anything opened before it did, so the target is opened again once it has.
  window.addEventListener('hashchange', openTarget);
  window.addEventListener('load', function () {
    openTarget();
    setTimeout(openTarget, 500);
    setTimeout(openTarget, 1500);
  });
})();
