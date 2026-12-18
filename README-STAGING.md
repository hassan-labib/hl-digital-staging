# Staging / demo copy — Hassan Labib Digital Services

This repository is a **separate copy** of the live site (hassanlabibdigital.xyz) used only for testing
changes. It is not the live site and it is not linked from it.

- Live site repo: `hassan-labib/hl-digital-app` (branch `main`) — **never edited from here**.
- Staging site: https://hassan-labib.github.io/hl-digital-staging/
- Live source backup taken before this copy was made (2026-12-18, commit `7f787c7`):
  `hl-digital-app-2026-12-18.bundle` + `hl-digital-app-source-2026-12-18.zip` in Hassan's Google Drive.

## What is different from the live site

| Item | Live site | This staging copy |
|---|---|---|
| Order tracking / support chat backend | Supabase project `hl-orders` | in-browser mock in `stage-mode.js` (localStorage, sample data, no network) |
| Admin login | real Supabase auth | any email + any password (demo only) |
| Phone / WhatsApp / Messenger links | real numbers | replaced with `201000000000` and blocked with a "demo copy" notice |
| Payhip (book) links | real store links | blocked with a "demo copy" notice |
| Search engines | indexed, sitemap submitted | `noindex,nofollow` on every page + `robots.txt` `Disallow: /`; sitemaps and the Google verification file removed |
| Sample orders | real customer data | `HL-9001-TEST`, `HL-9002-TEST`, `HL-9003-TEST` (fake) |

`stage-mode.js` also shows a fixed red "TEST COPY" badge on every page.

## Resetting the demo data

In the browser console on the staging site: `__stageReset()` then reload. It restores the three sample orders.

## Nothing goes live from here

A push to this repository only redeploys the staging URL. Promoting a change to the live site is a
separate, manual step in `hassan-labib/hl-digital-app` and needs Hassan's explicit approval.
