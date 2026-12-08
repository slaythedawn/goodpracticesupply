// POST /api/subscribe — the email sign-up on every guide.
//
// One field, one purpose: a list of people to tell when the range opens. The
// contact goes straight into Resend with two properties, the page it came from
// and what that page was about, because a list you cannot segment is a list you
// end up mailing all at once.
//
// A sign-up from a product page carries a third, "products": which product it
// was, and the option and pack that were selected. That one accumulates. Somebody
// who asks about pen needles on Monday and a sharps container on Thursday is one
// contact with both recorded, where the first two properties only ever hold the
// first page they came from. It is the reason the product forms exist: the range
// is chosen on margin, and this is the demand side of that decision.
//
// Configuration, on the Vercel project:
//   RESEND_API_KEY      required. Server side, never shipped to the browser.
//   RESEND_SEGMENT_ID   optional. Defaults to this business's own segment.
//                       Only set it to move sign-ups somewhere else.
//
// Creating a contact does not need gpsupply.com.au verified in Resend. Sending
// to one does. So this works the moment the key is set, and the list quietly
// accumulates while the DNS records are still outstanding.
//
// With no key set it returns 503 and a message the form prints as written,
// rather than thanking somebody for an address that went nowhere.

const { clean, validEmail, guard } = require('./_lib.js');

// This account is shared with another brand, and it had two segments: that
// brand's promo list and "General". The default here used to be "General",
// which meant every sign-up from all 91 pages of this site would have been
// filed into a list another business also writes to. The sign-up box promises
// "we do not sell or share the address", and a shared general list is not
// obviously consistent with that promise.
//
// So this business has its own segment and that is the default. The env var is
// still read first, for moving the list later without a deploy.
const SEGMENT_DEFAULT = '4e04c0de-f82c-4ecb-a196-cc51c58700b3'; // "Good Practice Supply, website sign-ups"

// Both of these are written to the contact, so both are bounded. A source is a
// path on this site and nothing else: whatever the browser sends, only the path
// is kept, and anything that is not a path becomes the fallback.
function cleanPath(v) {
  const s = clean(v, 200);
  return /^\/[A-Za-z0-9\-/._]*$/.test(s) ? s : 'unknown';
}

function cleanInterest(v) {
  const s = clean(v, 60).toLowerCase();
  // The comma is for product names such as "sharps container, bench", which
  // were being filed as "general" without it.
  return /^[a-z0-9 ,\-]+$/.test(s) && s ? s : 'general';
}

