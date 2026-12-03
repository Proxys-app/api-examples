"""Requisição HTTP pelo Proxy Móvel da proxys.app, com nova tentativa na troca de IP.

Uso:
    pip install "requests[socks]"
    export PROXY_URL="https://usuario:senha@host:porta"   # ou socks5h://usuario:senha@host:porta
    python proxy_requests.py

A URL completa (com host, porta e credenciais) fica em Meu painel -> Como usar.
"""
import os
import time

import requests

PROXY_URL = os.environ["PROXY_URL"]
proxies = {"http": PROXY_URL, "https": PROXY_URL}


def get_with_retry(url: str, tries: int = 3) -> requests.Response:
    # Durante a troca automática de IP (a cada ~5 min) a conexão pode cair por até ~10 s.
    for attempt in range(tries):
        try:
            return requests.get(url, proxies=proxies, timeout=15)
        except requests.RequestException:
            if attempt == tries - 1:
                raise
            time.sleep(3)
    raise RuntimeError("unreachable")


if __name__ == "__main__":
    print(get_with_retry("https://api.ipify.org?format=json").json())
