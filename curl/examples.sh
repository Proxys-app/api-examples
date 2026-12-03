#!/usr/bin/env sh
# Exemplos com curl. Preencha as variáveis com os dados de Meu painel.
#   PROXY_URL           -> Meu painel -> Como usar
#   PROXYS_API_TOKEN    -> Meu painel -> APIs
#   PROXYS_ROTATE_TOKEN -> Meu painel -> APIs (planos com link de rotação)

# Requisição pelo proxy (HTTP/HTTPS)
curl -x "$PROXY_URL" https://api.ipify.org

# Pelo SOCKS5: use --socks5-hostname para o DNS ser resolvido no Proxy Móvel
# curl --socks5-hostname "usuario:senha@host:porta" https://api.ipify.org

# Estado da proxy (rápido, não passa tráfego pela proxy)
curl "https://proxys.app/api/public/proxy-status/$PROXYS_API_TOKEN"

# IP atual (faz uma requisição pela própria proxy)
curl "https://proxys.app/api/public/current-ip/$PROXYS_API_TOKEN"

# Trocar o IP agora
curl "https://proxys.app/api/public/rotate/$PROXYS_ROTATE_TOKEN"
