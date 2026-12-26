/* ================================================================
   FORM DELIVERY — shared by the Trial Class and Contact forms.
   Submissions are emailed to rhythmpunjabfolk@gmail.com through
   Web3Forms (https://web3forms.com). Create an access key there with
   that email address and paste it below. The key is safe to publish.
   Left empty, the forms open the visitor's email app instead.
   ================================================================ */
const WEB3FORMS_KEY = "7da1ee96-8df6-4db5-ba18-e78626b58dc1";
const FORM_TO_EMAIL = "rhythmpunjabfolk@gmail.com";

/* Sends one form. Returns "sent", "failed" or "mailto" (no key set). */
async function rpSend(subject, fields, honeypot) {
  if (honeypot) return "sent"; /* a bot filled the hidden field: pretend it worked */
  if (!WEB3FORMS_KEY) {
    const body = Object.entries(fields).map(([k, v]) => `${k}: ${v}`).join("\n");
    location.href = "mailto:" + FORM_TO_EMAIL + "?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
    return "mailto";
  }
  try {
    const r = await fetch("https://api.web3forms.com/submit", {
      method: "POST",
      headers: { "Content-Type": "application/json", "Accept": "application/json" },
      body: JSON.stringify({ access_key: WEB3FORMS_KEY, subject, from_name: "Rhythm Punjab website", ...fields })
    });
    const j = await r.json().catch(() => ({}));
    return r.ok && j.success !== false ? "sent" : "failed";
  } catch (e) {
    return "failed";
  }
}
