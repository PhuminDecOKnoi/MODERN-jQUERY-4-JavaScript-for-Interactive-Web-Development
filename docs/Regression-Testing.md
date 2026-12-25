# Regression testing — v1.1.0

## Automated checks
Run from repository root (Python 3 and Node.js 22+).

```bash
python3 tests/static_checks.py
npm install --no-package-lock
npx playwright install chromium firefox webkit
npm test
```

CI pins Ubuntu 24.04 to the supported OS for Playwright 1.56.1; the first run on ubuntu-latest (26.04) passed static checks but could not install browsers. CI uses the same commands on the pinned runner. The browser suite serves the repository over HTTP (not file://), loads the real pinned jQuery CDN and tests Chromium, Firefox and WebKit. CDN/network failures are reported as failures, not silently stubbed. These are functional smoke/regression checks, not full HTML conformance, security penetration, or accessibility certification.

| Target | Assertions |
|---|---|
| Main site | 20 lessons, valid links, mobile nav aria-expanded |
| Basic DOM | change title, append and clear |
| Events | theme, selection, details |
| Forms | invalid input, consent, focus, valid preview, reset |
| AJAX dashboard | load, total and high severity filter, malformed response and HTTP failure |
| CRUD | add, duplicate, status toggle, delete, numeric ID, HTML-like text |
| Capstone | initial data, KPI totals, combined filters, empty state, reset, detail and HTTP failure |
| All jQuery pages | runtime version exactly 4.1.0; full AJAX/effects functions available; no uncaught page errors |
| Static checks | 20 lessons, refresh notes, local links, HTML document basics, CDN pin, JSON fixtures, JS syntax |

## Manual acceptance before merge
- Check current Safari/Chrome/Firefox, mobile viewport, keyboard-only interaction, labels, focus order, color contrast and reduced-motion settings.
- Check the actual Pages deployment after merge (if enabled); this branch does not deploy.
- Review all lesson code examples, external references, plugin compatibility and optional ES2026 features on target browsers.
- Do not use live HR or audit data in public demos; fixtures are training examples only.

## Status
Test results are authoritative only when CI or a local runner reports completion. See the pull request checks. No production release is implied.
