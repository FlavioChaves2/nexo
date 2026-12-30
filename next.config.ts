import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  poweredByHeader: false,
  // Há um package-lock.json solto na pasta do usuário; fixa a raiz neste projeto.
  outputFileTracingRoot: __dirname,
  // A imagem de cada loja é gerada na hora e lê as fontes e o ícone do disco: inclui esses arquivos na função.
  outputFileTracingIncludes: {
    "/loja/[username]/opengraph-image": [
      "./node_modules/@fontsource/sora/files/sora-latin-800-normal.woff",
      "./node_modules/@fontsource/manrope/files/manrope-latin-700-normal.woff",
      "./public/app/icon-192.png",
    ],
  },
  // Permite testar por um link temporário do Cloudflare Tunnel.
  allowedDevOrigins: ["*.trycloudflare.com"],
  // Proteções básicas do navegador: o site não abre dentro de outro (golpe de clique escondido),
  // não vaza o endereço completo para outros sites e não pede câmera/microfone.
  async headers() {
    return [
      {
        source: "/(.*)",
        headers: [
          { key: "X-Frame-Options", value: "DENY" },
          { key: "X-Content-Type-Options", value: "nosniff" },
          { key: "Referrer-Policy", value: "strict-origin-when-cross-origin" },
          { key: "Permissions-Policy", value: "camera=(), microphone=(), geolocation=()" },
        ],
      },
      // O service worker precisa vir sempre fresco, senão o app demora a pegar as atualizações.
      { source: "/limpeza-computador/kit/:path*", headers: [{ key: "Cache-Control", value: "public, max-age=31536000, immutable" }] },
      { source: "/historias-animadas/m/:path*", headers: [{ key: "Cache-Control", value: "public, max-age=604800" }] },
      { source: "/sw.js", headers: [{ key: "Cache-Control", value: "no-cache" }] },
      // Material dos divulgadores: só abre com o link, e o Google não guarda.
      { source: "/divulgadores-oyikbtkx/:path*", headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow, noarchive" }] },
      { source: "/divulgadores-oyikbtkx", headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow, noarchive" }] },
      { source: "/cv-pro-ba56bcbef8/:path*", headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow, noarchive" }] },
      { source: "/cv-pro-ba56bcbef8", headers: [{ key: "X-Robots-Tag", value: "noindex, nofollow, noarchive" }] },
    ];
  },
  async rewrites() {
    return { beforeFiles: [
      // 17/12: a raiz mostra a vitrine dos guias; o marketplace de jogos fica em /marketplace.
      { source: "/", destination: "/inicio/index.html" },
    ], afterFiles: [
      { source: "/atelie", destination: "/atelie/index.html" },
      { source: "/divulgadores-oyikbtkx", destination: "/divulgadores-oyikbtkx/index.html" },
      // Teste de 15/11: quem clica no anúncio já abre o guia (a página de entrada antiga foi renomeada para entrada.html, senão a Vercel a serve no lugar do guia).
      { source: "/curriculo-europeu", destination: "/curriculo-europeu/guia.html" },
      { source: "/curriculo-europeu/guia", destination: "/curriculo-europeu/guia.html" },
      { source: "/curriculo-europeu/pro", destination: "/curriculo-europeu/pro.html" },
      { source: "/cv-pro-ba56bcbef8", destination: "/cv-pro-ba56bcbef8/index.html" },
      { source: "/caderno-inclusao", destination: "/caderno-inclusao/index.html" },
      { source: "/kit-escolar", destination: "/kit-escolar/index.html" },
      { source: "/amigurumi", destination: "/amigurumi/index.html" },
      { source: "/amigurumi/oferta-especial", destination: "/amigurumi/oferta-especial.html" },
      { source: "/amigurumi/ultima-chance", destination: "/amigurumi/ultima-chance.html" },
      { source: "/futebol-kids", destination: "/futebol-kids/index.html" },
      { source: "/futebol-kids/oferta-especial", destination: "/futebol-kids/oferta-especial.html" },
      { source: "/futebol-kids/ultima-chance", destination: "/futebol-kids/ultima-chance.html" },
      { source: "/caderno-inclusao/politicas", destination: "/caderno-inclusao/politicas.html" },
      { source: "/expedicao", destination: "/expedicao/index.html" },
      { source: "/tabela-tecnico", destination: "/tabela-tecnico/index.html" },
{ source: "/tabela-tecnico/obrigado", destination: "/tabela-tecnico/obrigado/index.html" },
{ source: "/tabela-tecnico/obrigado/oferta-final", destination: "/tabela-tecnico/obrigado/oferta-final.html" },
{ source: "/tabela-tecnico/obrigado/final", destination: "/tabela-tecnico/obrigado/final.html" },
      { source: "/tabela-pintor", destination: "/tabela-pintor/index.html" },
      { source: "/limpeza-computador", destination: "/limpeza-computador/index.html" },
      { source: "/historias-animadas", destination: "/historias-animadas/index.html" },
      { source: "/ceia-natal", destination: "/ceia-natal/index.html" },
      { source: "/ceia-natal/janeiro", destination: "/ceia-natal/janeiro.html" },
      { source: "/ceia-natal/listas-janeiro", destination: "/ceia-natal/listas-janeiro.html" },
      { source: "/ceia-natal/obrigado", destination: "/ceia-natal/obrigado.html" },
      { source: "/ceia-natal/acesso-7k2q9x", destination: "/ceia-natal/acesso-7k2q9x/index.html" },
      { source: "/ceia-natal/anuncios-h7p3", destination: "/ceia-natal/anuncios-h7p3/index.html" },
      { source: "/ceia-natal/extra-doces-t9k3", destination: "/ceia-natal/extra-doces-t9k3/index.html" },
      { source: "/ceia-natal/extra-mesa-r2x6", destination: "/ceia-natal/extra-mesa-r2x6/index.html" },
      { source: "/ceia-natal/extra-anonovo-q4m8", destination: "/ceia-natal/extra-anonovo-q4m8/index.html" },
      { source: "/ceia-natal/janeiro-acesso-w5n8", destination: "/ceia-natal/janeiro-acesso-w5n8/index.html" },
      { source: "/ceia-natal/listas-acesso-p3v7", destination: "/ceia-natal/listas-acesso-p3v7/index.html" },
      { source: "/mx/acceso-tabla-k8v3qm", destination: "/mx/acceso-tabla-k8v3qm/index.html" },
      { source: "/mx/acceso-planes-r7w2hd", destination: "/mx/acceso-planes-r7w2hd/index.html" },
      { source: "/mx/acceso-textos-n5c9xt", destination: "/mx/acceso-textos-n5c9xt/index.html" },
      { source: "/mx/acceso-listas-j3f6bz", destination: "/mx/acceso-listas-j3f6bz/index.html" },
    ], fallback: [] };
  },
  experimental: {
    serverActions: { allowedOrigins: ["*.trycloudflare.com"], bodySizeLimit: "4mb" },
  },
};

export default nextConfig;
