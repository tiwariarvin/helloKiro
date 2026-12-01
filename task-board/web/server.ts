import { readFileSync } from "fs";
import { join } from "path";

const API_URL = process.env.API_URL ?? "http://task-api:8001";
const PORT = Number(process.env.PORT ?? 3000);

Bun.serve({
  port: PORT,
  async fetch(req) {
    const url = new URL(req.url);

    // Proxy /api/* → FastAPI
    if (url.pathname.startsWith("/api/")) {
      const upstream = API_URL + url.pathname.replace("/api", "") + url.search;
      const proxied = new Request(upstream, {
        method: req.method,
        headers: req.headers,
        body: req.method !== "GET" && req.method !== "DELETE" ? req.body : undefined,
      });
      return fetch(proxied);
    }

    // Serve index.html for everything else
    const html = readFileSync(join(import.meta.dir, "index.html"), "utf8");
    return new Response(html, { headers: { "Content-Type": "text/html" } });
  },
});

console.log(`Task Board running on http://0.0.0.0:${PORT}`);
