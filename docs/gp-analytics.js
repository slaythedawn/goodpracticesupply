// One script for all pages. Preview and local builds never start Google Analytics.
(function () {
  'use strict';
  const {host, measurement} = document.currentScript.dataset;
  if (location.hostname !== host || !measurement || window.gpTrack) return;

  const path = location.pathname.replace(/\.html$/, '');
  const area = path === '/' ? 'home'
    : path === '/gauge-finder' ? 'finder'
    : /^\/learn(\/|$)/.test(path) ? 'guide'
    : /^\/directory(\/|$)/.test(path) ? 'directory'
    : /^\/for\//.test(path) ? 'checklist'
    : /^\/tools\//.test(path) ? 'tool'
    : /^\/shop\/[^/]+\/[^/]+$/.test(path) ? 'product'
    : /^\/shop(\/|$)/.test(path) ? 'catalogue' : 'other';

  // Use the page's own canonical, never the query string, a search, a
  // selected variant, a hash or a previous page's query string.
  const canonical = document.querySelector('link[rel="canonical"]');
  let referrer = '';
  try { referrer = new URL(document.referrer).origin; } catch (_) { /* Direct visit. */ }
  window.dataLayer = window.dataLayer || [];
  function gtag() { window.dataLayer.push(arguments); }
  window.gtag = gtag;
  gtag('js', new Date());
  gtag('config', measurement, {
    page_location: location.origin + (canonical ? canonical.pathname : '/'),
    page_referrer: referrer
  });

  // Never relay the caller's object. Only these fixed action names and
  // labels may enter the event queue. No postcode, email, URL or answers.
  const actions = {
    directory_action: ['call','source','map','council_result','list_result','correction','print'],
    chart_action: ['colour','gauge','reset','share','filter'],
    catalogue_click: ['range','category','product']
  };
  window.gpTrack = function (name, data = {}) {
    const fields = {page_area: area};
    if (Object.prototype.hasOwnProperty.call(actions, name)) {
      if (!actions[name].includes(data.action)) return;
      fields.action = data.action;
    } else if (name === 'council_lookup') {
      if (!['postcode','suburb'].includes(data.by)) return;
      fields.by = data.by;
    } else if (!['sign_up','product_interest','gauge_finder_complete','product_alert_jump'].includes(name)) {
      return;
    }
    gtag('event', name, fields);
  };

  // Delegation survives the component replacing the page body. Only
  // contextual links count, excluding global navigation and footer links.
  document.addEventListener('click', function (e) {
    if (e.defaultPrevented || !e.target.closest) return;
    const link = e.target.closest('main a[href]');
    if (!link || link.origin !== location.origin) return;
    const dest = link.pathname.replace(/\.html$/, '');
    if (dest === path && area === 'product' && link.hash === '#product-alert') {
      window.gpTrack('product_alert_jump');
    } else if (/^\/shop(\/|$)/.test(dest) && dest !== path) {
      const depth = dest.split('/').filter(Boolean).length;
      window.gpTrack('catalogue_click', {
        action: depth === 1 ? 'range' : depth === 2 ? 'category' : 'product'
      });
    }
  });

  const tag = document.createElement('script');
  tag.async = true;
  tag.src = 'https://www.googletagmanager.com/gtag/js?id=' + measurement;
  document.head.appendChild(tag);
})();
