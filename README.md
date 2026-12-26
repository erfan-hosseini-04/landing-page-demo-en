# Landing Page Demo (English)

![Landing page demo cover](cover-square.png)

> **Demo project — not client work.** LaunchDesk is a fictional brand created to demonstrate a responsive landing page and lead-form flow.

## What this demo shows

- Polished, responsive English landing page for mobile, tablet, and desktop
- Clear offer, benefits, process, and call to action
- Accessible lead form with labels, focus states, and live status messages
- Client-side validation for name and email/Telegram contact
- Honeypot field for basic spam resistance
- Optional public HTTPS form endpoint placeholder
- No external fonts, trackers, analytics, or third-party scripts

## Form behavior

By default, `FORM_ENDPOINT` in `index.html` is empty. In this demo mode, the form validates the request locally and **does not send or store any data**.

To connect a real backend during deployment, set `FORM_ENDPOINT` to a public HTTPS endpoint that accepts JSON. The submitted fields are:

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

## Possible client adaptation

- Replace the fictional brand, copy, colors, and service options
- Connect the form to Telegram, Google Sheets, a CRM, or a small API
- Add server-side validation, rate limiting, duplicate protection, and notifications
- Add privacy/consent text appropriate to the business and jurisdiction

## Limits

This is a static front-end demo. It does not include hosting, a backend, analytics, A/B testing, payment processing, or production spam protection.

## License

MIT — see [LICENSE](LICENSE).
