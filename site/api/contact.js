export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });

  const { name, phone, message } = req.body;
  if (!name || !phone) return res.status(400).json({ error: 'Name and phone are required' });

  const BREVO_API_KEY = process.env.BREVO_API_KEY;

  try {
    await fetch('https://api.brevo.com/v3/contacts', {
      method: 'POST',
      headers: {
        'accept': 'application/json',
        'content-type': 'application/json',
        'api-key': BREVO_API_KEY,
      },
      body: JSON.stringify({
        attributes: { FIRSTNAME: name, SMS: phone, ENQUIRY: message || '' },
        listIds: [2],
        updateEnabled: true,
      }),
    });

    await fetch('https://api.brevo.com/v3/smtp/email', {
      method: 'POST',
      headers: {
        'accept': 'application/json',
        'content-type': 'application/json',
        'api-key': BREVO_API_KEY,
      },
      body: JSON.stringify({
        sender: { name: 'D&M Recycling Website', email: 'info@dmrecycle.com' },
        to: [{ email: 'info@dmrecycle.com' }],
        subject: `New Enquiry from ${name}`,
        htmlContent: `
          <h2 style="color:#C8922A;">New Website Enquiry</h2>
          <p><strong>Name:</strong> ${name}</p>
          <p><strong>Phone:</strong> ${phone}</p>
          <p><strong>Message:</strong> ${message || 'No message provided'}</p>
          <hr>
          <p style="color:#888;font-size:12px;">Received from dmrecycle.com contact form</p>
        `,
      }),
    });

    return res.status(200).json({ success: true });
  } catch (error) {
    console.error('Brevo error:', error);
    return res.status(500).json({ error: 'Failed to send enquiry' });
  }
}