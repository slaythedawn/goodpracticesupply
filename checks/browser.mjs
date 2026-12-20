// Where Chromium comes from.
//
// The three browser checks each hardcoded an absolute path into one machine's
// global node_modules. They ran there and nowhere else, which nothing noticed
// because there was nowhere else, until CI ran them on a GitHub runner and all
// three failed instantly on the import. That is the same bug gen/footer.py had,
// found the same way, an hour apart.
//
// Resolved rather than assumed: a local install if the project has one, then a
// global one, then the sandbox path. Whichever answers first wins.
const CANDIDATES = [
  'playwright',
  'playwright-core',
  '/opt/node22/lib/node_modules/playwright/index.mjs',
];

export async function chromium() {
  const tried = [];
  for (const spec of CANDIDATES) {
    try {
      const mod = await import(spec);
      if (mod.chromium) return mod.chromium;
      tried.push(spec + ' (no chromium export)');
    } catch (e) {
      tried.push(spec + ' (' + String(e.message).split('\n')[0].slice(0, 60) + ')');
    }
  }
  throw new Error('no Playwright available. Tried:\n  ' + tried.join('\n  '));
}

// support.js replaces <x-dc> before React renders into #dc-root. A read at
// DOMContentLoaded can catch an empty document, or the previous URL after a
// failed navigation. Retry an incomplete render once, never a failed assertion.
export async function openRendered(page, path) {
  const url = 'http://127.0.0.1:8777' + path;
  for (let attempt = 0; attempt < 2; attempt++) {
    try {
      const response = await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 20000 });
      if (!response?.ok() || response.url() !== url)
        throw Error('unexpected response ' + (response?.status() ?? 'none') + ' for ' + path);
      await page.waitForFunction(() => {
        const heading = document.querySelector('#dc-root main h1');
        return !!heading?.innerText.trim() && heading.getClientRects().length > 0;
      }, null, { timeout: 4000 });
      return;
    } catch (err) {
      if (attempt) throw Error(path + ' failed twice: ' + err.message);
      console.warn('Retrying incomplete render:', path, err.message.split('\n')[0]);
    }
  }
}

// Check the document on disk separately so a script cannot mask a missing
// source heading. Count only live markup, not examples in comments or scripts.
export function sourceHeadingCount(html) {
  const markup = html.replace(/<!--[\s\S]*?-->|<(script|style)\b[^>]*>[\s\S]*?<\/\1>/gi, '');
  return (markup.match(/<h1(?=[\s>])/gi) || []).length;
}
