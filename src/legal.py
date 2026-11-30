# Legal / policy pages required by Safepay (State Bank of Pakistan + card scheme rules).
# Each page: slug, short title, hero title HTML, subtitle, icon, sections [(heading, html_body)].
# Bodies are trusted HTML written here (not user input).
from data import SITE

N = SITE["legal_name"]
ADDR = SITE["reg_address"]
EM = f'<a href="mailto:{SITE["email"]}">{SITE["email"]}</a>'
PK = f'<a href="tel:{SITE["phone0"][1]}">{SITE["phone0"][0]}</a>'
INTL = ", ".join(f'<a href="tel:{p[1]}">{p[0]}</a> ({p[2]})' for p in (SITE["phone1"], SITE["phone2"], SITE["phone3"]))
UPDATED = "30 November 2026"

def ul(*items):
    return "<ul>" + "".join(f"<li>{i}</li>" for i in items) + "</ul>"

COMPANY = (f"<p><b>{N}</b> (&ldquo;SopnoTec&rdquo;, &ldquo;we&rdquo;, &ldquo;us&rdquo;) is a single member private limited company "
           f"incorporated in Pakistan with the Securities and Exchange Commission of Pakistan (SECP).</p>"
           + ul(f"Registered office and business address: {ADDR}",
                f"SECP Corporate Unique Identification No. (CUIN): {SITE['cuin']}",
                f"National Tax Number (NTN): {SITE['ntn']}",
                f"Email: {EM}", f"Phone (Pakistan): {PK}", f"International lines: {INTL}"))

CONTACT_LIST = ul(f"Email: {EM} (please put &ldquo;Complaint&rdquo; or &ldquo;Refund&rdquo; in the subject line)",
                  f"Phone / WhatsApp (Pakistan): {PK}",
                  f"International lines: {INTL}",
                  'Contact form: <a href="/contact">sopnotec.com/contact</a>',
                  f"Post or in person: {ADDR}",
                  f"Business hours: {SITE['hours']}")

