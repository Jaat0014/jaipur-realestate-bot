# Jaipur Real Estate Educational & News X (Twitter) Automation

Automatically generates **280-character educational posts, Jaipur real estate news updates, locality insights, myth-busters, and interactive questions** in **English, Hindi, and Hinglish (`mix`)**—with **zero server or VPS cost**.

---

## How the $0 Architecture Works
1. **Scheduler & Compute ($0):** **GitHub Actions** runs the Python script 12 times/day (adjustable up to 15/day) across IST hours (`07:30` to `22:15 IST`).
2. **News Sourcing ($0):** Fetches free **Google News RSS** feeds filtered strictly for Jaipur real estate, JDA, RERA Rajasthan, and Jaipur infrastructure—blocking sports, spam, and promotional ads.
3. **AI Writer ($0, Optional):** Uses Google's free **Gemini API** (`gemini-2.5-flash`) with a built-in **zero-API-key fallback**, so it never stops if you skip the API key or hit a rate limit.
4. **Publishing to X (Choose Your Mode via `PUBLISH_MODE`):**
   - **`rss` (Default — $0 Total Cost):** Publishes each generated 280-char post into `docs/feed.xml` hosted free on **GitHub Pages**, which **IFTTT's free plan** picks up and auto-tweets to your X account.
   - **`x_api` (Direct Official X API v2):** Posts directly to `https://api.x.com/2/tweets` using OAuth 1.0a. *(Note: X retired its permanent free API tier and now uses prepaid credits—around $0.015 per plain-text post—so `rss` mode is included for $0 setup.)*
   - **`both`:** Updates `docs/feed.xml` and posts via Official X API v2.

---

## 5-Minute $0 Setup (GitHub Actions + GitHub Pages + IFTTT → X)

### Step 1: Push to a Free Public GitHub Repository
1. Create a **public** repository on GitHub (public repos get unlimited GitHub Actions minutes and free GitHub Pages hosting).
2. Push this project folder to the `main` branch.
3. Go to **Settings → Pages**:
   - **Source:** `Deploy from a branch`
   - **Branch:** `main` and folder `/docs` → **Save**.
   - Your live RSS feed URL will be:
     `https://<YOUR_GITHUB_USERNAME>.github.io/<YOUR_REPO_NAME>/feed.xml`

### Step 2: (Optional) Add Free Gemini API Key
1. Create a free key at [Google AI Studio](https://aistudio.google.com/app/apikey).
2. In GitHub **Settings → Secrets and variables → Actions → Secrets**, add `GEMINI_API_KEY`.
   *(If you skip this, the built-in templates still write clean English, Hindi, and Hinglish posts.)*
3. Under **Variables**, you can optionally set:
   - `POST_LANGUAGE` = `rotate` (or `english`, `hindi`, `mix`)
   - `MAX_POSTS_PER_DAY` = `12` (set between `10` and `15`)
   - `FEED_LINK` = `https://<YOUR_GITHUB_USERNAME>.github.io/<YOUR_REPO_NAME>/`

### Step 3: Trigger 1 Test Post & Connect IFTTT → X
1. In GitHub **Actions → Jaipur Real Estate X Auto-Post → Run workflow** (with `dry_run` = `false`), run once so `docs/feed.xml` gets its first real post.
2. Create a free account at [IFTTT](https://ifttt.com) and create an Applet:
   - **If This:** **RSS Feed** → *New feed item* → paste your `https://<USERNAME>.github.io/<REPO>/feed.xml` URL.
   - **Then That:** **X (Twitter)** → *Post a tweet* → set **Tweet text** to `{{EntryContent}}` (so the exact 280-char post is tweeted).
3. Save and enable the Applet. From now on, everything runs automatically—you don't touch a button.

> **Tip on IFTTT Free Limits:** IFTTT's free plan polls RSS hourly and has monthly credit/applet limits. If you hit IFTTT's monthly ceiling at 12–15 posts/day, lower `MAX_POSTS_PER_DAY` to `8`–`10` (or connect Buffer's free plan / X API credits).

---

## Optional: Direct Official X API Setup (`PUBLISH_MODE=x_api`)
If you ever add credits in the X Developer Portal and want direct instant posting:
1. Add GitHub Secrets: `X_API_KEY`, `X_API_SECRET`, `X_ACCESS_TOKEN`, `X_ACCESS_TOKEN_SECRET`.
2. Set GitHub Variable `PUBLISH_MODE` = `x_api` (or `both`).
3. Keep `INCLUDE_NEWS_LINKS=false` so posts stay plain-text ($0.015/post instead of $0.20/post with links).

---

## Local Dry-Run Testing
```powershell
python main.py --dry-run --count 3 --language rotate
```
