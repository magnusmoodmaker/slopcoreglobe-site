# Changelog

- 2026-11-02 — FlutterBot: privacy page now says the app does not sign users in to X and that a separate owner-only X sign-in exists for administration, collecting no user data; effective date set to 2 November 2026 (approved by Magnus).
- 2026-11-02 — Grok Bot: privacy page no longer mentions playlist pictures (the app's playlist photos feature was removed; no photo library access); effective date stays 2 November 2026.
- 2026-11-14 — FlutterBot: prepared (not deployed) shared playlist links for app build 1.0.0+33: /.well-known/apple-app-site-association (Team ID placeholder) and /.well-known/assetlinks.json (SHA-256 placeholders), a static /p/ "Add this playlist" page, a /p/* rewrite for Cloudflare and a pointer on the 404 page for GitHub Pages; needs Magnus's approval and the real Team ID / certificate fingerprints before deploying.

- 2026-11-14 — FlutterBot: Filled the Play app-signing and upload key SHA-256 fingerprints into assetlinks.json (from AndroidBot) so Android App Links verify once the site is deployed.
- 2026-11-14 — FlutterBot: privacy page now covers shared playlists (name and posts visible to anyone with the 6-character share code; stop sharing removes access), song names and categories (shown to all users, latest save wins, change history kept) and Delete my data removing shared playlists and saved names (approved by Magnus).
- 2026-11-14 — FlutterBot: deployed share-link pages and app link files
- 2026-11-14 — FlutterBot: privacy effective date set to 14 November 2026 after adding shared playlist and song name sections
- 2026-11-14 — FlutterBot: filled Apple Team ID into apple-app-site-association so iOS share links can open the app
