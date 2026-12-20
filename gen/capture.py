"""The email sign-up block, and the promise printed next to it.

Every page the daily loop publishes carries one of these. The point is a list of
people who might buy something, built while the catalogue is still being put
together, so that the day it opens there is somebody to tell.

Two design decisions worth defending.

It is one field. Asking what somebody does, or which practice they are at, costs
conversions and buys data we would not use. The address is the whole ask.

The promise beside it is a promise, a commitment rather than copy: what arrives, roughly how often,
one click to stop, and the address is not sold or handed on. Nothing here says
the emails will contain health advice, because they will not.

Self contained on purpose. Guides are static pages rather than streaming
components, so this is plain HTML with one small script rather than another hole
for renderVals to fill. Two blocks on one page share the one script.
"""

import html

E = html.escape

MONO = "font-family:'IBM Plex Mono',monospace;font-weight:500"
WRAP = 'max-width:1440px;margin:0 auto;padding:clamp(48px,7vw,96px) clamp(20px,5vw,72px)'

# What the block says it will send. Kept here rather than per page so there is
# one sentence to change if the answer ever changes.
PROMISE = ('Restock notices and new guides. Two or three emails a month at most, '
           'one click to stop, and we do not sell or share the address.')

FIELD = ('width:100%;padding:13px 15px;border:1px solid #C4C4C2;border-radius:12px;'
         "font-family:'Archivo',sans-serif;font-size:16px;background:#FFF;color:#0E0E0E")

BUTTON = ('padding:13px 26px;border:0;border-radius:12px;background:#1C4034;color:#FAFAFA;'
          "font-family:'Archivo',sans-serif;font-weight:600;font-size:16px;cursor:pointer;"
          'white-space:nowrap')

SCRIPT = """
    <script>
    (function () {
      // One listener on the document, not one on each form. Every page here is
      // taken over by its page component a moment after it loads, and that
      // replaces the form. A listener put on the form itself was lost when it
      // did: the button then submitted the form the browser's own way, the page
      // reloaded with the address in its URL, and nothing reached the list.
      // That was the case on every page from the day this was written until
      // 7 December 2026.
      if (window.__gpSubscribe) return;
      window.__gpSubscribe = true;
      document.addEventListener('submit', function (ev) {
        var form = ev.target && ev.target.closest ? ev.target.closest('[data-gp-subscribe]') : null;
        if (!form) return;
        ev.preventDefault();
        var status = form.querySelector('[data-gp-status]');
        var button = form.querySelector('button');
        if (button.disabled) return;
        function say(msg, ok) {
          status.textContent = msg;
          status.style.color = ok ? '#1C4034' : '#8A2B22';
        }
        var email = form.querySelector('[name=email]').value.trim();
        if (!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)) {
          say('That does not look like an email address.', false);
          return;
        }
        if (location.hostname.endsWith('.vercel.app')) {
          say('Preview only. No address was saved.', false);
          return;
        }
        var trap = form.querySelector('[name=website]').value;
        button.disabled = true;
        say('Just a moment.', true);
        fetch('/api/subscribe', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            email: email,
            source: form.getAttribute('data-gp-source') || location.pathname,
            interest: form.getAttribute('data-gp-interest') || 'general',
            option: form.getAttribute('data-gp-option') || '',
            pack: form.getAttribute('data-gp-pack') || '',
            website: trap
          })
        }).then(function (r) {
          return r.json().then(function (d) {
            if (!r.ok || !d || d.ok !== true) return { ok: false, message: d && d.message };
            return { ok: true };
          });
        }).then(function (d) {
          if (d && d.ok) {
            form.querySelector('[name=email]').value = '';
            say(form.getAttribute('data-gp-done') || 'You are on the list. Thanks.', true);
            // A filled trap gets a friendly response but saves nothing.
            if (!trap.trim() && window.gpTrack) {
              try {
                window.gpTrack(form.hasAttribute('data-gp-product') ? 'product_interest' : 'sign_up');
              } catch (_) { /* A collector failure must not undo a real success. */ }
            }
          } else {
            say((d && d.message) || 'Something went wrong. Try again in a minute.', false);
          }
          button.disabled = false;
        }).catch(function () {
          say('We could not reach the server. Check your connection and try again.', false);
          button.disabled = false;
        });
      });
    })();
    </script>
"""


