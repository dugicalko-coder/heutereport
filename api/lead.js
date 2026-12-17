// Leitet Anfragen aus den Lead-Formularen per E-Mail weiter (über FormSubmit).
// Empfänger kommt aus der Umgebungsvariable LEAD_EMAIL, steht also nicht im HTML.
module.exports = async (req, res) => {
  if (req.method !== 'POST') return res.status(405).json({ ok: false });
  let b = req.body || {};
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch { b = {}; } }
  const s = v => String(v || '').slice(0, 2000).trim();
  if (s(b.website)) return res.status(200).json({ ok: true }); // Honeypot
  const name = s(b.name), email = s(b.email), phone = s(b.phone), msg = s(b.message);
  const topic = s(b.topic), page = s(b.page), plz = s(b.plz);
  if (!name || !/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email) || b.consent !== true)
    return res.status(400).json({ ok: false, error: 'Bitte Name, gültige E-Mail und Zustimmung angeben.' });
  const to = process.env.LEAD_EMAIL;
  if (!to) return res.status(500).json({ ok: false, error: 'Empfänger nicht konfiguriert.' });
  try {
    const r = await fetch('https://formsubmit.co/ajax/' + encodeURIComponent(to), {
      method: 'POST',
      headers: { 'Content-Type': 'application/json', Accept: 'application/json', Origin: 'https://heutereport.at', Referer: 'https://heutereport.at/' },
      body: JSON.stringify({
        _subject: 'Neue Anfrage heutereport.at: ' + (topic || 'Allgemein'),
        _template: 'table', _captcha: 'false', _replyto: email,
        Thema: topic, Name: name, 'E-Mail': email, Telefon: phone, PLZ: plz, Nachricht: msg,
        Seite: page, Zustimmung: 'Ja (DSGVO, ' + new Date().toISOString() + ')'
      })
    });
    const j = await r.json().catch(() => ({}));
    if (!r.ok || String(j.success) === 'false') return res.status(502).json({ ok: false, error: 'Versand fehlgeschlagen.', detail: j.message });
    return res.status(200).json({ ok: true });
  } catch (e) {
    return res.status(502).json({ ok: false, error: 'Versand fehlgeschlagen.' });
  }
};
