import { notFound } from 'next/navigation';
import { site } from '../../lib/site';
import Contact from './ContactForm';

export const metadata = site.hideBoardUntilLive ? { alternates: { canonical: '/contact' } } : {};

export default function ContactPage() {
  if (!site.contactLive) notFound();
  return <Contact />;
}