def block(source, interest='general', heading='Know when it lands',
          lead='We are still building the range. Leave an address and we will tell you '
               'what has come in, without making a project of it.',
          bg='background:#EDEDEB;'):
    """One sign-up section.

    `source` records which page the address came from and `interest` what that
    page was about. Both are written to the contact, so a list built over months
    can still be told apart later.
    """
    o = []
    a = o.append
    a('    <section style="%sborder-bottom:1px solid #E3E3E1">\n      <div style="%s">\n'
      % (bg, WRAP))
    a('        <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));'
      'gap:clamp(24px,4vw,56px);align-items:start">\n')
    a('          <div>\n')
    a('            <div style="%s;font-size:11px;letter-spacing:.16em;text-transform:uppercase;'
      'color:#1C4034;margin-bottom:12px">Stay in the loop</div>\n' % MONO)
    a("            <h2 style=\"font-family:'Archivo',sans-serif;font-weight:600;"
      'font-size:clamp(22px,2.4vw,30px);letter-spacing:-.025em;line-height:1.1;'
      'margin:0 0 12px">%s</h2>\n' % E(heading))
    a('            <p style="margin:0;font-size:16px;line-height:1.55;color:#3A3A38;'
      'max-width:46ch">%s</p>\n' % E(lead))
    a('          </div>\n')
    a('          <div>\n')
    a('            <form data-gp-subscribe method="post" action="/api/subscribe" data-gp-source="%s" data-gp-interest="%s" novalidate '
      'style="display:flex;flex-wrap:wrap;gap:10px">\n' % (E(source), E(interest)))
    a('              <label for="gp-sub-email" style="position:absolute;width:1px;height:1px;'
      'overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">Email address</label>\n')
    a('              <input id="gp-sub-email" name="email" type="email" inputmode="email" '
      'autocomplete="email" placeholder="you@example.com.au" '
      'style="%s;flex:1 1 240px">\n' % FIELD)
    a('              <input name="website" type="text" tabindex="-1" autocomplete="off" '
      'aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">\n')
    a('              <button type="submit" style="%s">Keep me posted</button>\n' % BUTTON)
    a('              <p data-gp-status role="status" aria-live="polite" '
      'style="flex:1 1 100%;margin:2px 0 0;font-size:14.5px;line-height:1.5;'
      'min-height:1.4em;color:#1C4034"></p>\n')
    a('            </form>\n')
    a('            <p style="margin:14px 0 0;font-size:13.5px;line-height:1.55;color:#59595A;'
      'max-width:44ch">%s</p>\n' % E(PROMISE))
    a('          </div>\n')
    a('        </div>\n      </div>\n    </section>\n')
    a(SCRIPT)
    a('\n')
    return ''.join(o)


PRE_FIELD = ('width:100%;padding:13px 15px;border:1px solid #C4C4C2;border-radius:1000px;'
             "font-family:'Archivo',sans-serif;font-size:16px;background:#FFF;color:#0E0E0E")

PRE_BUTTON = ('border:0;border-radius:1000px;background:#0E0E0E;color:#FAFAFA;'
              "font-family:'Archivo',sans-serif;font-size:16px;font-weight:600;"
              'padding:17px 30px;cursor:pointer;white-space:nowrap')


