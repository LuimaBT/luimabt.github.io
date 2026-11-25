# Luis Báez — portfolio site

A static site: plain HTML, CSS and a little JavaScript. No build step, no external requests, fonts and images are included. Copy the folder to any web server.

## Run it locally
    python3 -m http.server 8080
Then open http://localhost:8080

## Host it yourself
**Docker (nginx)**
    docker compose up -d --build
Serves on port 8080. Put it behind your own reverse proxy for HTTPS.

**Caddy (automatic HTTPS)**
Copy this folder to `/srv/luis-portfolio`, set your domain in `Caddyfile`, then `caddy run`.

**Any static host or VPS**
Upload everything except `Dockerfile`, `nginx.conf`, `Caddyfile`, `docker-compose.yml` and `README.md` to the web root.

## Edit it
- Copy and structure: `index.html`
- Colours, type, layout: `assets/css/styles.css` (tokens at the top, in `:root`)
- Images: `assets/img/` (WebP). Keep the `width` and `height` attributes in step when you swap one.
- Open Graph preview image: `assets/img/og.jpg` (1200×630). Add your domain to the `og:image` URL once it is live.

## Notes
- Site and country counts in the scale section come from a mid-programme status report, not final totals.
- Dates are left out on purpose.
