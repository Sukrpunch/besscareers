'use client';

import { FormEvent, useState } from 'react';
import { site } from '../../lib/site';

export default function Contact() {
  const [submitted, setSubmitted] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  async function handleSubmit(e: FormEvent<HTMLFormElement>) {
    e.preventDefault();
    setLoading(true);
    setError('');
    setSubmitted(false);
    const form = e.currentTarget;
    
    const formData = new FormData(form);
    const data = {
      name: formData.get('name'),
      email: formData.get('email'),
      message: formData.get('message'),
      website: formData.get('website') || '',
    };

    try {
      const res = await fetch('/api/contact', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(data),
      });
      if (!res.ok) throw new Error((await res.json().catch(() => ({}))).error || 'We could not send your message.');
      setSubmitted(true);
      form.reset();
    } catch (error) {
      setError(error instanceof Error ? error.message : 'We could not send your message.');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div style={{ fontFamily: 'system-ui, -apple-system, sans-serif' }}>
      <section style={{ padding: '60px 20px', maxWidth: '900px', margin: '0 auto' }}>
        <h1 style={{ fontSize: '36px', fontWeight: 'bold', marginBottom: '32px' }}>Contact Us</h1>

        <div style={{ color: '#475569', lineHeight: '1.8', fontSize: '16px' }}>
          <p style={{ marginBottom: '32px' }}>
            Have questions about {site.name}? Fill out the form below{site.hideBoardUntilLive ? ' to send us a message.' : " and we'll get back to you within 24 hours."}
          </p>

          {error && (
            <div role="alert" style={{ backgroundColor: '#fef2f2', border: '1px solid #fecaca', padding: '16px', borderRadius: '8px', marginBottom: '32px', color: '#991b1b' }}>
              {error}
            </div>
          )}

          {submitted && (
            <div style={{ backgroundColor: site.accentSoft, border: `1px solid ${site.accentBorder}`, padding: '16px', borderRadius: '8px', marginBottom: '32px', color: site.accentDark }}>
              ✓ Thank you! We've received your message{site.hideBoardUntilLive ? '.' : ' and will respond within 24 hours.'}
            </div>
          )}

          <form onSubmit={handleSubmit} style={{ backgroundColor: '#f8fafc', padding: '32px', borderRadius: '8px', marginBottom: '32px' }}>
            <div style={{ marginBottom: '24px' }}>
              <label style={{ display: 'block', fontWeight: 'bold', marginBottom: '8px', color: '#0f172a' }}>
                Name
              </label>
              <input
                type="text"
                name="name"
                required
                style={{
                  width: '100%',
                  padding: '12px',
                  border: '1px solid #cbd5e1',
                  borderRadius: '6px',
                  fontSize: '16px',
                  fontFamily: 'inherit',
                }}
              />
            </div>

            <div style={{ marginBottom: '24px' }}>
              <label style={{ display: 'block', fontWeight: 'bold', marginBottom: '8px', color: '#0f172a' }}>
                Email
              </label>
              <input
                type="email"
                name="email"
                required
                style={{
                  width: '100%',
                  padding: '12px',
                  border: '1px solid #cbd5e1',
                  borderRadius: '6px',
                  fontSize: '16px',
                  fontFamily: 'inherit',
                }}
              />
            </div>

            <div style={{ marginBottom: '24px' }}>
              <label style={{ display: 'block', fontWeight: 'bold', marginBottom: '8px', color: '#0f172a' }}>
                Message
              </label>
              <textarea
                name="message"
                required
                rows={6}
                style={{
                  width: '100%',
                  padding: '12px',
                  border: '1px solid #cbd5e1',
                  borderRadius: '6px',
                  fontSize: '16px',
                  fontFamily: 'inherit',
                  resize: 'vertical',
                }}
              />
            </div>

            {/* Honeypot field — hidden from real users, catches bots */}
            <input
              type="text"
              name="website"
              style={{ display: 'none' }}
              tabIndex={-1}
              autoComplete="off"
            />

            <button
              type="submit"
              disabled={loading}
              style={{
                backgroundColor: site.accent,
                color: 'white',
                fontWeight: 'bold',
                padding: '12px 24px',
                borderRadius: '6px',
                border: 'none',
                cursor: loading ? 'not-allowed' : 'pointer',
                opacity: loading ? 0.5 : 1,
                fontSize: '16px',
              }}
            >
              {loading ? 'Sending...' : 'Send Message'}
            </button>
          </form>

          {!(site.hideBoardUntilLive && !site.boardLive) && (
          <div style={{ backgroundColor: '#f8fafc', padding: '32px', borderRadius: '8px', marginBottom: '32px' }}>
            <h2 style={{ fontSize: '20px', fontWeight: 'bold', marginBottom: '16px' }}>For Job Postings & Recruiting</h2>
            <p style={{ marginBottom: '16px' }}>
              Visit{' '}
              <a href={site.board.url} target="_blank" rel="noopener noreferrer" style={{ color: site.accent, textDecoration: 'underline', fontWeight: 'bold' }}>
                {site.board.name}.com
              </a>
              {' '}to post jobs or find {site.industryShort} {site.audienceNoun}.
            </p>
          </div>
          )}
        </div>
      </section>
    </div>
  );
}
