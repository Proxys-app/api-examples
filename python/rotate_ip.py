"""Troca o IP do Proxy Móvel pela API e espera o IP novo valer.

Uso:
    pip install requests
    export PROXYS_ROTATE_TOKEN="..."   # token de rotação (Meu painel -> APIs)
    export PROXYS_API_TOKEN="..."      # token de API (Meu painel -> APIs)
    python rotate_ip.py
"""
import os
import time

import requests

BASE = "https://proxys.app/api/public"
ROTATE_TOKEN = os.environ["PROXYS_ROTATE_TOKEN"]
API_TOKEN = os.environ["PROXYS_API_TOKEN"]


def current_ip() -> dict:
    # Limite: 1 chamada a cada 3 s por token.
    return requests.get(f"{BASE}/current-ip/{API_TOKEN}", timeout=30).json()


def rotate() -> dict:
    # Limite: 1 troca por minuto por proxy (somando o botão do painel).
    r = requests.get(f"{BASE}/rotate/{ROTATE_TOKEN}", timeout=30)
    r.raise_for_status()
    return r.json()


if __name__ == "__main__":
    before = current_ip()
    print("IP atual:", before.get("currentIp"))
    print(rotate())
    for _ in range(10):
        time.sleep(5)
        info = current_ip()
        if info.get("ok") and info.get("changed"):
            print("IP novo:", info["currentIp"])
            break
    else:
        print("O IP ainda não mudou; confira o estado em /proxy-status.")
