# MODERN jQUERY 4 & JavaScript for Interactive Web Development

## Technology baseline — v1.1.0 (review candidate)

| Layer | Target |
|---|---|
| jQuery | 4.1.0 (full build; pinned CDN) |
| JavaScript | ECMAScript 2026 / ECMA-262, 17th edition; feature detection for newer APIs |
| HTML | WHATWG HTML Living Standard (`<!doctype html>`) |
| DOM / Fetch | Browser Web APIs, separate from ECMA-262 |

See [Technology Baseline](docs/Technology-Baseline.md) and [Regression Testing](docs/Regression-Testing.md). Existing 20 lessons and 6 interactive demos are retained. GitHub Pages remains static hosting; PHP/MySQL exercises require a separate backend. Release candidate: merge only after review and regression verification.

![MIT License](https://img.shields.io/badge/License-MIT-green.svg)
![jQuery](https://img.shields.io/badge/jQuery-4.1.0-blue.svg)
![JavaScript](https://img.shields.io/badge/JavaScript-Modern-yellow.svg)
![HTML Living Standard](https://img.shields.io/badge/HTML-Living%20Standard-orange.svg)
![CSS3](https://img.shields.io/badge/CSS3-Responsive-1572B6.svg)
![Course](https://img.shields.io/badge/Course-20%20Modules-purple.svg)
![Language](https://img.shields.io/badge/Language-Thai%20%2B%20English-red.svg)

> **Professional Thai/English course repository for Modern jQuery 4, JavaScript, DOM, Events, AJAX, Fetch API, REST API, JSON, PHP/MySQL integration, plugins, migration, security, performance, accessibility, and real-world interactive dashboard development.**

---

## Repository Purpose

This repository is designed as a **professional GitHub-based course** for learners, trainers, developers, and instructors who want to understand how jQuery still fits into modern web development.

The course does not teach jQuery as an outdated shortcut. Instead, it positions jQuery as a practical tool for:

- Maintaining and improving existing web systems
- Building interactive pages quickly
- Understanding DOM manipulation more clearly
- Comparing jQuery with modern Vanilla JavaScript
- Connecting UI behavior with AJAX, Fetch, REST APIs, JSON, PHP, and MySQL
- Creating real-world dashboard-style web applications

The course is suitable for Thai learners who want **clear explanations, practical examples, Thai inline comments, professional structure, and GitHub-ready learning materials**.

---

## Course Status

| Area | Status |
|---|---|
| Repository Foundation | Completed |
| Main README | Upgraded |
| Course Curriculum | Completed |
| Learning Path | Completed |
| Roadmap | Completed |
| Lessons 01-20 | Completed |
| Examples 01-05 | Completed |
| Capstone Project | Started |
| GitHub Pages | Planned |
| Advanced Labs | Planned |
| Full Release v1.0 | In Progress |

---

## Learning Roadmap

```text
JavaScript Fundamentals
        ↓
DOM Selection and Manipulation
        ↓
Events and Browser Interaction
        ↓
jQuery 4 Core Syntax and Selectors
        ↓
DOM Traversal, Attributes, Properties, CSS and Classes
        ↓
Forms, Validation, Effects and Animations
        ↓
AJAX with jQuery
        ↓
Fetch API and Modern AJAX
        ↓
REST API and JSON
        ↓
jQuery with PHP and MySQL
        ↓
Plugins, UI Components and Migration
        ↓
Security, Performance and Accessibility
        ↓
Capstone: Interactive Audit / HR Dashboard
```

---

## Full Course Modules

| Module | Lesson | Description |
|---:|---|---|
| 01 | [JavaScript Fundamentals](lessons/01-JavaScript-Fundamentals/README.md) | Foundation of JavaScript syntax, variables, functions, arrays, objects, and basic browser behavior. |
| 02 | [Why jQuery](lessons/02-Why-jQuery/README.md) | Explains where jQuery is still useful, where it should not be used, and how it fits with modern JavaScript. |
| 03 | [DOM Selection and Manipulation](lessons/03-DOM-Selection-and-Manipulation/README.md) | Covers selecting elements, reading content, updating content, and manipulating the DOM safely. |
| 04 | [Events and Browser Interaction](lessons/04-Events-and-Browser-Interaction/README.md) | Introduces click, input, submit, keyboard, and browser interaction patterns. |
| 05 | [jQuery Selectors](lessons/05-jQuery-Selectors/README.md) | Covers element, ID, class, attribute, compound selectors, and selector efficiency. |
| 06 | [DOM Traversal](lessons/06-DOM-Traversal/README.md) | Teaches parent, child, sibling, closest, find, and traversal thinking. |
| 07 | [Text, HTML, Attributes and Properties](lessons/07-Text-HTML-Attributes-and-Properties/README.md) | Explains `.text()`, `.html()`, `.val()`, `.attr()`, `.prop()`, and safe output handling. |
| 08 | [CSS and Class Manipulation](lessons/08-CSS-and-Class-Manipulation/README.md) | Covers `.css()`, `.addClass()`, `.removeClass()`, `.toggleClass()`, and UI state control. |
| 09 | [Event Handling and Delegation](lessons/09-Event-Handling-and-Delegation/README.md) | Explains `.on()`, event delegation, dynamic elements, and scalable event design. |
| 10 | [Effects and Animations](lessons/10-Effects-and-Animations/README.md) | Covers show/hide, fade, slide, animation, and when CSS animation is more appropriate. |
| 11 | [Forms and Validation](lessons/11-Forms-and-Validation/README.md) | Teaches form input handling, validation, error messages, and user feedback. |
| 12 | [AJAX with jQuery](lessons/12-AJAX-with-jQuery/README.md) | Covers `$.ajax()`, `$.get()`, `$.post()`, request/response flow, and error handling. |
| 13 | [Fetch API and Modern AJAX](lessons/13-Fetch-API-and-Modern-AJAX/README.md) | Compares jQuery AJAX with `fetch()`, Promise, async/await, and modern request handling. |
| 14 | [REST API and JSON](lessons/14-REST-API-and-JSON/README.md) | Introduces REST concepts, JSON parsing/rendering, API-driven UI, and dashboard data flow. |
| 15 | [jQuery with PHP and MySQL](lessons/15-jQuery-with-PHP-and-MySQL/README.md) | Connects frontend interaction with backend PHP/MySQL-style CRUD architecture. |
| 16 | [jQuery Plugins and UI Components](lessons/16-jQuery-Plugins-and-UI-Components/README.md) | Explains plugin usage, plugin evaluation, UI components, and maintainability. |
| 17 | [jQuery 4 Migration and Compatibility](lessons/17-jQuery-4-Migration-and-Compatibility/README.md) | Covers migration thinking, deprecated APIs, compatibility risks, and modernization strategy. |
| 18 | [jQuery vs Vanilla JavaScript](lessons/18-jQuery-vs-Vanilla-JavaScript/README.md) | Compares jQuery methods with native DOM APIs so learners understand both approaches. |
| 19 | [Security, Performance and Accessibility](lessons/19-Security-Performance-and-Accessibility/README.md) | Covers XSS prevention, efficient selectors, safe rendering, keyboard access, and accessible UI. |
| 20 | [Capstone: Interactive Audit / HR Dashboard](lessons/20-Capstone-Interactive-Audit-HR-Dashboard/README.md) | Final project integrating DOM, jQuery, AJAX, JSON, filters, KPI cards, tables, and dashboard design. |

---

## Examples

| Example | Path | Focus |
|---|---|---|
| Example 01 | [Basic DOM](examples/01-basic-dom/) | DOM selection, content update, button interaction, and beginner-friendly JavaScript. |
| Example 02 | [Events Lab](examples/02-events-lab/) | Event handling, UI state, class manipulation, and dynamic interaction. |
| Example 03 | [Form Validation](examples/03-form-validation/) | Input validation, error message rendering, form submit handling, and UX feedback. |
| Example 04 | [AJAX JSON Dashboard](examples/04-ajax-json-dashboard/) | JSON data loading, KPI cards, filter, table rendering, and dashboard behavior. |
| Example 05 | [PHP-Style CRUD Mockup](examples/05-php-style-crud-mockup/) | CRUD-style frontend behavior, dynamic table, status toggle, delete action, and XSS escape practice. |

---

## Capstone Project

| Project | Path | Description |
|---|---|---|
| Interactive Audit Dashboard | [projects/interactive-audit-dashboard/](projects/interactive-audit-dashboard/) | Capstone dashboard project for audit/HR-style data, using jQuery, JavaScript, JSON, KPI cards, filters, dynamic table, and detail panel. |

### Capstone Skills

By completing the capstone, learners should be able to:

- Load structured JSON data
- Render KPI cards dynamically
- Build search and filter controls
- Generate dashboard tables
- Handle row selection and detail panels
- Write readable JavaScript with Thai inline comments
- Compare jQuery implementation with modern JavaScript concepts
- Apply basic security, performance, and accessibility principles

---

## Documentation

| Document | Description |
|---|---|
| [Curriculum](docs/Curriculum.md) | Full curriculum outline and course module structure. |
| [Learning Path](docs/Learning-Path.md) | Suggested study sequence from beginner to project-ready level. |
| [Roadmap](docs/Roadmap.md) | Development and release roadmap for the repository. |
| [Contributing](CONTRIBUTING.md) | Contribution workflow, lesson format, coding style, and documentation rules. |
| [Security](SECURITY.md) | Security policy and responsible reporting guidance. |
| [Code of Conduct](CODE_OF_CONDUCT.md) | Community and collaboration standards. |
| [Changelog](CHANGELOG.md) | Version history and project changes. |
| [License](LICENSE) | MIT License for repository content and source code unless otherwise stated. |

---

## Recommended Study Sequence

### Beginner Track

1. Lesson 01 - JavaScript Fundamentals
2. Lesson 02 - Why jQuery
3. Lesson 03 - DOM Selection and Manipulation
4. Lesson 04 - Events and Browser Interaction
5. Lesson 05 - jQuery Selectors

### Intermediate Track

6. Lesson 06 - DOM Traversal
7. Lesson 07 - Text, HTML, Attributes and Properties
8. Lesson 08 - CSS and Class Manipulation
9. Lesson 09 - Event Handling and Delegation
10. Lesson 10 - Effects and Animations
11. Lesson 11 - Forms and Validation

### Web Application Track

12. Lesson 12 - AJAX with jQuery
13. Lesson 13 - Fetch API and Modern AJAX
14. Lesson 14 - REST API and JSON
15. Lesson 15 - jQuery with PHP and MySQL
16. Lesson 16 - jQuery Plugins and UI Components
17. Lesson 17 - jQuery 4 Migration and Compatibility

### Professional Track

18. Lesson 18 - jQuery vs Vanilla JavaScript
19. Lesson 19 - Security, Performance and Accessibility
20. Lesson 20 - Capstone: Interactive Audit / HR Dashboard

---

## How to Use This Repository

### Option 1: Read Lessons Online

Open each lesson from the **Full Course Modules** table above and follow the sequence from Lesson 01 to Lesson 20.

### Option 2: Run Examples Locally

Clone the repository:

```bash
git clone https://github.com/PhuminDecOKnoi/MODERN-jQUERY-4-JavaScript-for-Interactive-Web-Development.git
cd MODERN-jQUERY-4-JavaScript-for-Interactive-Web-Development
```

Open an example folder and launch `index.html` in your browser.

For examples that load JSON files, use a local development server instead of opening files directly:

```bash
python -m http.server 8000
```

Then open:

```text
http://localhost:8000
```

### Option 3: Use as Teaching Material

Instructors can use this repository as:

- Lecture outline
- Workshop material
- Lab assignment base
- GitHub classroom resource
- Thai-language code-commenting reference
- Beginner-to-project curriculum

---

## Standard Lesson Format

Each lesson is designed to follow this structure:

```text
1. Learning Objectives
2. Key Concepts
3. Syntax and API
4. jQuery Example
5. Modern JavaScript Equivalent
6. Thai Comment-in-Line Explanation
7. Common Mistakes
8. Best Practices
9. Workshop
10. Exercise
11. Mini Project
12. Summary
```

---

## jQuery and Modern JavaScript Mapping

This course intentionally compares jQuery with modern JavaScript.

Example:

```javascript
// jQuery
$("#employeeCard").addClass("active");

// Modern JavaScript
document.querySelector("#employeeCard").classList.add("active");
```

This helps learners understand both:

- What jQuery simplifies
- What the browser can already do natively
- How to maintain older systems while writing modern code

---

## Repository Structure

```text
MODERN-jQUERY-4-JavaScript-for-Interactive-Web-Development/
|
├── README.md
├── LICENSE
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── CODE_OF_CONDUCT.md
|
├── docs/
|   ├── Curriculum.md
|   ├── Learning-Path.md
|   └── Roadmap.md
|
├── lessons/
|   ├── 01-JavaScript-Fundamentals/
|   ├── 02-Why-jQuery/
|   ├── 03-DOM-Selection-and-Manipulation/
|   ├── 04-Events-and-Browser-Interaction/
|   ├── 05-jQuery-Selectors/
|   ├── 06-DOM-Traversal/
|   ├── 07-Text-HTML-Attributes-and-Properties/
|   ├── 08-CSS-and-Class-Manipulation/
|   ├── 09-Event-Handling-and-Delegation/
|   ├── 10-Effects-and-Animations/
|   ├── 11-Forms-and-Validation/
|   ├── 12-AJAX-with-jQuery/
|   ├── 13-Fetch-API-and-Modern-AJAX/
|   ├── 14-REST-API-and-JSON/
|   ├── 15-jQuery-with-PHP-and-MySQL/
|   ├── 16-jQuery-Plugins-and-UI-Components/
|   ├── 17-jQuery-4-Migration-and-Compatibility/
|   ├── 18-jQuery-vs-Vanilla-JavaScript/
|   ├── 19-Security-Performance-and-Accessibility/
|   └── 20-Capstone-Interactive-Audit-HR-Dashboard/
|
├── examples/
|   ├── 01-basic-dom/
|   ├── 02-events-lab/
|   ├── 03-form-validation/
|   ├── 04-ajax-json-dashboard/
|   └── 05-php-style-crud-mockup/
|
└── projects/
    └── interactive-audit-dashboard/
```

---

## Course Design Principles

- **Modernize before memorizing**: Learners should understand why a technique matters today.
- **Compare before replacing**: jQuery and Vanilla JavaScript are compared side by side.
- **Practice before theory overload**: Examples and labs support conceptual learning.
- **Readable code first**: Code should be understandable for learners and maintainers.
- **Thai comments for teaching**: Important code blocks include Thai inline comments for clarity.
- **Security by default**: Avoid unsafe HTML injection and careless rendering.
- **Accessibility matters**: Interactive UI should consider keyboard, labels, focus, and readable states.
- **Project-based learning**: The course ends with a realistic dashboard project.

---

## Target Audience

This repository is suitable for:

- Beginner web developers
- Students learning JavaScript and jQuery
- Trainers preparing web development workshops
- Developers maintaining existing jQuery systems
- PHP/MySQL learners who need interactive frontend skills
- HR/Audit/Compliance dashboard builders who need practical UI behavior
- Thai learners who prefer clear explanations and Thai code comments

---

## Planned Improvements

Future enhancements may include:

- GitHub Pages demo site
- More labs for every lesson
- Quiz and answer key files
- Instructor guide
- Assessment rubric
- Migration checklist
- Advanced plugin development module
- Bootstrap/DataTables/Chart.js integration examples
- PHP backend API mockup
- Node.js backend API mockup
- OpenAI API dashboard example

---

## License

This repository is released under the [MIT License](LICENSE).

---

## Author / Maintainer

**Phumin Decoknoi**  
GitHub: [PhuminDecOKnoi](https://github.com/PhuminDecOKnoi)

---

## Final Note

This course is built to be practical, modern, and useful for real-world web development. jQuery remains valuable when used with clear judgment, especially for maintaining existing systems, teaching DOM concepts, and building focused interactive interfaces.

The goal is not to choose between jQuery and modern JavaScript. The goal is to understand both well enough to build, maintain, migrate, and teach interactive web applications professionally.
