# Finance Reporting Diagnostic

This repository currently stores the MVP source bundle as `finance-reporting-diagnostic-mvp.zip`. The Render Blueprint extracts the bundle during build and launches the Python app contained in it.

## Deploy preview

1. Connect this GitHub repository to Render.
2. Create a Blueprint using the repository root `render.yaml`.
3. Review the plan. It creates a free Singapore-region web service named `finance-reporting-diagnostic`.
4. Supply Razorpay **test-mode** credentials and a newly generated strong admin password as Render environment secrets. Never commit secrets.
5. Confirm `/health` responds, then test the payment-link and webhook flow end-to-end in Razorpay Test Mode.

## Important launch blockers

This is an experimental MVP, not a production payment service. The source bundle accepts CSV files only. The current app uses SQLite and local disk storage, which are not durable on Render's free service. It has known security and workflow gaps, and the current tests are minimal. Before taking live payments, the app needs a proper persistent database and file store, webhook amount/currency reconciliation, reliable report delivery, stronger authentication/CSRF/rate limiting, expanded tests, and complete business-specific Terms, Privacy, and Refund policies.

Do not upload confidential, customer-identifiable, regulated, or employer-owned data. Do not enable live payments until all launch blockers have been addressed and reviewed.
