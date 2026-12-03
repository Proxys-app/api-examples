[![proxys.app: dedicated Brazilian mobile proxy](assets/banner-en.png)](https://proxys.app/en)

# proxys.app: Mobile Proxy and API examples

[Português](README.md)

Ready-to-run examples for the [proxys.app Brazilian mobile proxy](https://proxys.app/en) in Python, Node.js and curl: connect over HTTP, HTTPS or SOCKS5, rotate the IP through the API and check the proxy status.

Each Mobile Proxy is dedicated (the IP is never shared with another customer), exits through a real Brazilian mobile carrier IP and has unlimited bandwidth on the time-based plans.

## Plans

| Plan | Price | Bandwidth |
|---|---|---|
| Daily | $4.99 | Unlimited |
| Weekly | $23.99 | Unlimited |
| Monthly | $67.99 | Unlimited, with on-demand IP rotation |
| Pay-as-you-go | from $0.99 | Limited to the GB purchased |

Card or Pix, active within minutes. Prices as of December 2026; current prices are always at [proxys.app/en/plans](https://proxys.app/en/plans).

## Connect through the proxy

Once your Mobile Proxy is active, the full URL (host, port, username and password) is under **Dashboard → How to use**. The examples read it from the `PROXY_URL` variable so no credential lives in the code:

```sh
export PROXY_URL="https://user:password@host:port"    # HTTP/HTTPS
# export PROXY_URL="socks5h://user:password@host:port" # SOCKS5
```

| Language | File |
|---|---|
| Python (`requests`) | [python/proxy_requests.py](python/proxy_requests.py) |
| Node.js (`fetch` + `undici`) | [node/proxy.mjs](node/proxy.mjs) |
| curl | [curl/examples.sh](curl/examples.sh) |

The IP rotates on its own about every 5 minutes, and the connection can drop for up to ~10 seconds during the switch, so the examples retry a failed request.

For SOCKS5, use `socks5h://` (Python) or `--socks5-hostname` (curl) so the site's DNS is resolved on the Mobile Proxy, not on your machine.

## API

Each Mobile Proxy has a simple HTTP API. No login: the token in the URL is the credential, so treat it like a password. Tokens are under **Dashboard → APIs**.

| Action | Endpoint | Limit |
|---|---|---|
| Rotate IP | `GET https://proxys.app/api/public/rotate/{rotation_token}` | 1 per minute per proxy |
| Current IP | `GET https://proxys.app/api/public/current-ip/{api_token}` | 1 every 3 s |
| Proxy status | `GET https://proxys.app/api/public/proxy-status/{api_token}` | 10 every 10 s |

- **Rotate IP** returns `{ success, message }`. The new IP takes a few seconds to apply. Available on plans with a rotation link.
- **Current IP** makes a request through the proxy itself and returns `{ ok, oldIp, currentIp, changed }`. If it lands mid-rotation you get `ok: false`; just call again.
- **Proxy status** answers instantly without sending traffic through the proxy: `online`, `rotating`, `autoRotation` (`enabled`, `intervalSeconds`, `secondsUntilNext`) and `ip` (`address`, `changedAt`, `ageSeconds`). Use `secondsUntilNext` to schedule your next action instead of polling.

Examples: [python/rotate_ip.py](python/rotate_ip.py) (rotates and waits for the new IP) and [node/proxy-status.mjs](node/proxy-status.mjs). Code comments are in Portuguese.

Errors: `400` invalid token or proxy offline, `404` token not found, `429` rate limit, `502` (rotate only) try again shortly.

Full docs, with PHP, Go, Java and C# examples: [proxys.app/en/integration](https://proxys.app/en/integration).

## Repositories by language and browser

- **Languages:** [Python](https://github.com/Proxys-app/proxy-api-python) · [Node.js](https://github.com/Proxys-app/proxy-api-node) · [PHP](https://github.com/Proxys-app/proxy-api-php) · [Go](https://github.com/Proxys-app/proxy-api-go) · [Java](https://github.com/Proxys-app/proxy-api-java) · [C#](https://github.com/Proxys-app/proxy-api-csharp) · [cURL](https://github.com/Proxys-app/proxy-api-curl)
- **Antidetect browsers:** [AdsPower](https://github.com/Proxys-app/proxy-adspower) · [BitBrowser](https://github.com/Proxys-app/proxy-bitbrowser) · [DICloak](https://github.com/Proxys-app/proxy-dicloak) · [Dolphin Anty](https://github.com/Proxys-app/proxy-dolphin-anty) · [GeeLark](https://github.com/Proxys-app/proxy-geelark) · [GoLogin](https://github.com/Proxys-app/proxy-gologin) · [HideMyAcc](https://github.com/Proxys-app/proxy-hidemyacc) · [Incogniton](https://github.com/Proxys-app/proxy-incogniton) · [ixBrowser](https://github.com/Proxys-app/proxy-ixbrowser) · [Kameleo](https://github.com/Proxys-app/proxy-kameleo) · [Linken Sphere](https://github.com/Proxys-app/proxy-linken-sphere) · [MoreLogin](https://github.com/Proxys-app/proxy-morelogin) · [Multilogin](https://github.com/Proxys-app/proxy-multilogin) · [Octo Browser](https://github.com/Proxys-app/proxy-octo-browser) · [Undetectable](https://github.com/Proxys-app/proxy-undetectable) · [Vision Browser](https://github.com/Proxys-app/proxy-vision-browser) · [VMLogin](https://github.com/Proxys-app/proxy-vmlogin)

## Support

[suporte@proxys.app](mailto:suporte@proxys.app), or WhatsApp and Telegram linked at [proxys.app](https://proxys.app/en).

MIT License.
