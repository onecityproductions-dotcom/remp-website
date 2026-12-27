# Real Estate Management Partners website

Static site for realestatemanagementpartners.com, hosted on Netlify.

- `build.py` builds every page into `dist/` (Netlify runs it on each push).
- `assets/` holds styles, scripts (including the help chat), fonts and logo.
- Staging builds carry `noindex`. For launch, change the Netlify build command to `python3 build.py --launch`.
- Forms use Netlify Forms; set email notifications in Netlify under Forms > Notifications.
- Instant rent estimates need the Netlify environment variable `RENTCAST_API_KEY`. After adding or changing it, redeploy. Lookups are capped at 40 a month in `netlify/functions/rent-estimate.mts`.
- Run `python3 build.py && python3 tests/check_site.py && node tests/listings.test.mjs` before publishing.
