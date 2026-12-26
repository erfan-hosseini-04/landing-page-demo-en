# Landing Page Demo (English)

![Landing page demo cover](cover-square.png)

## What a client version includes

- Responsive page written around one clear offer and one call to action
- Lead form connected to Telegram, Google Sheets/Excel, email or CRM
- Validation, spam resistance, privacy note and basic accessibility checks
- Deployment help and written handover

Landing page from **100 USDT**; landing + form automation is quoted as one package after written scope. Milestone payment in USDT/USDC. Text-only, asynchronous communication.

> **Demo project — not client work.** LaunchDesk is a fictional brand created to demonstrate a responsive landing page and lead-form flow.

## What this demo shows

- Polished, responsive English landing page for mobile, tablet, and desktop
- Clear offer, benefits, process, and call to action
- Accessible lead form with labels, focus states, and live status messages
- Field-level validation with focus moved to the first error
- Submit stays disabled without JavaScript, so details never end up in the URL
- Honeypot field for basic spam resistance
- Optional public HTTPS form endpoint placeholder
- No external fonts, trackers, analytics, or third-party scripts

## Form behavior

By default, `FORM_ENDPOINT` in `index.html` is empty. In this demo mode, the form validates the request, shows a preview of the data, and **does not send or store any data**.

To connect a real backend during deployment, set `FORM_ENDPOINT` to a public HTTPS endpoint that accepts JSON and allows requests from the page's origin (CORS). The submitted fields are:

```json
{
  "name": "Example User",
  "contact": "user@example.com",
  "service": "Lead form + automation",
  "details": "Project notes"
}
```

Never put API keys, passwords, tokens, wallet seed phrases, or other secrets in browser code. Authentication and rate limiting belong on the server.

## Run locally

Open `index.html` in a browser, or serve the folder with any static file server:

```bash
python3 -m http.server 8000
```

Then visit `http://localhost:8000`.

## Testing

See the [test report for this page](https://github.com/erfan-hosseini-04/qa-report-demo). Checked in headless Chromium only; not yet on real phones, Safari, Firefox or a screen reader.

## Possible client adaptation

- Replace the fictional brand, copy, colors, and service options
- Connect the form to Telegram, Google Sheets, a CRM, or a small API
- Add server-side validation, rate limiting, duplicate protection, and notifications
- Add privacy/consent text appropriate to the business and jurisdiction

## Limits

This is a static front-end demo. It does not include hosting, a backend, analytics, A/B testing, payment processing, or production spam protection.

## License

MIT — see [LICENSE](LICENSE).
