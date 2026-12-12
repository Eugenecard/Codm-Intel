# CODM Intel — Weapon Intelligence (upgraded starter)

A mobile-friendly installable PWA for CODM patch-note discovery, a source-backed weapon record database, weapon comparison, verified-score rankings, attachment notes, and patch history.

## What's included

- Reworked responsive dashboard and navigation.
- Existing scheduled RSS discovery feed, expanded to three searches and up to 150 deduplicated results.
- Search, feed filters, newest/oldest sorting, and patch-history view.
- Local weapon records with class/mode, damage, fire rate, range, accuracy, mobility, performance score, verification state and source URL.
- Two-weapon comparison.
- Rankings that include only records explicitly marked verified and supplied with a score and source.
- Attachment notes with source links.
- PWA caching plus service-worker handlers for incoming push messages and notification clicks.

## Important data and notification limitations

The original ZIP did not contain an authoritative CODM weapon-stat database, verified attachment database, push server, VAPID keys, or stored push subscriptions. The upgraded app therefore does not invent weapon stats or pretend closed-browser push is configured. Weapon and attachment records added in the UI are saved in that browser's local storage; they are not synced between devices. A verified ranking requires a manually supplied score and source.

The service worker can display a push event, but background delivery requires a push provider/backend, VAPID key pair, subscription persistence, and a secure endpoint that sends Web Push messages. Those credentials and services are account-specific and cannot be safely created from this ZIP alone.

The RSS feed is a discovery feed, not an official Activision/TiMi API. It may include unofficial, duplicate, irrelevant, or incomplete reporting. Verify original official patch notes before treating any item as a confirmed change.

## Publish on GitHub Pages

1. Create or open the GitHub repository used by the current site.
2. Upload the contents of this folder to the repository root, replacing the previous `index.html`, `sw.js`, `manifest.webmanifest`, `fetch_feed.py`, workflow and data files.
3. Keep GitHub Pages configured to deploy from the `main` branch and `/ (root)`.
4. In **Settings → Actions → General**, ensure workflows are permitted and the workflow can write repository contents.
5. Open **Actions → Update CODM patch-note feed → Run workflow** once. The scheduled workflow then runs every six hours.
6. Open the Pages URL in Chrome and refresh. Install the PWA from the browser menu if desired.

## Data persistence

Weapon and attachment records are stored in the browser's local storage. Clearing browser site data removes them. For multi-device access, replace local storage with a database/API and authentication. Do not put private credentials in frontend files.

## Background push setup still required

Configure a Web Push service (for example, a Cloudflare Worker plus persistent subscription storage), generate VAPID keys, expose only the VAPID public key to the browser, store the private key as a server-side secret, and implement authenticated subscription registration and push dispatch. Never commit the VAPID private key or provider secrets to Git.

## Local checks

- `python -m py_compile fetch_feed.py`
- `python fetch_feed.py` (requires network access)
- Serve this directory over HTTPS (or localhost) to test PWA install and notifications.

CODM Intel is an independent fan-made project and is not affiliated with Activision or TiMi.
