import { site } from '../../lib/site';

export const metadata = {
  title: `Terms of Service - ${site.name}`,
  description: `Terms of service for ${site.name}`,
  ...(site.hideBoardUntilLive ? { alternates: { canonical: '/terms' } } : {}),
};

export default function Terms() {
  return (
    <div style={{ fontFamily: 'system-ui, -apple-system, sans-serif' }}>
      <section style={{ padding: '60px 20px', maxWidth: '900px', margin: '0 auto' }}>
        <h1 style={{ fontSize: '36px', fontWeight: 'bold', marginBottom: '32px' }}>Terms of Service</h1>

        <div style={{ color: '#475569', lineHeight: '1.8', fontSize: '16px' }}>
          <p style={{ marginBottom: '24px' }}>
            <strong>Last Updated: April 2026</strong>
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>1. Acceptance of Terms</h2>
          <p style={{ marginBottom: '24px' }}>
            By accessing and using {site.name}, you accept and agree to be bound by the terms and provision of this agreement.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>2. Use License</h2>
          <p style={{ marginBottom: '16px' }}>
            Permission is granted to temporarily download one copy of the materials (information or software) on {site.name} for personal, non-commercial transitory viewing only. This is the grant of a license, not a transfer of title.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>3. Disclaimer</h2>
          <p style={{ marginBottom: '24px' }}>
            The materials on {site.name} are provided on an 'as is' basis. {site.name} makes no warranties, expressed or implied, and hereby disclaims and negates all other warranties including, without limitation, implied warranties or conditions of merchantability, fitness for a particular purpose, or non-infringement of intellectual property or other violation of rights.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>4. Limitations</h2>
          <p style={{ marginBottom: '24px' }}>
            In no event shall {site.name} or its suppliers be liable for any damages (including, without limitation, damages for loss of data or profit, or due to business interruption) arising out of the use or inability to use the materials on {site.name}.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>5. Accuracy of Materials</h2>
          <p style={{ marginBottom: '24px' }}>
            The materials appearing on {site.name} could include technical, typographical, or photographic errors. {site.name} does not warrant that any of the materials on the site are accurate, complete, or current.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>6. Links</h2>
          <p style={{ marginBottom: '24px' }}>
            {site.name} has not reviewed all of the sites linked to its website and is not responsible for the contents of any such linked site. The inclusion of any link does not imply endorsement by {site.name} of the site. Use of any such linked website is at the user's own risk.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>7. Modifications</h2>
          <p style={{ marginBottom: '24px' }}>
            {site.name} may revise these terms of service for the website at any time without notice. By using this website, you are agreeing to be bound by the then current version of these terms of service.
          </p>

          <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginTop: '32px', marginBottom: '16px' }}>8. Governing Law</h2>
          <p style={{ marginBottom: '24px' }}>
            These terms and conditions are governed by and construed in accordance with the laws of the United States, and you irrevocably submit to the exclusive jurisdiction of the courts in that location.
          </p>
        </div>
      </section>
    </div>
  );
}
