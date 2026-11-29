# BloomShield webapp — deployment (bloom-shield.com)

*Recorded 2026-10-15, the day the public site went live. Update this file whenever the wiring changes.*

## What is where

| Piece | Location |
|---|---|
| Public domain | **bloom-shield.com** (Cloudflare proxy in front; `www` → apex) |
| Origin vhost | `/etc/apache2/sites-available/bloomshield.conf` (enabled as `bloomshield`) |
| App process | systemd unit **`bloomshield`** → `next start` on **127.0.0.1:3000** |
| App directory | `/root/bloomshield Latest/webapp` (note the space in the path) |
| App log | `/var/log/bloomshield-app.log` |
| Cache warmer | systemd timer **`bloomshield-warm.timer`** — pings `/api/predict` every 15 min |
| Access / error log | `/var/log/apache2/bloomshield-{access,error}.log` |
| TLS | Let's Encrypt (`/etc/letsencrypt/live/bloom-shield.com/`), auto-renew via certbot's timer, ACME over HTTP-01 through webroot `/var/www/html` |
| Neighbour site | `taqyimat.net` (WordPress) on the same Apache instance — **must stay untouched** |

## Request path

```
browser → Cloudflare (TLS, proxy)
        → Apache :443 bloomshield vhost
        → ProxyPass → http://127.0.0.1:3000
        → Next.js  (/ = landing, /Live = plant panel, /api/predict = live data)

/presentation/ is the exception: Apache serves it straight from disk (mod_alias),
never through Next.js.
```

## The presentation deck (`/presentation/`)

The term-paper deck is a single self-contained HTML file (three.js inlined, images
inlined, no build step). It is **not** a Next route, so `next build` does not deploy it.

| Piece | Location |
|---|---|
| Public URL | **https://bloom-shield.com/presentation/** |
| Served from | `/var/www/bloomshield-presentation/index.html` |
| Source of truth | `docs/SeniorProject/presentation/index.html` (committed) |
| Apache wiring | same vhost: `Alias`, `ProxyPass /presentation !` |

To update it: copy the file, no rebuild, no service restart.

```bash
cp "/root/bloomshield Latest/docs/SeniorProject/presentation/index.html" \
   /var/www/bloomshield-presentation/index.html
chmod 644 /var/www/bloomshield-presentation/index.html
curl -s -o /dev/null -w "%{http_code}\n" https://bloom-shield.com/presentation/
```

Why it is wired this way, so nobody "fixes" it later:

- **`ProxyPass /presentation !` is required.** Without the exclusion, `ProxyPass /`
  wins over the `Alias` and Next answers **404** for a file it never sees.
- **The directory must be a real directory, not a symlink into `/root`.**
  Apache runs as `www-data` and cannot traverse `/root` (mode 700) — a symlink
  yields **403**, not a missing file.
- **`/presentation` 301s to `/presentation/`** (DirectorySlash). That is correct;
  both forms work.

## Normal operations

```bash
# status / logs
systemctl status bloomshield
tail -f /var/log/bloomshield-app.log

# after changing the MODEL: regenerate the browser payload from the trainer first
python3 "../machine learning/bloom-onset-poc/train_champion.py"

# after changing any code: rebuild, then restart the service
cd "/root/bloomshield Latest/webapp"
npx tsc --noEmit -p tsconfig.json      # type check
npx next build                          # REQUIRED — the service serves .next
systemctl restart bloomshield

# validate the whole chain locally, then publicly
curl -s -o /dev/null -w "%{http_code}\n" -k -H "Host: bloom-shield.com" https://127.0.0.1/
curl -s -o /dev/null -w "%{http_code}\n" https://bloom-shield.com/Live
```

## Rules and gotchas

- **The app binds to loopback only** (`-H 127.0.0.1`). Never bind it to `0.0.0.0`; Apache is the only public
  face. Verify with `ss -tln | grep 3000` — it must read `127.0.0.1:3000`.
- **Never print the server's public IP** in chat, docs, logs or screenshots. Cloudflare fronts the domain;
  the origin address stays private.
- **Cloudflare SSL/TLS mode must be Full or Full (strict).** Flexible would fight the HTTP→HTTPS redirect in
  the :80 vhost and loop.
- **The ACME path must stay un-redirected** on port 80 (`/.well-known/acme-challenge/`). Removing that
  exemption breaks automatic certificate renewal. Verify with `certbot renew --dry-run`.
- **Renewal is real:** certbot's `--dry-run` passes for both `bloom-shield.com` and `taqyimat.net`.
- **Adding a new route** needs no Apache change — the proxy forwards the whole path tree.
- **The cache warmer is not optional.** `/api/predict` is expensive on a cache miss (multi-megabyte upstream
  fetches). `bloomshield-warm.timer` keeps it hot, so a visitor sees the panel in ~0.2 s instead of waiting
  ~15 s. Check it with `systemctl list-timers bloomshield-warm.timer`.
- **Public traffic costs upstream calls.** `/api/predict` fetches live pier and satellite data on a cache miss
  (in-process TTL: station 30 min, satellite map 60 min) and falls back to a bundled snapshot. If the site ever
  takes real traffic, add rate limiting at Cloudflare before anything else.
- **Memory:** the Next.js server idles around **95 MB** RSS. Check `free -m` before adding anything heavier —
  this box also runs the trading fleet.

## If the site is down

1. `systemctl status bloomshield` → if inactive: `systemctl restart bloomshield`.
2. `curl http://127.0.0.1:3000/` → if it fails, the app is the problem (check `/var/log/bloomshield-app.log`;
   most likely a missing `.next` build).
3. If loopback works but the domain does not: `apache2ctl configtest`, `systemctl reload apache2`, and check
   `ss -tln | grep -E ':80|:443'`.
4. If TLS is the failure: `certbot renew --dry-run`, then `systemctl reload apache2`.