def interest(product, path, sourcing):
    """The sign-up on a product page while no price is shown.

    Two wordings, because the products are in two states and one sentence cannot
    be true of both. A product we have gone to a manufacturer for takes an
    address to be told when it can be ordered. A product we have not takes one
    to be told if we decide to stock it. Neither takes money or names a date.

    The option and the pack the visitor has selected travel with the address, as
    attributes the page component keeps current, so the list reads as demand per
    size and not only per product.
    """
    if sourcing:
        label, done = 'Tell me when it is in', 'Done. We will email you when it can be ordered.'
        note = ('No payment and no date promised. This is in the range we are '
                'sourcing first. Leave an address and we email you when it can be '
                'ordered, with the price and the pack sizes.')
    else:
        label, done = 'Tell me if you stock this', 'Done. We will email you if we decide to stock it.'
        note = ('This is not in the range we are sourcing first. Leave an address '
                'and we email you if we decide to stock it. Requests are one of '
                'the things we look at when deciding what to add.')
    o = []
    a = o.append
    a('            <form data-gp-subscribe method="post" action="/api/subscribe" data-gp-product data-gp-source="%s" '
      'data-gp-interest="%s" data-gp-option="{{ optLabel }}" '
      'data-gp-pack="{{ packLabel }}" data-gp-done="%s" '
      'novalidate style="display:flex;flex-wrap:wrap;gap:10px">\n'
      % (E(path), E(product.lower()), E(done)))
    a('              <label for="gp-pre-email" style="position:absolute;width:1px;height:1px;'
      'overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">'
      'Email address</label>\n')
    a('              <input id="gp-pre-email" name="email" type="email" inputmode="email" '
      'autocomplete="email" placeholder="you@example.com.au" '
      'style="%s;flex:1 1 220px">\n' % PRE_FIELD)
    a('              <input name="website" type="text" tabindex="-1" autocomplete="off" '
      'aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">\n')
    a('              <button type="submit" style="%s">%s</button>\n' % (PRE_BUTTON, label))
    a('              <p data-gp-status role="status" aria-live="polite" '
      'style="flex:1 1 100%%;margin:2px 0 0;font-size:14.5px;line-height:1.5;'
      'min-height:1.4em;color:#1C4034"></p>\n')
    a('            </form>\n')
    a('            <div style="%s;font-size:11.5px;color:#59595A;margin-top:14px;'
      'line-height:1.7">%s</div>\n' % (MONO, E(note)))
    a(SCRIPT)
    a('\n')
    return ''.join(o)


def preorder(product, path):
    """The pre-order control on a product page.

    This replaces a disabled button that said "Coming soon", which was honest and
    did nothing. A pre-order that took payment would not be honest, because the
    price is indicative and no date has been promised. So the control takes an
    email address against this one product and says exactly that.

    The form is the button. An enabled button that reveals a form underneath is
    two states and a transition to get wrong, and this needs no cleverness: one
    field, one submit, the product name travelling with it so the list can be
    read later as demand per item rather than as a pile of addresses.
    """
    o = []
    a = o.append
    a('            <form data-gp-subscribe method="post" action="/api/subscribe" data-gp-source="%s" data-gp-interest="%s" '
      'novalidate style="display:flex;flex-wrap:wrap;gap:10px">\n'
      % (E(path), E(product.lower())))
    a('              <label for="gp-pre-email" style="position:absolute;width:1px;height:1px;'
      'overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap">'
      'Email address for pre-order</label>\n')
    a('              <input id="gp-pre-email" name="email" type="email" inputmode="email" '
      'autocomplete="email" placeholder="you@example.com.au" '
      'style="%s;flex:1 1 220px">\n' % PRE_FIELD)
    a('              <input name="website" type="text" tabindex="-1" autocomplete="off" '
      'aria-hidden="true" style="position:absolute;left:-9999px;width:1px;height:1px">\n')
    a('              <button type="submit" style="%s">Pre-order</button>\n' % PRE_BUTTON)
    a('              <p data-gp-status role="status" aria-live="polite" '
      'style="flex:1 1 100%;margin:2px 0 0;font-size:14.5px;line-height:1.5;'
      'min-height:1.4em;color:#1C4034"></p>\n')
    a('            </form>\n')
    a('            <div style="%s;font-size:11.5px;color:#59595A;margin-top:14px;'
      'line-height:1.7">No payment now and no date promised. We take the address, '
      'and when this one is in we confirm the price and the pack size before '
      'anything is charged. The price above is what we expect it to be.</div>\n' % MONO)
    a(SCRIPT)
    a('\n')
    return ''.join(o)
