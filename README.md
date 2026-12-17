# Real Estate Management Partners website

Static site for realestatemanagementpartners.com, hosted on Netlify.

- `build.py` builds every page into `dist/` (Netlify runs it on each push).
- `assets/` holds styles, scripts (including the help chat), fonts and logo.
- Staging builds carry `noindex`. For launch, change the Netlify build command to `python3 build.py --launch`.
- Forms use Netlify Forms; set email notifications in Netlify under Forms > Notifications.
