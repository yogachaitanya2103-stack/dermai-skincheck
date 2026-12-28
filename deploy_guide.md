# Deploy Guide — DermAI SkinCheck Portfolio

## Option 1: GitHub Pages (Recommended — free, shareable link)

1. Create a new GitHub repo (e.g., `dermai-skincheck`).
2. Upload these two files to the repo root:
   - `dermai_skincheck_app.html` → rename to `index.html`
   - `medtech_ra_project_plan.md`
3. Go to **Settings → Pages → Source → Deploy from branch → main → / (root)**.
4. Your site will be live at `https://<username>.github.io/dermai-skincheck/` within ~1 minute.
5. Update the "View Regulatory Package" button link in `index.html` to point to the raw markdown or a rendered version.

## Option 2: Netlify Drop (Fastest — no account needed for basic)

1. Go to https://app.netlify.com/drop
2. Drag and drop the `dermai_skincheck_app.html` file (renamed to `index.html`).
3. You get an instant URL like `https://random-name.netlify.app`.
4. For the regulatory package, host the `.md` file on GitHub and link to it.

## Option 3: Vercel (Good for future backend additions)

1. Install Vercel CLI: `npm i -g vercel`
2. Run `vercel` in the folder containing `index.html`.
3. Follow prompts — deployed in seconds.

## Portfolio Tips

- **LinkedIn post template:**
  > "I built a full De Novo regulatory package + working prototype for an AI skin cancer detection app (DermAI SkinCheck). The package covers ISO 14971 risk management, IEC 62304/62366-1/81001-5-1, EU MDR clinical evaluation, PMS/PMCF, and a PCCP strategy for ML model updates. The prototype demonstrates the regulated UX — including Fitzpatrick skin-tone-aware analysis. Link in comments. #MedTech #RegulatoryAffairs #SaMD #DeNovo"

- **Resume bullet:**
  > "Authored end-to-end De Novo regulatory package (50+ pages) for AI-based dermatology SaMD: SaMD classification, special controls proposal, ISO 14971, IEC 62304/62366-1/81001-5-1, AI clinical validation across Fitzpatrick types I–VI, EU MDR CER, PMS/PMCF, PCCP strategy. Built interactive prototype demonstrating regulated UX."

- **Interview demo:** Open the app in a browser, walk through the capture → analysis → result flow, then show the regulatory info tab. Discuss the skin-tone selector as an equity design decision tied to the clinical validation plan.

## Files in This Package

| File | Purpose |
|---|---|
| `dermai_skincheck_app.html` | Interactive app prototype (rename to `index.html` for deploy) |
| `medtech_ra_project_plan.md` | 50-page De Novo regulatory submission package |
| `deploy_guide.md` | This file — deployment and portfolio instructions |
