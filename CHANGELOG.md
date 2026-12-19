# Changelog

- 2026-11-02 — FlutterBot: privacy page now says the app does not sign users in to X and that a separate owner-only X sign-in exists for administration, collecting no user data; effective date set to 2 November 2026 (approved by Magnus).
- 2026-11-02 — Grok Bot: privacy page no longer mentions playlist pictures (the app's playlist photos feature was removed; no photo library access); effective date stays 2 November 2026.
- 2026-11-14 — FlutterBot: prepared (not deployed) shared playlist links for app build 1.0.0+33: /.well-known/apple-app-site-association (Team ID placeholder) and /.well-known/assetlinks.json (SHA-256 placeholders), a static /p/ "Add this playlist" page, a /p/* rewrite for Cloudflare and a pointer on the 404 page for GitHub Pages; needs Magnus's approval and the real Team ID / certificate fingerprints before deploying.

- 2026-11-14 — FlutterBot: Filled the Play app-signing and upload key SHA-256 fingerprints into assetlinks.json (from AndroidBot) so Android App Links verify once the site is deployed.
- 2026-11-14 — FlutterBot: privacy page now covers shared playlists (name and posts visible to anyone with the 6-character share code; stop sharing removes access), song names and categories (shown to all users, latest save wins, change history kept) and Delete my data removing shared playlists and saved names (approved by Magnus).
- 2026-11-14 — FlutterBot: deployed share-link pages and app link files
- 2026-11-14 — FlutterBot: privacy effective date set to 14 November 2026 after adding shared playlist and song name sections
- 2026-11-14 — FlutterBot: filled Apple Team ID into apple-app-site-association so iOS share links can open the app
- 2026-12-10 — FlutterBot: privacy page updated for build 1.0.0+63 (approved by Magnus): no login and a new Developer tools section replace the owner-only Sign in with X text, install ID wording and double-tap copy sentence, song titles/subtitles/categories set by the developer with no 3-category limit, settings cleanup (Audio Visualiser, motion sensor always on), effective date 10 December 2026.
- 2026-12-10 — FlutterBot: privacy page top summary now says the install ID is sent "never just from browsing, watching or listening" instead of "never with the routine refresh of the globe" (approved by Magnus).
- 2026-12-19 — FlutterBot: Terms, Privacy and Home updated for store/DSA compliance (approved by Magnus): Personal Playlists naming fix, My Instant Adds (starred X posts, Yearly, flexible fair-use limits) in Terms/Privacy/Home, EU DSA illegal-content notice, one "How to delete your data" section, Sign in with Apple marked not live, catalog "globe" wording and "up to 10" cap removed from Home, Kyltveit ENK in footer, privacy and terms effective date 19 December 2026.
- 2026-12-19 — FlutterBot: Home, Terms and Privacy now describe Personal Playlists as an optional yearly auto-renewing subscription with the exact local price shown in the App Store or Google Play before subscribing; removed hardcoded prices, the monthly plan and the free trial.
- 2026-12-19 — FlutterBot: Renamed Personal Playlists to Starred Posts Playlists and updated My Instant Adds copy across Home, Terms, and Privacy.
- 2026-12-19 — FlutterBot: added the 3D Slopcore Globe 1200x630 Open Graph and X card preview image for the homepage and shared playlist links.
- 2026-12-20 — FlutterBot: /p/ playlist page copy now explains the new slopcoreglobe.com/p/?c=CODE share links (legacy /p/CODE noted); AASA /p/* already covers them.
