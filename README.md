# Flock Finger Lakes + Plant One On Me Episode Map

Combined Google Maps site for filming locations from two Airtable bases / YouTube channels.

## Required GitHub Actions secrets
- `AIRTABLE_TOKEN` — Airtable PAT with read access to both bases.
- `GOOGLE_MAPS_API_KEY` — browser-restricted Google Maps JavaScript API key.

## Airtable sources
- Flock: base `appG2NKvsCNWdPKrb`, table `FLOCK Production`, view `Map`
- Plant One On Me: base `apptrASxYLA8YKsoR`, table `POOM Production`, view `Map`

The sync script only publishes records where `Show on Map` is checked, `Geolocation` is valid, and `YouTube URL` is populated. Records remain visible in the Airtable `Map` view when `Show on Map` is unchecked.

## Fields expected in both tables
`Episode Name`, `YouTube URL`, `Geolocation`, `Map Category`, `Show on Map`, `Address Street`, `Address Town`, `Address State/Province`, `Address ZIP`, `Address Country`.

## Deployment
GitHub Actions refreshes `data.json` hourly. The Pages workflow deploys the site from `main` and injects the Google Maps key into the deployed `config.js`.

### Release freshness and recovery

Pages builds one artifact from the checked-out main commit. A successful sync that pushes changed data explicitly calls the Pages workflow. Both views read release.json with no-store on navigation, request the two JSON files under releases/<full Git SHA>/, and display the short SHA after both inputs load. Root filenames and print query parameters remain compatible. The builder writes the manifest last. Only the complete artifact is uploaded. A missing release input surfaces the existing error state; reloading retries the manifest. Existing open tabs refresh on navigation. Older cached HTML from before this loader and CDN propagation can delay the first upgrade.

Before publishing, compare the intended commit, a successful Pages deployment, the public release.json revision and both visible labels and episode counts. To roll back, restore the reviewed known-good inputs and code on main and publish the resulting commit through the same workflow. For local preview, build with python3 build_release.py "$(git rev-parse HEAD)" /path/to/new/site and serve that directory.
