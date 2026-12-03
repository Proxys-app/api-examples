[![proxys.app: Proxy Móvel brasileiro dedicado](assets/banner.png)](https://proxys.app)

# proxys.app: exemplos de uso do Proxy Móvel e da API

[English](README.en.md)

Exemplos prontos para usar o [Proxy Móvel brasileiro da proxys.app](https://proxys.app) em Python, Node.js e curl: conectar por HTTP, HTTPS ou SOCKS5, trocar o IP pela API e consultar o estado da proxy.

Cada Proxy Móvel é dedicado (o IP não é dividido com outro cliente), sai por IP de operadora móvel brasileira real e tem banda ilimitada nos planos por período.

## Planos

| Plano | Preço | Banda |
|---|---|---|
| Diário | R$ 24,99 | Ilimitada |
| Semanal | R$ 119,99 | Ilimitada |
| Mensal | R$ 349,99 | Ilimitada, com troca de IP sob demanda |
| Por GB | a partir de R$ 4,99 | Limitada ao total de GB contratado |

Pagamento com Pix ou cartão, liberação em minutos. Preços de dezembro de 2026; os valores atuais estão sempre em [proxys.app/planos](https://proxys.app/planos).

## Conectar pelo proxy

Depois de ativar o Proxy Móvel, a URL completa (host, porta, usuário e senha) fica em **Meu painel → Como usar**. Os exemplos leem essa URL da variável `PROXY_URL`, para nenhuma credencial ficar no código:

```sh
export PROXY_URL="https://usuario:senha@host:porta"    # HTTP/HTTPS
# export PROXY_URL="socks5h://usuario:senha@host:porta" # SOCKS5
```

| Linguagem | Arquivo |
|---|---|
| Python (`requests`) | [python/proxy_requests.py](python/proxy_requests.py) |
| Node.js (`fetch` + `undici`) | [node/proxy.mjs](node/proxy.mjs) |
| curl | [curl/examples.sh](curl/examples.sh) |

O IP troca sozinho a cada ~5 minutos e a conexão pode cair por até ~10 segundos durante a troca. Por isso os exemplos repetem a requisição quando ela falha.

No SOCKS5, use `socks5h://` (Python) ou `--socks5-hostname` (curl): assim o DNS do site é resolvido no Proxy Móvel, e não no seu computador.

## API

Cada Proxy Móvel tem uma API HTTP simples. Não precisa de login: o token na URL é a credencial, então trate-o como senha. Os tokens ficam em **Meu painel → APIs**.

| Ação | Endpoint | Limite |
|---|---|---|
| Trocar o IP | `GET https://proxys.app/api/public/rotate/{token_de_rotacao}` | 1 por minuto por proxy |
| IP atual | `GET https://proxys.app/api/public/current-ip/{token_de_api}` | 1 a cada 3 s |
| Estado da proxy | `GET https://proxys.app/api/public/proxy-status/{token_de_api}` | 10 a cada 10 s |

- **Trocar o IP** responde `{ success, message }`. A troca leva alguns segundos para valer. Disponível nos planos com link de rotação.
- **IP atual** faz uma requisição pela própria proxy e responde `{ ok, oldIp, currentIp, changed }`. Se cair no meio de uma troca, vem `ok: false`: é só chamar de novo.
- **Estado da proxy** responde na hora, sem passar tráfego pela proxy: `online`, `rotating`, `autoRotation` (`enabled`, `intervalSeconds`, `secondsUntilNext`) e `ip` (`address`, `changedAt`, `ageSeconds`). Use `secondsUntilNext` para agendar a próxima ação em vez de consultar em loop.

Exemplos: [python/rotate_ip.py](python/rotate_ip.py) (troca o IP e espera o novo valer) e [node/proxy-status.mjs](node/proxy-status.mjs).

Erros: `400` token inválido ou proxy fora do ar, `404` token não encontrado, `429` limite excedido, `502` (só na troca) tente de novo em instantes.

Documentação completa, com exemplos em PHP, Go, Java e C#: [proxys.app/integracao](https://proxys.app/integracao).

## Repositórios por linguagem e por navegador

- **Linguagens:** [Python](https://github.com/Proxys-app/proxy-api-python) · [Node.js](https://github.com/Proxys-app/proxy-api-node) · [PHP](https://github.com/Proxys-app/proxy-api-php) · [Go](https://github.com/Proxys-app/proxy-api-go) · [Java](https://github.com/Proxys-app/proxy-api-java) · [C#](https://github.com/Proxys-app/proxy-api-csharp) · [cURL](https://github.com/Proxys-app/proxy-api-curl)
- **Navegadores antidetect:** [AdsPower](https://github.com/Proxys-app/proxy-adspower) · [BitBrowser](https://github.com/Proxys-app/proxy-bitbrowser) · [DICloak](https://github.com/Proxys-app/proxy-dicloak) · [Dolphin Anty](https://github.com/Proxys-app/proxy-dolphin-anty) · [GeeLark](https://github.com/Proxys-app/proxy-geelark) · [GoLogin](https://github.com/Proxys-app/proxy-gologin) · [HideMyAcc](https://github.com/Proxys-app/proxy-hidemyacc) · [Incogniton](https://github.com/Proxys-app/proxy-incogniton) · [ixBrowser](https://github.com/Proxys-app/proxy-ixbrowser) · [Kameleo](https://github.com/Proxys-app/proxy-kameleo) · [Linken Sphere](https://github.com/Proxys-app/proxy-linken-sphere) · [MoreLogin](https://github.com/Proxys-app/proxy-morelogin) · [Multilogin](https://github.com/Proxys-app/proxy-multilogin) · [Octo Browser](https://github.com/Proxys-app/proxy-octo-browser) · [Undetectable](https://github.com/Proxys-app/proxy-undetectable) · [Vision Browser](https://github.com/Proxys-app/proxy-vision-browser) · [VMLogin](https://github.com/Proxys-app/proxy-vmlogin)

## Guias

- [Proxy SOCKS5](https://proxys.app/proxy-socks5)
- [Proxy para scraping](https://proxys.app/proxy-scraping)
- [Proxy 4G/5G](https://proxys.app/proxy-4g)
- [Blog com guias de configuração](https://proxys.app/blog)

## Suporte

[suporte@proxys.app](mailto:suporte@proxys.app) ou pelo WhatsApp e Telegram indicados em [proxys.app](https://proxys.app).

Licença MIT.
