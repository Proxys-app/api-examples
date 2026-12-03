// Requisição pelo Proxy Móvel da proxys.app com fetch + undici (Node 18+).
//
// Uso:
//   npm install undici
//   PROXY_URL="https://usuario:senha@host:porta" node proxy.mjs
//
// A URL completa fica em Meu painel -> Como usar.
import { ProxyAgent, fetch } from "undici";

const dispatcher = new ProxyAgent(process.env.PROXY_URL);

async function getWithRetry(url, tries = 3) {
  // Durante a troca automática de IP (a cada ~5 min) a conexão pode cair por até ~10 s.
  for (let attempt = 1; ; attempt++) {
    try {
      return await fetch(url, { dispatcher, signal: AbortSignal.timeout(15_000) });
    } catch (err) {
      if (attempt >= tries) throw err;
      await new Promise((r) => setTimeout(r, 3_000));
    }
  }
}

const res = await getWithRetry("https://api.ipify.org?format=json");
console.log(await res.json());