LEGAL = [
 dict(slug="terms-and-conditions", short="Terms & Conditions", icon="shield",
  hero="Terms &amp; <span class='grad'>conditions.</span>",
  sub="The terms that apply when you use this website or buy our services.",
  desc="Terms and conditions for SopnoTec (SMC-Private) Limited services and payments.",
  sections=[
   ("About us", COMPANY),
   ("Acceptance of these terms", "<p>By using sopnotec.com, requesting a quote, signing a proposal or paying for any of our services, you agree to these Terms &amp; Conditions together with our "
    '<a href="/privacy-policy">Privacy Policy</a>, <a href="/refund-policy">Refund, Return &amp; Exchange Policy</a>, '
    '<a href="/shipping-and-cancellation">Service Delivery, Shipping &amp; Cancellation Policy</a> and '
    '<a href="/complaints">Complaint Handling Policy</a>. If you do not agree, please do not use the website or our services.</p>'),
   ("Our services", "<p>SopnoTec provides IT-enabled and business support services delivered online, including customer service and live chat representatives, "
    "bookkeeping (QuickBooks), CRM setup, ticketing desks, cold calling, campaign and digital marketing, Meta &amp; Google Ads management, "
    "social media management and WordPress development. The exact scope, deliverables, timelines and price of each engagement are set out in the "
    "quotation, proposal or invoice we send you, which forms part of these terms.</p><p>We do not sell or ship physical goods.</p>"),
   ("Prices and payment", ul(
    "Prices are quoted in Pakistani Rupees (PKR) or US Dollars (USD) as shown on your quotation or invoice. Any applicable taxes are shown separately.",
    "Services are billed either as a fixed project fee, per milestone, or as a monthly retainer for dedicated staff, as agreed in writing.",
    "Card and online payments are processed securely by our payment partner Safepay. SopnoTec never sees or stores your full card details.",
    "Work begins once payment (or the agreed advance) is confirmed. Monthly retainers are billed in advance for each billing cycle.",
    "Third-party costs you approve, such as advertising spend paid to Meta or Google, software licences or domain fees, are passed through at cost and are payable in addition to our fees.")),
   ("Your responsibilities", ul(
    "Give us accurate information and timely access to the accounts, tools and materials we need to do the work.",
    "Review deliverables and give feedback within the timelines agreed in your proposal.",
    "Make sure any content, data or brand material you provide is lawful and that you have the right to use it.")),
   ("Intellectual property", "<p>Once you have paid in full, you own the final deliverables we create specifically for you. We keep ownership of our pre-existing tools, templates and know-how, "
    "and may show non-confidential work in our portfolio unless you ask us not to.</p>"),
   ("Confidentiality", "<p>We keep your business information and customer data confidential and use it only to deliver the services you asked for. "
    "Our team members are bound by confidentiality obligations.</p>"),
   ("Refunds, cancellations and complaints", '<p>Refunds and exchanges are covered by our <a href="/refund-policy">Refund, Return &amp; Exchange Policy</a>, '
    'cancellations and delivery timelines by our <a href="/shipping-and-cancellation">Service Delivery, Shipping &amp; Cancellation Policy</a>, '
    'and complaints by our <a href="/complaints">Complaint Handling Policy</a>.</p>'),
   ("Limitation of liability", "<p>We deliver our services with reasonable skill and care. To the extent permitted by law, our total liability for any claim is limited to the amount you paid "
    "for the specific service the claim relates to. We are not liable for indirect losses, or for results that depend on third-party platforms (for example ad platform approvals or algorithm changes).</p>"),
   ("Suspension and termination", "<p>Either party may end an engagement as described in our cancellation policy. We may suspend services if payment is overdue or if a service would be used for anything unlawful.</p>"),
   ("Governing law", "<p>These terms are governed by the laws of the Islamic Republic of Pakistan. Any dispute that cannot be resolved through our complaint process is subject to the exclusive jurisdiction of the courts at Lahore.</p>"),
   ("Changes to these terms", f"<p>We may update these terms from time to time. The version published on this page applies to new orders from the date shown below. Last updated: {UPDATED}.</p>"),
   ("Contact", f"<p>{N}, {ADDR}. Email {EM}, phone {PK}.</p>"),
  ]),

 dict(slug="refund-policy", short="Refund & Return Policy", icon="shield",
  hero="Refund, return &amp; <span class='grad'>exchange policy.</span>",
  sub="When you can get your money back, and how quickly we process it.",
  desc="SopnoTec refund, return and exchange policy, including refund processing times.",
  sections=[
   ("Overview", f"<p>{N} sells services, not physical goods, so nothing is physically returned. This policy explains when a payment is refundable, when a service can be exchanged for another, "
    "and how long a refund takes.</p>"),
   ("Refund turnaround time", "<p><b>We respond to every refund request within 2 working days. Once a refund is approved, we process it within 7 working days</b> back to the original payment method "
    "(card, bank account or wallet used to pay). Your bank or card issuer may take a further 7 to 14 working days to show the credit on your statement. "
    "We email you a confirmation with the refund reference as soon as it is processed.</p>"),
   ("When you are entitled to a full refund", ul(
    "You cancel before we have started work on your order.",
    "We are unable to start or deliver the service you paid for.",
    "You were charged twice, or charged an amount different from your invoice. Duplicate or incorrect charges are always refunded in full.")),
   ("Partial refunds", ul(
    "If you cancel after work has started, we refund the amount for the work, milestones or days of service not yet delivered. Work already completed is charged.",
    "For monthly retainers (dedicated staff), you can cancel with 7 days&rsquo; notice before your next billing date and you will not be charged for the next cycle. "
    "If you cancel mid-cycle, the unused days of the current cycle are refunded on a pro rata basis.")),
   ("If you are not satisfied with a service", "<p>If a deliverable does not match what was agreed in your proposal, tell us within <b>7 days</b> of delivery. We will first fix or redo the work at no extra cost "
    "(up to two rounds of revisions). If we still cannot deliver what was agreed, we will refund the fee for that deliverable.</p>"),
   ("Exchanges", "<p>Instead of a refund, you may ask to move the unused value of your payment to a different SopnoTec service of equal or higher value (paying any difference). "
    "Exchange requests are confirmed within 2 working days.</p>"),
   ("Non-refundable items", ul(
    "Advertising spend already paid to Meta, Google or other ad platforms on your behalf.",
    "Third-party software licences, subscriptions, domains or hosting bought for you at your request.",
    "Services that have been fully delivered and accepted by you.")),
   ("How to request a refund", f"<p>Email {EM} with the subject &ldquo;Refund&rdquo;, or call {PK}. Please include your name, invoice number, payment date and the reason for your request. "
    'Complaints about a refund are handled under our <a href="/complaints">Complaint Handling Policy</a>.</p>'),
  ]),

 dict(slug="shipping-and-cancellation", short="Shipping & Cancellation", icon="clock",
  hero="Delivery, shipping &amp; <span class='grad'>cancellation.</span>",
  sub="How and when our services are delivered, and how to cancel an order.",
  desc="SopnoTec service delivery, shipping and order cancellation policy with timelines.",
  sections=[
   ("No physical shipping", f"<p>{N} provides digital and remote services only. Nothing is shipped by courier, so there are <b>no shipping charges, customs duties or delivery fees</b>, "
    "for customers in Pakistan or abroad.</p>"),
   ("How services are delivered", ul(
    "Work is delivered online: by email, shared folders (for example Google Drive), your own accounts and tools, or our project management workspace.",
    "Dedicated staff (customer service, live chat, bookkeeping and similar) work remotely inside your systems during the hours agreed in your proposal.",
    "We confirm delivery of each deliverable or milestone by email.")),
   ("Delivery timelines", ul(
    "<b>Local orders (Pakistan):</b> onboarding starts within 2 working days of payment confirmation.",
    "<b>International orders:</b> onboarding starts within 2 to 5 working days of payment confirmation, depending on time zone and the access we need.",
    "Project deliverables (for example a CRM setup or a WordPress website) are delivered on the dates in your proposal, typically 7 to 30 working days depending on scope.",
    "If a delay happens on our side we tell you in advance, and you may cancel the affected part of the order for a refund.")),
   ("Cancelling an order", ul(
    "You can cancel any order <b>before it is delivered</b>.",
    "<b>Before work starts:</b> cancel at any time for a full refund.",
    "<b>After work starts:</b> cancel at any time; you pay only for the work already delivered and the rest is refunded.",
    "<b>Monthly retainers:</b> give 7 days&rsquo; notice before the next billing date to stop the next cycle.",
    f"To cancel, email {EM} with the subject &ldquo;Cancel order&rdquo; or call {PK}.")),
   ("Cancellation timelines", "<p>We confirm every cancellation request in writing within <b>1 working day</b>. Any refund due is processed within 7 working days of the cancellation being confirmed, "
    'as described in our <a href="/refund-policy">Refund, Return &amp; Exchange Policy</a>.</p>'),
   ("Cancellation by SopnoTec", "<p>If we cannot deliver an order, we will cancel it, tell you the reason by email, and refund any amount paid for undelivered work within 7 working days.</p>"),
  ]),

 dict(slug="complaints", short="Complaint Handling", icon="chat",
  hero="Complaint <span class='grad'>handling.</span>",
  sub="How to raise a complaint, and how quickly we resolve it.",
  desc="SopnoTec customer complaint handling mechanism, contact details and resolution timelines.",
  sections=[
   ("Our commitment", f"<p>{N} takes every complaint seriously. If you are unhappy with our service, a payment, a refund or anything else, please tell us and we will put it right.</p>"),
   ("How to contact us", CONTACT_LIST),
   ("What to include", ul("Your name and contact details", "Your invoice or order number, if you have one", "What went wrong and when", "What outcome you would like")),
   ("How long it takes", ul(
    "<b>Acknowledgement:</b> within 24 hours (1 working day). You will receive a complaint reference number.",
    "<b>Resolution:</b> within 7 working days for most complaints.",
    "<b>Complex cases</b> (for example ones needing information from a bank or a third-party platform): within 15 working days. We update you at least every 3 working days until it is resolved.",
    'If the complaint results in a refund, it is processed within 7 working days of approval, as set out in our <a href="/refund-policy">Refund Policy</a>.')),
   ("Escalation", f"<p>If you are not satisfied with the outcome, reply to our response asking for escalation. Your complaint will be reviewed by the company&rsquo;s Chief Executive, "
    "who will send a final response within 5 working days.</p>"),
   ("Payment disputes", "<p>For questions about a card or online payment, please contact us first so we can resolve it quickly. You also keep any rights you have with your bank or card issuer.</p>"),
  ]),

 dict(slug="privacy-policy", short="Privacy Policy", icon="shield",
  hero="Privacy <span class='grad'>policy.</span>",
  sub="How we collect, use and protect your information.",
  desc="SopnoTec privacy policy: what personal data we collect, how we use it and your rights.",
  sections=[
   ("Who we are", COMPANY + f"<p>{N} is responsible for the personal data described in this policy. Questions can be sent to {EM}.</p>"),
   ("What we collect", ul(
    "<b>Contact and enquiry data:</b> your name, email, phone number, company and message when you use our contact form, subscribe to our newsletter, email or call us.",
    "<b>Client data:</b> billing name, address and invoice details when you buy a service, and any business information you share so we can deliver it.",
    "<b>Payment data:</b> payments are processed by our payment partner Safepay. We receive the payment status and reference, but never your full card number or CVV.",
    "<b>Technical data:</b> basic server logs (IP address, browser type, pages visited) kept by our hosting provider for security.")),
   ("How we use it", ul(
    "To reply to enquiries and send quotations.",
    "To deliver, invoice and support the services you buy.",
    "To process payments, refunds and complaints.",
    "To send our newsletter if you subscribed (you can unsubscribe at any time).",
    "To meet legal, tax and regulatory obligations in Pakistan.")),
   ("Who we share it with", "<p>We do not sell your personal data. We share it only with service providers who help us run the business, such as our payment processor (Safepay), "
    "website hosting (Vercel) and email provider (Hostinger), and with authorities when the law requires it. Each provider may only use your data to provide its service to us.</p>"),
   ("Cookies", "<p>This website does not use advertising or tracking cookies. Our payment partner may set cookies that are strictly necessary to process a payment securely.</p>"),
   ("How long we keep it", "<p>Enquiries are kept for up to 2 years. Client, invoice and payment records are kept for as long as Pakistani tax and company law requires (currently up to 6 years). "
    "Newsletter data is kept until you unsubscribe.</p>"),
   ("How we protect it", "<p>The website is served over HTTPS, access to client data is limited to the team members who need it, and our staff are bound by confidentiality obligations.</p>"),
   ("Your rights", f"<p>You can ask us for a copy of the personal data we hold about you, ask us to correct it, or ask us to delete it (unless we must keep it by law). Email {EM}; we reply within 7 working days.</p>"),
   ("Changes", f"<p>We may update this policy. The latest version is always on this page. Last updated: {UPDATED}.</p>"),
  ]),
]
