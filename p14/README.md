# Phase 14 | Pilot platform and out-of-session confidence calibration

[Public no-save demo](https://yousofab.github.io/SourceTrace/) · [Local pilot](index.html) · [Local dashboard](dashboard.html) · [OSF draft](preregistration.md) · [Audit](audit.csv) · [Persian report](REPORT.fa.md)

The public GitHub Pages build only offers the demo. No application request carries answers. Normal host traffic logs may exist. The hosted researcher instance has a separate owner-only audience. No keys or private data in Git. Browser-local pilot files do not automatically reach the registry. No participants recruited or consent records asserted. Keep the private operator URL separate from recruitment.

## Operating procedure

1. Review the protocol and separate participant information sheet before human use. Use one language per participant. The offline pilot requires adult confirmation and study consent. The third, unchecked box permits cloud storage only if separately agreed. It is not required for local participation. Share a file only by the approved private route. These indicators are self-attestations, not identity or authenticity checks.
2. Open dashboard.html offline and import *.st14.json. The file schema is version 14.0, with pilot14-v1 for local only and pilot14-cloud for permitted private upload. This dashboard holds data in memory and needs an explicit private backup. Optional Python + Node local SQLite import: run python p14/registry.py outside any public data path with the input paths appended. The default DB is p14/private/pilot.sqlite. Old formats remain supported by their original dashboards only. The original Codespace still serves v12.
3. For central storage, the signed-in researcher chooses a file on the separate private dashboard and confirms import. Only cloud-consented sessions are accepted by browser and server, maximum 30 fresh sessions per batch and a planning limit of 500 per owner. The consent flag can be forged. Verify provenance and eligibility before import. Session IDs are namespaced by authenticated account. Delete by ID on withdrawal and handle all backups and local files separately. Never disclose a file in Issues. The cloud database contains pseudonymous records, not anonymous data. No email, prompts or names in session payloads. Hosted service metadata may exist. Scope, access, retention, withdrawal, and institutional authorization remain investigator responsibilities. Keep this dashboard owner-only.
4. The dashboard computes scores for imported records only. Use a separate tally for starts, missed files and withdrawals. The short task does not calibrate the multi-visit HMM from phase 12.

## Prediction and audit

Within each language hold out a complete session. Exclude nonbinary first choices and unrated choices. Estimate the training-only baseline p=(correct+1)/(count+2). For each confidence category j compare baseline, raw frequency (baseline fallback if empty), and (correct_j+12p)/(count_j+12). Twelve is an exploratory regularization choice, not a fitted hyperparameter. Compute mean squared probability error (Brier score) within each held-out session and average equally over sessions. Report at five usable sessions or more. Ordinal confidence is not a stated probability. Session splits do not prevent repeat-participant or shared-item dependence. The score evaluates prediction, not calibration alone.

audit.cjs calls the same JS implementation as the dashboard. Seed 140029. Four mechanisms × four sizes × 300 groups = 4,800 groups, 90,000 sessions, 2,160,000 synthetic judgments. Uniform ratings, shared participant offset uniform ±.12, base correctness [.51,.60,.72,.83], reversed vector, constant .66 or positive vector with 80% missing confidence among wrong highest-rated trials. The synthetic missingness depends on the unobserved would-be rating. No RT, dropout or empirical fit. Do not compare Brier across different selected populations as a treatment effect. The selective case shows why the UI displays rating coverage. Retain the baseline when confidence has no predictive value.

## Reproduce

Run sh p14/run.sh with Node 24, Python 3.12, Pandoc, x86-64 GCC and GNU binutils PE backend. The unsigned launcher opens the adjacent index.html. The online dashboard uses a private Vinext checkout with Cloudflare D1 binding DB. cloud.py generates public/manager.html and app/validation.js inside the private checkout only. records.ts is its app/api/records/route.ts using the platform chatgpt-auth helper. schema.sql describes the migration. Root redirects to /manager.html. Server tests exercise the handler via Node SQLite and simulated identities, not actual cloud uploads. GitHub hosts only docs/index.html as a website.

## Focused evidence review

- [The AI Memory Gap, CHI 2026](https://programs.sigchi.org/chi/2026/program/content/222504) informs distinct idea and writing labels. Our observer task cannot identify real authorship errors.
- [Classifier calibration survey](https://doi.org/10.1007/s10994-023-06336-7) informs probabilistic scoring and the distinction between calibration and overall predictive accuracy.
- [Remote cognitive task quality, Acta Psychologica](https://www.sciencedirect.com/science/article/pii/S0001691826011790) motivates retaining quality flags and sensitivity analyses.
- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) informs keyboard focus, touch targets and reduced motion. No certification.
- [OSF registration guidance](https://help.osf.io/article/330-registrations) informs the prospective draft. No submission or DOI.
