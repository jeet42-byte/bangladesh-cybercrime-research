# Study 3 Survey App — 2-Minute Deployment Checklist

## Safety Lock
`index.html` ships with:
- `const COLLECTOR_ENDPOINT = "";`
- `const RESEARCH_ACTIVE = false;`

Leave both unchanged during preview, IRB review, and pilot testing.

## Steps to Go Live (ONLY After Written IRB Approval + Pilot + OSF Freeze)
1. **Create anonymous Google Sheet:** Go to Google Sheets → create a blank sheet named `Study3_Anonymous_Responses`.
2. **Deploy collector Web App:** `Extensions → Apps Script` → paste `google_apps_script_collector.js` → `Deploy → New deployment → Web app` (`Execute as: Me`, `Who has access: Anyone`) → copy the `https://script.google.com/macros/s/.../exec` URL.
3. **Configure `index.html`:** Paste the Web App URL into `COLLECTOR_ENDPOINT`, and set `RESEARCH_ACTIVE = true`.
4. **Host statically (free HTTPS, zero IP logging in sheet):**
   - Enable GitHub Pages on `jeet42-byte/bangladesh-cybercrime-research` (or upload `index.html` to a dedicated static repo / Netlify Drop), yielding `https://jeet42-byte.github.io/.../index.html`.
5. **Smoke-test 1 dummy record:** Submit 1 EN + 1 BN test row, confirm all `50` columns populate cleanly in Google Sheets, then delete those 2 test rows before sharing the recruitment link.
6. **Run analysis post-collection:** Export Google Sheet as CSV → run:
   ```powershell
   python ..\analysis_template.py path\to\Study3_Anonymous_Responses.csv
   ```
