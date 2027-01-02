const SITE = process.env.SITE || 'bess';

/** @type {import('next').NextConfig} */
const nextConfig = {
  pageExtensions: ['ts', 'tsx', 'mdx'],
  env: { NEXT_PUBLIC_SITE: SITE },
  async redirects() {
    // Per-site redirects live in lib/site.ts; mirrored here because next.config can't import TS.
    const byLocale = {
      bess: [
        // Renamed 2026-10-02: guide is now "BESS Project Manager". Keep old inbound links/SEO alive.
        { source: '/bess-project-lifecycle', destination: '/bess-project-manager', permanent: true },
      ],
      ccus: [],
      nuclear: [],
      gridtech: [],
      datacenter: [],
      robot: [],
    };
    return byLocale[SITE] || [];
  },
};

module.exports = nextConfig;
