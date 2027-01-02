import { site } from '../../../lib/site';

// Delivered through Resend. BESScareers sends from bessjobs.com; every other careers site from the shared Intragentic mailbox.
const FROM = `${site.name} contact form <${site.id === 'bess' ? 'noreply@bessjobs.com' : 'hello@intragentic.com'}>`;
const recent = new Map<string, number[]>(); // per server instance: 5 messages / IP / hour

export async function POST(request: Request) {
  try {
    const { name, email, message, website } = await request.json();

    // Honeypot: real visitors never fill this hidden field
    if (website && String(website).trim() !== '') {
      return Response.json({ error: 'Invalid submission' }, { status: 400 });
    }
    if (
      typeof name !== 'string' || typeof email !== 'string' || typeof message !== 'string' ||
      !name.trim() || !message.trim() || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email.trim()) ||
      name.length > 200 || email.length > 200 || message.length > 5000
    ) {
      return Response.json({ error: 'Please enter your name, a valid email and a message.' }, { status: 400 });
    }

    const ip = request.headers.get('x-forwarded-for')?.split(',')[0].trim() || 'unknown';
    const hits = (recent.get(ip) || []).filter((t) => t > Date.now() - 3600_000);
    if (hits.length >= 5) {
      return Response.json({ error: 'Too many messages. Please try again in an hour.' }, { status: 429 });
    }
    recent.set(ip, [...hits, Date.now()]);

    const key = process.env.RESEND_API_KEY;
    const to = process.env.CONTACT_TO;
    if (!key || !to) throw new Error('RESEND_API_KEY or CONTACT_TO is not set');

    const res = await fetch('https://api.resend.com/emails', {
      method: 'POST',
      headers: { Authorization: `Bearer ${key}`, 'Content-Type': 'application/json' },
      body: JSON.stringify({
        from: FROM,
        to: [to],
        reply_to: email.trim(),
        subject: `${site.name} contact: ${name.trim().replace(/\s+/g, ' ')}`,
        text: `From: ${name.trim()} <${email.trim()}>\n\n${message.trim()}`,
      }),
    });
    if (!res.ok) throw new Error(`Resend ${res.status}: ${await res.text()}`);

    return Response.json({ success: true });
  } catch (error) {
    console.error(`${site.name} contact form error:`, error);
    return Response.json({ error: 'We could not send your message. Please try again later.' }, { status: 500 });
  }
}
