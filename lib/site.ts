// Single source of truth for per-site branding/copy. One codebase, many deployments:
// each Vercel project sets SITE=<id> (default: bess). next.config.js exposes it as NEXT_PUBLIC_SITE.
import path from 'path';

export interface SiteConfig {
  id: string;
  name: string;            // "BESScareers"
  brandA: string;          // "BESS"
  brandB: string;          // "careers"
  icon: string;            // emoji/glyph used when there is no logo image
  logo?: string;           // square mark in /public; replaces the icon tile
  favicon?: string;
  appleIcon?: string;
  boardLive: boolean;      // false = the job board shows as "coming soon"
  contactLive: boolean;    // false = no contact form until it actually delivers mail
  host: string;            // canonical host, no protocol
  contactEmail: string;
  contentDir: string;      // relative to project root
  accent: string;          // primary brand colour
  accentLight: string;     // on-dark highlight
  accentSoft: string;      // on-accent subtext
  accentBorder: string;
  accentDark: string;
  industryShort: string;   // "BESS"
  industryLong: string;    // "Battery Energy Storage"
  audienceNoun: string;    // "Professionals"
  metaDescription: string;
  footerBlurb: string;
  ecosystem: string;       // "Part of the BESS ecosystem."
  hero: { line1: string; line2: string; sub: string };
  stats: { value: string; label: string }[]; // guide-count stat is appended automatically
  ctaHeading: string;
  ctaSub: string;
  board: { name: string; url: string; companiesUrl?: string };
  articleCtaSub: (role: string) => string;
  redirects: { source: string; destination: string }[];
}

const bess: SiteConfig = {
  id: 'bess',
  name: 'BESScareers',
  brandA: 'BESS',
  brandB: 'careers',
  icon: '⚡',
  boardLive: true,
  contactLive: true,
  host: 'www.besscareers.com',
  contactEmail: 'hello@besscareers.com',
  contentDir: 'content',
  accent: '#16a34a',
  accentLight: '#4ade80',
  accentSoft: '#dcfce7',
  accentBorder: '#86efac',
  accentDark: '#166534',
  industryShort: 'BESS',
  industryLong: 'Battery Energy Storage',
  audienceNoun: 'Professionals',
  metaDescription: 'Find BESS careers, master industry skills, and earn $100K–$200K+. Your guide to the future of energy storage.',
  footerBlurb: 'Career guides and salary benchmarks for Battery Energy Storage professionals.',
  ecosystem: 'Part of the BESS ecosystem.',
  hero: {
    line1: 'Master BESS.',
    line2: 'Build Your Future.',
    sub: 'Deep career guides for Battery Energy Storage Professionals. Learn the skills that command $100K–$200K+.',
  },
  stats: [
    { value: '$150K+', label: 'Average salary for specialized BESS roles' },
    { value: '40%+ CAGR', label: 'BESS market growth through 2030' },
  ],
  ctaHeading: 'Ready to Build Your BESS Career?',
  ctaSub: 'Master the skills that command premium salaries in energy storage.',
  board: { name: 'BESSjobs', url: 'https://www.bessjobs.com', companiesUrl: 'https://www.bessjobs.com/companies' },
  articleCtaSub: (role) => `Explore ${role} roles on BESSjobs and join the energy storage revolution.`,
  redirects: [
    // Renamed 2026-10-02: guide is now "BESS Project Manager". Keep old inbound links/SEO alive.
    { source: '/bess-project-lifecycle', destination: '/bess-project-manager' },
  ],
};

const ccus: SiteConfig = {
  id: 'ccus',
  name: 'CCUScareers',
  brandA: 'CCUS',
  brandB: 'careers',
  icon: '🌍',
  logo: '/brand/ccus/icon-192.png',
  favicon: '/brand/ccus/icon-32.png',
  appleIcon: '/brand/ccus/apple-touch-icon.png',
  boardLive: false,
  contactLive: false,
  host: 'www.ccuscareers.com',
  contactEmail: 'hello@ccuscareers.com',
  contentDir: 'sites/ccus/content',
  accent: '#0d9488',
  accentLight: '#2dd4bf',
  accentSoft: '#ccfbf1',
  accentBorder: '#5eead4',
  accentDark: '#115e59',
  industryShort: 'CCUS',
  industryLong: 'Carbon Capture, Utilization & Storage',
  audienceNoun: 'professionals',
  metaDescription: 'Career guides for carbon capture, utilization and storage (CCUS) professionals. Learn the roles, skills and certifications driving the industry.',
  footerBlurb: 'Career guides for Carbon Capture, Utilization & Storage professionals.',
  ecosystem: 'Part of the CCUS ecosystem.',
  hero: {
    line1: 'Master CCUS.',
    line2: 'Build Your Future.',
    sub: 'Deep career guides for Carbon Capture, Utilization & Storage professionals.',
  },
  // 45Q rates for qualifying projects. Salary stat added once Shep supplies benchmarks.
  stats: [
    { value: '$85/t', label: '45Q tax credit per tonne of CO₂ captured and stored, for qualifying projects' },
    { value: '$180/t', label: '45Q tax credit per tonne for qualifying direct air capture with storage' },
  ],
  ctaHeading: 'Ready to Build Your CCUS Career?',
  ctaSub: 'Find the roles driving carbon capture and storage.',
  board: { name: 'CCUSjobs', url: 'https://www.ccusjobs.com' },
  articleCtaSub: (role) => `Explore ${role} roles on CCUSjobs and join the carbon management industry.`,
  redirects: [],
};

const SITES: Record<string, SiteConfig> = { bess, ccus };

export function getSite(): SiteConfig {
  const id = process.env.NEXT_PUBLIC_SITE || process.env.SITE || 'bess';
  const site = SITES[id];
  if (!site) throw new Error(`Unknown SITE "${id}". Known: ${Object.keys(SITES).join(', ')}`);
  return site;
}

export const site = getSite();
export const baseUrl = `https://${site.host}`;
export const contentPath = () => path.join(process.cwd(), site.contentDir);
export { SITES };
