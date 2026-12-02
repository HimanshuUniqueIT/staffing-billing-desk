# Staffing Billing Desk

Prototype of a staffing billing app: timesheets, invoices & payments, payroll and pay history, commission, direct hires, clients & settings, and reports.

Every section is its own page (`index.html` is Home, then `timesheets.html`, `invoices.html`, `payroll.html`, ...). All pages link one shared stylesheet, `css/app.css` (edit it directly, no build needed). The code lives in `src/` and the build copies it into every page.

**Edit the code in `src/`, then run `python3 build.py`** to rebuild all pages:

- `src/app-core.js` – data, calculations and the main screens
- `src/app-extra.js` – add-on screens (invoices by cycle, expenses, bonuses, ADP, commission, ...)
- `src/page.html` – the page shell; `src/titles.txt` – browser-tab title per page

Do not edit the built `*.html` pages directly; the next build overwrites them. Data entered in the app is saved in the browser's localStorage, so it is the same on every page. Old links like `index.html#invoices` still open `invoices.html`.

Live: https://himanshuuniqueit.github.io/staffing-billing-desk/
