import type { Metadata } from 'next';
import './globals.css';
import { GoogleAnalytics } from './components/GoogleAnalytics';
import { site, baseUrl } from '../lib/site';

const siteTitle = `${site.name} — ${site.industryLong} Careers`;
const hideBoard = !site.boardLive && !!site.hideBoardUntilLive;
// Long brand names need a smaller nav on phones (see .nav-long in globals.css).
const longBrand = (site.brandA + site.brandB).length > 14;

export const metadata: Metadata = {
  metadataBase: new URL(baseUrl),
  alternates: { canonical: '/' },
  title: siteTitle,
  description: site.metaDescription,
  ...(site.favicon ? { icons: { icon: site.favicon, apple: site.appleIcon } } : {}),
  openGraph: {
    title: siteTitle,
    description: site.metaDescription,
    type: 'website',
  },
};

function BrandMark({ size, radius, fontSize }: { size: number; radius: string; fontSize: string }) {
  if (site.logo) return <img src={site.logo} alt="" width={size} height={size} />;
  return (
    <div style={{ backgroundColor: site.accent, width: size, height: size, borderRadius: radius, display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize }}>
      {site.icon}
    </div>
  );
}

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <head>
        <meta charSet="utf-8" />
        <meta name="viewport" content="width=device-width, initial-scale=1" />
        {/* Legacy duplicates; per-page metadata covers these on newer sites */}
        {site.id === 'bess' && (
        <>
        <meta name="description" content={site.metaDescription} />
        <meta property="og:title" content={siteTitle} />
        <meta property="og:description" content={site.metaDescription} />
        <meta property="og:type" content="website" />
        </>
        )}
      </head>
      <body style={{ margin: 0, padding: 0, fontFamily: 'system-ui, -apple-system, sans-serif', backgroundColor: 'white', color: '#1e293b' }}>
        <GoogleAnalytics />
        {/* Navigation */}
        <nav className={longBrand ? 'nav-long' : undefined} style={{ borderBottom: '1px solid #e2e8f0', backgroundColor: 'white', position: 'sticky', top: 0, zIndex: 100 }}>
          <div style={{ maxWidth: '1200px', margin: '0 auto', paddingLeft: '20px', paddingRight: '20px', paddingTop: '16px', paddingBottom: '16px', display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
            <a href="/" style={{ fontSize: '24px', fontWeight: 'bold', textDecoration: 'none', color: '#0f172a', display: 'flex', alignItems: 'center', gap: '12px' }}>
              <BrandMark size={40} radius="8px" fontSize="24px" />
              <div className={longBrand ? 'nav-brand' : undefined}>
                <span style={{ color: '#0f172a' }}>{site.brandA}</span><span style={{ color: site.accent }}>{site.brandB}</span>
              </div>
            </a>
            <div style={{ display: 'flex', gap: '24px', alignItems: 'center' }}>
              <a href="/" className={longBrand ? 'nav-home' : undefined} style={{ color: '#64748b', textDecoration: 'none', fontSize: '16px' }}>
                Home
              </a>
              <a href="/#articles" style={{ color: '#64748b', textDecoration: 'none', fontSize: '16px' }}>
                Guides
              </a>
            </div>
          </div>
        </nav>

        {/* Main Content */}
        <main>
          {children}
        </main>

        {/* Footer */}
        <footer style={{ borderTop: '1px solid #e2e8f0', backgroundColor: '#f8fafc', paddingTop: '48px', paddingBottom: '48px', marginTop: '80px' }}>
          <div style={{ maxWidth: '1200px', margin: '0 auto', paddingLeft: '20px', paddingRight: '20px' }}>
            {/* Footer Links Grid */}
            <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '48px', marginBottom: '48px' }}>
              {/* Brand Section */}
              <div>
                <div style={{ display: 'flex', alignItems: 'center', gap: '12px', marginBottom: '16px' }}>
                  <BrandMark size={36} radius="6px" fontSize="20px" />
                  <p style={{ fontSize: '18px', fontWeight: 'bold', margin: 0, color: '#0f172a' }}>
                    <span style={{ color: '#0f172a' }}>{site.brandA}</span><span style={{ color: site.accent }}>{site.brandB}</span>
                  </p>
                </div>
                <p style={{ color: '#64748b', lineHeight: '1.6', fontSize: '14px' }}>
                  {site.footerBlurb}
                </p>
              </div>

              {/* Quick Links */}
              <div>
                <h4 style={{ fontSize: '14px', fontWeight: 'bold', textTransform: 'uppercase', color: '#0f172a', marginBottom: '16px', letterSpacing: '0.05em' }}>
                  Navigation
                </h4>
                <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
                  <li style={{ marginBottom: '8px' }}>
                    <a href="/" style={{ color: '#64748b', textDecoration: 'none', fontSize: '14px' }}>
                      Home
                    </a>
                  </li>
                  <li style={{ marginBottom: '8px' }}>
                    <a href="/#articles" style={{ color: '#64748b', textDecoration: 'none', fontSize: '14px' }}>
                      Career Guides
                    </a>
                  </li>
                </ul>
              </div>

              {/* External */}
              {!hideBoard && (
              <div>
                <h4 style={{ fontSize: '14px', fontWeight: 'bold', textTransform: 'uppercase', color: '#0f172a', marginBottom: '16px', letterSpacing: '0.05em' }}>
                  Jobs
                </h4>
                <ul style={{ listStyle: 'none', padding: 0, margin: 0 }}>
                  <li style={{ marginBottom: '8px' }}>
                    {site.boardLive ? (
                    <a href={site.board.url} style={{ color: '#64748b', textDecoration: 'none', fontSize: '14px' }} target="_blank" rel="noopener noreferrer">
                      {site.board.name} Job Board
                    </a>
                    ) : (
                    <span style={{ color: '#94a3b8', fontSize: '14px' }}>{site.board.name} Job Board (coming soon)</span>
                    )}
                  </li>
                  {site.board.companiesUrl && (
                  <li style={{ marginBottom: '8px' }}>

                    <a href={site.board.companiesUrl} style={{ color: '#64748b', textDecoration: 'none', fontSize: '14px' }} target="_blank" rel="noopener noreferrer">
                      Featured Companies
                    </a>
                  </li>
                  )}
                </ul>
              </div>
              )}
            </div>

            {/* Copyright & Bottom Links */}
            <div style={{ borderTop: '1px solid #e2e8f0', paddingTop: '32px' }}>
              <div style={{ display: 'flex', flexDirection: 'column', gap: '16px', alignItems: 'flex-start' }}>
                <p style={{ color: '#64748b', fontSize: '14px', margin: 0 }}>
                  {`© ${site.copyrightYear ?? 2026} `}{site.name}. {site.ecosystem}
                </p>
                <div style={{ display: 'flex', gap: '24px', flexWrap: 'wrap' }}>
                  <a href="/privacy" style={{ color: '#64748b', textDecoration: 'none', fontSize: '12px' }}>
                    Privacy Policy
                  </a>
                  <a href="/terms" style={{ color: '#64748b', textDecoration: 'none', fontSize: '12px' }}>
                    Terms of Service
                  </a>
                  {site.contactLive && (
                  <a href="/contact" style={{ color: '#64748b', textDecoration: 'none', fontSize: '12px' }}>
                    Contact
                  </a>
                  )}
                </div>
              </div>
            </div>
          </div>
        </footer>
      </body>
    </html>
  );
}
