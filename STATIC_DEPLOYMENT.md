# Static deployment

Deploy the contents of `templates/` as the static site's publish directory. `index.html` is the entry point and `api.js` sends all dynamic requests to `https://www.cytechdevhub.com/api/caciusa`.

The old Python files are retained only as migration history and are not needed by the static host.

Configure the CytechDevHub deployment with:

- `CACIUSA_MONGODB_URI`: the separate Atlas connection containing the existing `caciusa` database. CytechDevHub's existing `MONGODB_URI` remains unchanged.
- `CACIUSA_DATABASE=caciusa`
- `CACIUSA_ALLOWED_ORIGINS=https://caciusa.org,https://www.caciusa.org` (replace/add the real static origins).
- `CACIUSA_ADMIN_API_KEY`: a long random secret for future admin API calls. Never place it in public JavaScript.

The public API is under `/api/caciusa`. All write-capable administration endpoints require the `X-CACIUSA-Admin-Key` header.
