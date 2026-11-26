import json, sys, subprocess, datetime
team = "0bede5d3-8e66-48a5-8542-d65fb3cfbf52"
now = datetime.datetime.now(datetime.timezone.utc)
posts = [
 ("labor", "1724856b-8130-4aed-992f-70ffcd8d5a9f", (now + datetime.timedelta(minutes=3)).strftime("%Y-%m-%dT%H:%M:%SZ"),
  "Bomben, Türme und Zeitlupe 💣 Warte bis zum Ende… Das Chaos-Labor kannst du gratis im Browser spielen: physikgames.pages.dev #physik #satisfying #physics #browsergame #gaming #fyp"),
 ("turmbau", "44e86466-187f-408c-a8d7-d952f81ad2a7", "2026-11-26T16:00:00Z",
  "Wie viele Blöcke schaffst du, bevor alles einstürzt? 🏗️ Schreib deinen Rekord in die Kommentare! Gratis spielen: physikgames.pages.dev #turmbau #physik #satisfying #handygame #gaming #fyp"),
 ("kugelfall", "eee22d37-b124-4f7f-88df-b6639af7aa7d", "2026-11-26T19:00:00Z",
  "15 Kugeln, ein Ziel: die 100er 🎯 Wie viele Punkte holst du? Gratis spielen: physikgames.pages.dev #plinko #physik #satisfying #browsergame #gaming #fyp"),
]
for name, up, date, text in posts:
    body = {"teamId": team, "title": "physikgames " + name, "postDate": date, "status": "SCHEDULED",
            "socialAccountTypes": ["TIKTOK"],
            "data": {"TIKTOK": {"text": text, "uploadIds": [up], "privacy": "PUBLIC_TO_EVERYONE"}}}
    r = subprocess.run(["curl", "-s", "-X", "POST", "https://api.bundle.social/api/v1/post",
                        "-H", "Content-Type: application/json", "-d", json.dumps(body)], capture_output=True, text=True)
    print(name, r.stdout[:500])
