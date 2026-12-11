// Headless UI check for CSES pack problems.
//
//   node packs/cses/tools/browser_check.mjs [slug ...]      (default: every built problem)
//   env: BASE_URL (default http://127.0.0.1:5199)
//
// Run from the cojudge repo root (Playwright resolves from its node_modules).
// For each problem it preloads the editorial solution (Solution.py/.cpp) into
// the editor's saved files, opens /problems/cses/<slug>, checks the page
// (title, examples, CSES link), clicks Run and expects "Sample Tests
// Passed", then clicks Submit and expects "Accepted". Results go to
// tools/status/<slug>.browser.json and a summary line per problem.
import { chromium } from 'playwright';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const TOOLS = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.dirname(TOOLS);
const BASE = process.env.BASE_URL || 'http://127.0.0.1:5199';

function slugs() {
    const args = process.argv.slice(2);
    if (args.length) return args;
    const rows = fs.readFileSync(path.join(TOOLS, 'cses_list.tsv'), 'utf8').trim().split('\n').slice(1);
    return rows.map((r) => r.split('\t')[3]).filter((s) => fs.existsSync(path.join(ROOT, 'problems', s, 'metadata.json')));
}

function editorial(slug) {
    for (const [file, lang] of [['Solution.py', 'python'], ['Solution.cpp', 'cpp']]) {
        const p = path.join(ROOT, 'problems', slug, file);
        if (fs.existsSync(p)) return { code: fs.readFileSync(p, 'utf8'), lang };
    }
    return null;
}

const RUN_RE = /Sample Tests Passed|Sample Tests Failed|Compilation Error|Time Limit Exceeded/;
const SUBMIT_RE = /Accepted|Failed on Test \d+|TLE on Test \d+|Compilation Error/;

async function waitForText(page, re, timeoutMs) {
    const start = Date.now();
    while (Date.now() - start < timeoutMs) {
        const text = await page.locator('body').innerText();
        const m = text.match(re);
        if (m) return m[0];
        await page.waitForTimeout(500);
    }
    return 'timeout';
}

async function check(browser, slug) {
    const ed = editorial(slug);
    const id = `cses/${slug}`;
    const context = await browser.newContext({ viewport: { width: 1280, height: 900 } });
    await context.addInitScript(({ id, code, lang }) => {
        if (sessionStorage.getItem('__seeded')) return;
        sessionStorage.setItem('__seeded', '1');
        const files = JSON.parse(localStorage.getItem('files') || '{}');
        files[id] = JSON.stringify([{ fileId: crypto.randomUUID(), fileName: 'Solution', language: lang, content: code, viewState: null, isActive: true, order: 0 }]);
        localStorage.setItem('files', JSON.stringify(files));
        const s = JSON.parse(localStorage.getItem('user-settings') || '{}');
        s.preferredLanguage = lang;
        localStorage.setItem('user-settings', JSON.stringify(s));
    }, { id, code: ed?.code ?? '', lang: ed?.lang ?? 'python' });
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', (e) => errors.push(String(e)));
    const res = { slug, lang: ed?.lang };
    try {
        await page.goto(`${BASE}/problems/${id}`, { waitUntil: 'networkidle', timeout: 60000 });
        res.title = (await page.locator('h1').first().textContent())?.trim();
        res.examples = await page.locator('.example').count();
        res.link = await page.locator('a.external-link').first().getAttribute('href').catch(() => null);
        await page.getByRole('button', { name: 'Run', exact: true }).click();
        res.run = await waitForText(page, RUN_RE, 180000);
        await page.getByRole('button', { name: 'Submit', exact: true }).click();
        res.submit = await waitForText(page, SUBMIT_RE, 600000);
    } catch (e) {
        res.error = String(e).slice(0, 500);
    }
    res.pageErrors = errors.slice(0, 3);
    res.ok = !!(res.title && res.examples > 0 && res.link?.includes('cses.fi') && res.run === 'Sample Tests Passed' && res.submit === 'Accepted' && !errors.length);
    await context.close();
    fs.mkdirSync(path.join(TOOLS, 'status'), { recursive: true });
    fs.writeFileSync(path.join(TOOLS, 'status', `${slug}.browser.json`), JSON.stringify(res, null, 2));
    console.log(`${res.ok ? 'OK  ' : 'FAIL'} ${slug.padEnd(34)} ${res.lang} | ${res.title} | examples ${res.examples} | run: ${res.run} | submit: ${res.submit}${res.error ? ' | ' + res.error : ''}${errors.length ? ' | pageerror: ' + errors[0].slice(0, 120) : ''}`);
    return res.ok;
}

const browser = await chromium.launch({ headless: true });
let ok = 0;
const list = slugs();
for (const s of list) ok += (await check(browser, s)) ? 1 : 0;
await browser.close();
console.log(`\n${ok}/${list.length} passed in the browser`);
process.exit(ok === list.length ? 0 : 1);
