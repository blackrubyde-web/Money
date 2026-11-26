# physikgames

Kostenlose Physik-Spiele im Browser (Turmbau, Kugelfall, Chaos-Labor), finanziert über freiwillige PayPal-Beiträge.

- Live: https://physikgames.pages.dev
- `site/` – statische Website (Matter.js, keine Cookies, kein Tracking)
- `deploy.sh` – lädt `site/` auf Cloudflare Pages hoch
- `tools/record-demo.js <spiel> <sekunden>` – nimmt den Autopilot (`?demo=1`) als Video auf (lokaler Server auf :8080 nötig)
- `tools/schedule-tiktok.py` – plant TikTok-Posts über bundle.social

Jedes Spiel hat einen Autopilot-Modus: `turmbau.html?demo=1` usw.
