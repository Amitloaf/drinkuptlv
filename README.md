# Gamedev Drinkup TLV site

Files: index.html, style.css, script.js, config.js (event + links), i18n.js (English/Hebrew text), images/

## Updating
- Easiest: the editor at https://www.gamedevdrinkuptlv.com/edit/ (date, venue, RSVP links, cover, community links). It needs an edit key: a GitHub token that can push to this repo (a fine-grained token with Contents: read and write on this repo only, or a classic token with public_repo). The key stays in the editor's browser; nothing secret is in the repo.
- Next event, RSVP links and community links: edit **config.js**.
- "Fill from Facebook" on that page runs .github/workflows/facebook-import.yml, which reads the public event page and leaves the details on the fb-import branch for the editor to pick up. It relies on Facebook's page layout, so it can stop working if Facebook changes it.
- Wording in English or Hebrew: edit **i18n.js**.
- New event: replace images/cover.jpg with the new cover (2:1, e.g. 1200x600) and update config.js.
- Photos: images/photo-1.jpg ... photo-5.jpg (photo-1 is the big one).
- Hebrew link: https://www.gamedevdrinkuptlv.com/?lang=he (the switch button remembers each visitor's choice).

## Hosting (free): GitHub Pages
1. Repo on GitHub with these files at its root, plus a file named CNAME containing: www.gamedevdrinkuptlv.com
2. Repo Settings > Pages > Deploy from branch: main, / (root). Set custom domain www.gamedevdrinkuptlv.com, tick Enforce HTTPS once available.
3. GoDaddy > My Products > Domains > DNS for gamedevdrinkuptlv.com:
   - CNAME  www  -> <github-username>.github.io
   - A      @    -> 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 (four records; delete GoDaddy's existing @ A record "Parked")
   DNS takes from minutes to a few hours. HTTPS certificate follows automatically.
