# Technology Baseline — v1.1.0

Reviewed 2026-12-25. This is a review candidate, not a published release.

| Component | Target | Policy |
|---|---|---|
| jQuery | 4.1.0 full build | Pin CDN version. Slim excludes AJAX and effects. |
| JavaScript | ECMAScript 2026 (ECMA-262, 17th edition, June 2026) | Teach standards; feature-detect newer APIs before use. |
| HTML | WHATWG HTML Living Standard | Keep <!doctype html>, language, UTF-8, semantic elements and accessible controls. |
| DOM / Fetch | Living Web Standards | Not part of the core ECMAScript language. |
| Hosting | GitHub Pages | Static HTML/CSS/JS/JSON; no PHP runtime or MySQL. |

## Changes in jQuery 4.1.0
Released 2026-11-17. Selector security fix for identifier matching, selector/uniqueSort refinements, jqXHR.responseURL when available, custom transport completion object and form-associated custom element serialization. These do not remove the need for application security and compatibility tests. 3.8.0 is the final planned feature release of the 3.x line; use 3.x only for legacy maintenance.

## ECMAScript 2026 learning extensions
- Math.sumPrecise: more accurate summation; not decimal currency arithmetic.
- Array.fromAsync: collect asynchronous sources.
- Iterator.concat: concatenate iterable sequences.
- Error.isError: detect Error objects, including across realms.
- Map/WeakMap getOrInsert and getOrInsertComputed: default values.
- Uint8Array base64/hex methods: binary encoding, not encryption.
- JSON.parse reviver source context and JSON.rawJSON: precision and serialization; validate input.

Use feature detection, e.g. `typeof Math.sumPrecise === 'function'`, and provide an appropriate fallback or explicit unsupported state. Do not assume every browser implements all ES2026 features. The six demos retain their existing compatible JS syntax; the ES2026 additions are instructional and do not impose new runtime requirements.

## Version control
Retain the 20 lessons, use an isolated release branch, require regression review before merge. Do not tag a release or deploy the candidate. To roll back after a future merge, revert the reviewed changes rather than rewrite history.

## Primary references
- [jQuery 4.1.0 and 3.8.0 release](https://blog.jquery.com/2026/11/17/jquery-4-1-0-and-3-8-0-released-passing-the-torch/)
- [jQuery download and SRI instructions](https://jquery.com/download/)
- [jQuery 4.0 upgrade guide](https://jquery.com/upgrade-guide/4.0/)
- [ECMA-262](https://262.ecma-international.org/)
- [TC39 specification (rolling draft; distinguish future editions)](https://tc39.es/ecma262/)
- [HTML Living Standard](https://html.spec.whatwg.org/)
- [DOM Living Standard](https://dom.spec.whatwg.org/)
- [MDN browser compatibility](https://developer.mozilla.org/)
