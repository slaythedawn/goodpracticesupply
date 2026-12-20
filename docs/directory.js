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

  // The hub searches every list at once. The index is docs/directory-index.json,
  // written by gen/directory.py, and is fetched the first time the box is used.
  var index = null, fetching = false;
  function esc(t) {
    return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
  }
  function searchAll(box) {
    var wrap = box.closest('[data-d="allbox"]') || doc;
    var out = wrap.querySelector('[data-d="results"]'), hint = wrap.querySelector('[data-d="allhint"]');
    if (!out) return;
    var words = norm(box.value).split(' ').filter(Boolean);
    if (!words.length) { out.innerHTML = ''; if (hint) hint.textContent = hint.getAttribute('data-idle') || ''; return; }
    if (!index) {
      if (!fetching) {
        fetching = true;
        if (hint) hint.textContent = 'Searching the lists…';
        fetch('/directory-index.json').then(function (r) {
          if (!r.ok) throw new Error('Directory unavailable');
          return r.json();
        }).then(function (rows) {
          index = rows; searchAll(box);
        }).catch(function () {
          fetching = false;
          if (hint && box.value.trim()) hint.textContent = 'Search could not load. Try again or browse the lists below.';
        });
      }
      return;
    }
    var hits = [];
    index.forEach(function (row) {
      for (var i = 0; i < words.length; i++) if ((' ' + row.t).indexOf(words[i]) < 0) return;
      var name = norm(row.n), first = words[0];
      hits.push([name.indexOf(first) === 0 ? 0 : (' ' + name).indexOf(' ' + first) >= 0 ? 1 : 2, row]);
    });
    hits.sort(function (a, b) { return a[0] - b[0] || (a[1].n < b[1].n ? -1 : 1); });
    out.innerHTML = hits.slice(0, 36).map(function (h) {
      var r = h[1];
      return '<a data-d="hit" href="' + esc(r.p) + '"><b>' + esc(r.n) + '</b><span>' +
             esc(r.l) + (r.s ? ' · ' + esc(r.s) : '') + '</span></a>';
    }).join('');
    if (hint) hint.textContent = !hits.length ? 'Nothing in any list matches that. Try one word.'
      : hits.length > 36 ? 'Showing 36 of ' + hits.length + ' entries. Add a word to narrow it.'
      : hits.length + (hits.length === 1 ? ' entry' : ' entries') + ' across the lists.';
  }
  doc.addEventListener('input', function (e) {
    var el = e.target;
    if (el && el.getAttribute && el.getAttribute('data-d') === 'allq') searchAll(el);
  });

  // Record the action category only. The query, result, destination, phone
  // number and link text never become event parameters. Delegation survives
  // the page component replacing the initial markup.
  doc.addEventListener('click', function (e) {
    var el = e.target.closest && e.target.closest('a[href],button[data-d="print"]');
    if (!el) return;
    var action = '', kind = el.getAttribute('data-d'), href = el.getAttribute('href') || '';
    if (kind === 'print') action = 'print';
    else if (kind === 'hit') action = el.closest('[data-finder]') ? 'council_result' : 'list_result';
    else if (kind === 'act-q') action = 'correction';
    else if (kind === 'site-map' || (kind === 'act' && href.indexOf('https://www.google.com/maps/') === 0)) action = 'map';
    else if (el.closest('[data-i],[data-d="acts"],[data-d="prose"]')) {
      if (href.indexOf('tel:') === 0) action = 'call';
      else if (/^https?:\/\//.test(href)) action = 'source';
      else if (kind === 'act' && href.indexOf('/directory/') === 0) action = 'council_result';
    }
    if (action && window.gpTrack) window.gpTrack('directory_action', { action: action });
    if (action === 'print') window.print();
  });

  // Which council is this suburb or postcode in. The answers are in
  // docs/suburb-index.json, written by gen/directory.py from the Bureau of
  // Statistics files: c is the councils [name, state, page], s the suburbs
  // [name, state, postcodes, [[council, share], ...]] and p the postcodes. A
  // council given as a name and not a number is one these lists do not cover.
  var places = null, placesLoading = false;
  function councilHit(where, title, detail, home) {
    var share = where[1] < 97 ? 'About ' + where[1] + '% of ' + detail + ' · ' : '';
    if (typeof where[0] !== 'number') {
      return [3, '<span data-d="hit" data-off><b>' + esc(title) + '</b><span>' + esc(share) +
              esc(where[0]) + ' council, which these lists do not cover yet</span></span>'];
    }
    var c = places.c[where[0]];
    return [home && c[2].indexOf(home + '/') === 0 ? 0 : 1,
            '<a data-d="hit" href="' + esc(c[2]) + '"><b>' + esc(title) + '</b><span>' + esc(share) +
            esc(c[0]) + (/^(City|Town|Shire) of /.test(c[0]) ? ', ' : ' council, ') + esc(c[1]) + '</span></a>'];
  }
  var lookupCounted = false;
  function findCouncil(box) {
    var wrap = box.closest('[data-finder]');
    if (!wrap) return;
    var out = wrap.querySelector('[data-d="results"]'), hint = wrap.querySelector('[data-d="allhint"]');
    var raw = box.value.trim(), text = norm(raw);
    if (text.length < 2) { out.innerHTML = ''; hint.textContent = hint.getAttribute('data-idle') || ''; return; }
    if (/^\d+$/.test(text) && !/^\d{4}$/.test(raw)) {
      out.innerHTML = ''; hint.textContent = 'A postcode has four digits.'; return;
    }
    if (!places) {
      if (!placesLoading) {
        placesLoading = true;
        hint.textContent = 'Looking up councils…';
        fetch('/suburb-index.json').then(function (r) {
          if (!r.ok) throw new Error('Lookup unavailable');
          return r.json();
        }).then(function (d) {
          places = d; findCouncil(box);
        }).catch(function () {
          placesLoading = false;
          if (box.value.trim()) hint.textContent = 'The lookup could not load. Try again or browse the directory.';
        });
      }
      return;
    }
    var home = box.getAttribute('data-region') || '', hits = [], seen = 0;
    if (/^\d+$/.test(text)) {
      var parts = places.p[text] || [];
      parts.forEach(function (w) { hits.push(councilHit(w, 'Postcode ' + text, 'the postcode', home)); });
      seen = parts.length;
      hint.textContent = !seen ? 'That postcode is not in a council these lists cover.'
        : seen > 1 ? 'This postcode is shared by ' + seen + ' councils. Type your suburb to be sure.'
        : 'One council covers this postcode.';
    } else {
      places.s.forEach(function (s) {
        var name = norm(s[0]), at = name.indexOf(text);
        if (at < 0) return;
        seen++;
        var title = s[0] + ', ' + s[1] + (s[2] ? ' ' + s[2] : '');
        s[3].forEach(function (w) {
          var h = councilHit(w, title, 'the suburb', home);
          h[0] += name === text ? 0 : at === 0 ? 10 : 20;
          h.push(s[0]);
          hits.push(h);
        });
      });
      hint.textContent = !seen ? 'No suburb by that name is in a council these lists cover. Try the postcode.'
        : seen > 24 ? seen + ' suburbs match. Keep typing to narrow it.'
        : seen + (seen === 1 ? ' suburb matches.' : ' suburbs match.');
    }
    hits.sort(function (a, b) { return a[0] - b[0] || ((a[2] || '') < (b[2] || '') ? -1 : 1); });
    out.innerHTML = hits.slice(0, 30).map(function (h) { return h[1]; }).join('');
    // Counted once a page, when analytics is on, and only that a lookup found a
    // council. What was typed is never sent.
    if (!lookupCounted && window.gpTrack && out.querySelector('a[data-d="hit"]')) {
      lookupCounted = true;
      window.gpTrack('council_lookup', { by: /^\d+$/.test(text) ? 'postcode' : 'suburb' });
    }
  }
  doc.addEventListener('input', function (e) {
    var el = e.target;
    if (el && el.getAttribute && el.getAttribute('data-d') === 'subq') findCouncil(el);
  });

  // The long outlet lists are read by town, so one box narrows them to a town.
  function filterList(box) {
    var want = norm(box.value), shown = 0;
    var root = box.closest('section') || doc;
    all('[data-d="sites"]', root).forEach(function (block) {
      var any = false;
      all('li', block).forEach(function (li) {
        if (!li._t) li._t = ' ' + norm(li.textContent) + ' ';
        var hit = !want || li._t.indexOf(want) > -1;
        li.hidden = !hit;
        if (hit) { any = true; shown++; }
      });
      block.hidden = !any;
    });
    var hint = root.querySelector('[data-listhint]');
    if (hint) {
      hint.textContent = !want ? hint.getAttribute('data-idle')
        : shown ? shown + (shown === 1 ? ' outlet matches.' : ' outlets match.')
        : 'Nothing on this list matches. Try the suburb next door.';
    }
  }
  doc.addEventListener('input', function (e) {
    var el = e.target;
    if (el && el.getAttribute && el.getAttribute('data-d') === 'listq') filterList(el);
  });

  // A link to one entry opens it.
  function openTarget(scroll) {
    var id = decodeURIComponent((location.hash || '').slice(1));
    if (!id) return;
    var el = doc.getElementById(id);
    if (!el) return;
    var box = el.querySelector('details[data-d="more"]');
    if (box) box.open = true;
    // Arriving from the hub search, the page has not always settled when the
    // browser jumps to the entry. If the reader has not scrolled, take them there.
    if (scroll === true && window.scrollY < 40) el.scrollIntoView({ block: 'start' });
  }
  // The page component takes over the markup a moment after load and closes
  // anything opened before it did, so the target is opened again once it has.
  window.addEventListener('hashchange', openTarget);
  window.addEventListener('load', function () {
    openTarget();
    setTimeout(function () { openTarget(true); }, 500);
    setTimeout(openTarget, 1500);
  });
})();