// The option and pack labels come from the catalogue ("29G × 13mm", "Box of
// 100"), so anything outside that small alphabet is not one of ours. That also
// drops the unfilled template text a page would send if its component had not
// started.
function cleanChoice(v) {
  const s = clean(v, 40);
  return /^[A-Za-z0-9 .,×x/+&()'"%-]+$/.test(s) ? s : '';
}

// "pen-needles (32G × 4mm, Box of 100)", or '' when the source is not a product.
function productEntry(source, option, pack) {
  const m = /^\/shop\/[a-z0-9-]+\/([a-z0-9-]+)$/.exec(source);
  if (!m) return '';
  const bits = [option, pack].filter(Boolean).join(', ');
  return bits ? `${m[1]} (${bits})` : m[1];
}

// One entry per product, newest last, and the newest choice of size wins. Kept
// under 480 characters by dropping the oldest, which nobody will reach by hand.
function mergeProducts(existing, entry) {
  const slug = entry.split(' (')[0];
  const kept = String(existing || '').split('; ')
    .filter((e) => e && e !== 'none' && e.split(' (')[0] !== slug);
  kept.push(entry);
  while (kept.join('; ').length > 480 && kept.length > 1) kept.shift();
  return kept.join('; ');
}

module.exports = async function handler(req, res) {
  const body = guard(req, res);
  if (!body) return;

  const email = clean(body.email, 160);
  if (!validEmail(email)) {
    return res.status(400).json({ ok: false, message: 'That does not look like an email address.' });
  }

  const key = process.env.RESEND_API_KEY;
  if (!key) {
    return res.status(503).json({ ok: false,
      message: 'Sign-ups are not connected just yet. Try again shortly.' });
  }

  const source = cleanPath(body.source);
  const interest = cleanInterest(body.interest);
  const product = productEntry(source, cleanChoice(body.option), cleanChoice(body.pack));
  const segment = process.env.RESEND_SEGMENT_ID || SEGMENT_DEFAULT;
  const auth = { Authorization: `Bearer ${key}` };

  // An address this account already holds, from an earlier sign-up or from the
  // other brand, is put in the segment directly. The call does nothing if the
  // contact is already there.
  const join = () => fetch(
    `https://api.resend.com/contacts/${encodeURIComponent(email)}/segments/${segment}`,
    { method: 'POST', headers: { Authorization: `Bearer ${key}` } },
  ).then((j) => {
    if (!j.ok) console.error('resend did not add the contact to the segment', j.status);
  }).catch((err) => console.error('resend segment request failed', err));

  // Look the address up before anything is written.
  //
  // Creating a contact that already exists does not fail. Resend updates it,
  // and every property sent replaces the one that was there. Found on
  // 8 December 2026 by signing the same address up for two products on the
  // live site: the second request wiped the first product, and with it the
  // page the person originally came from. So an address that is already held
  // is never sent through the create call. It is put in this segment, and the
  // one property that is meant to grow, products, is read, added to and
  // written back. Where they first signed up, and for what, stays as it was.
  //
  // Asking again is a fresh request to hear from us, so it also clears an
  // earlier unsubscribe.
  const at = `https://api.resend.com/contacts/${encodeURIComponent(email)}`;
  let held = null;
  try {
    const g = await fetch(at, { headers: auth });
    if (g.ok) held = await g.json();
    else if (g.status !== 404) console.error('resend contact lookup failed', g.status);
  } catch (err) {
    console.error('resend contact lookup request failed', err);
  }

  if (held && held.id) {
    await join();
    const had = (held.properties || {}).products;
    const before = had && typeof had === 'object' ? had.value : had;
    const change = { unsubscribed: false };
    if (product) change.properties = { products: mergeProducts(before, product) };
    try {
      const u = await fetch(at, {
        method: 'PATCH',
        headers: { ...auth, 'Content-Type': 'application/json' },
        body: JSON.stringify(change),
      });
      if (!u.ok) console.error('resend did not update the contact', u.status);
    } catch (err) {
      console.error('resend contact update failed', err);
    }
    console.log('subscribe again', JSON.stringify({ source, interest, product }));
    return res.status(200).json({ ok: true });
  }

  let r;
  try {
    r = await fetch('https://api.resend.com/contacts', {
      method: 'POST',
      headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        email,
        unsubscribed: false,
        properties: product
          ? { source_page: source, interest, products: product }
          : { source_page: source, interest },
        // The field is "segments", a list of { id }. Until 8 December 2026 this
        // sent "segmentIds", which Resend ignores without an error, so every
        // sign-up was saved as a contact but left out of this business's
        // segment and sat in the pool shared with the other brand.
        segments: [{ id: segment }],
      }),
    });
  } catch (err) {
    console.error('resend contact request failed', err);
    return res.status(502).json({ ok: false,
      message: 'We could not save that just now. Try again in a minute.' });
  }

  if (r.ok) {
    // The address is never logged. The page is, because knowing which guides
    // convert is the entire reason the source property exists.
    console.log('subscribe ok', JSON.stringify({ source, interest, product }));
    return res.status(200).json({ ok: true });
  }

  const text = await r.text().catch(() => '');

  // Somebody signing up twice has done nothing wrong and should not be shown an
  // error. Resend reports the clash differently depending on the endpoint
  // version, so match on the shape of the message rather than one status code.
  if (/already|exists|duplicate/i.test(text)) {
    await join();
    console.log('subscribe again', JSON.stringify({ source, interest, product }));
    return res.status(200).json({ ok: true });
  }

  console.error('resend rejected the contact', r.status, text);
  return res.status(502).json({ ok: false,
    message: 'We could not save that just now. Try again in a minute.' });
};
