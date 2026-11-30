# Generates index.html and the three service pages (workshop/, builder/, private-ai/)
# so the head, header, form and footer stay identical on every page.
# All page copy lives in this file: edit it here, then regenerate. Don't hand-edit the HTML.
# Usage, from the repo root:  python _build/gen.py
# (styles.css and site.js are edited directly; they are not generated.)
import sys, os, html

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.e9digital.co.uk'
OG_ALT = 'E9 Digital: helping your team become confident and secure AI experts'
SERVICES = [
    'AI Workshop – half day',
    'AI Workshop – full day',
    'AI Builder – 1 week',
    'AI Builder – 2 weeks',
    'Private AI & agents',
    'Not sure',
]
TICK = ('<span class="tick" aria-hidden="true"><svg viewBox="0 0 12 12" fill="none" stroke="currentColor" '
        'stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 6.2l2.3 2.3 4.7-5"/></svg></span>')
e = lambda s: html.escape(s, quote=False)


def head(title, desc, path, og_title):
    url = SITE + path
    return f'''<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#0e1013">
<meta name="color-scheme" content="dark">

<!-- Open Graph (LinkedIn, Slack, etc.) -->
<meta property="og:type" content="website">
<meta property="og:site_name" content="E9 Digital">
<meta property="og:locale" content="en_GB">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(og_title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/og-image.png">
<meta property="og:image:type" content="image/png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="627">
<meta property="og:image:alt" content="{OG_ALT}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(og_title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="twitter:image" content="{SITE}/og-image.png">
<meta name="twitter:image:alt" content="{OG_ALT}">

<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%230e1013'/%3E%3Ctext x='16' y='21.5' font-family='Arial,sans-serif' font-size='14' font-weight='700' fill='%237cc7b3' text-anchor='middle'%3EE9%3C/text%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<script src="/site.js" defer></script>
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
'''


def header(home, book='#contact'):
    # book: where "Book a call" goes. Pages without a form send it to the homepage form.
    p = '' if home else '/'
    brand = '#top' if home else '/'
    return f'''
<header class="site-header">
  <div class="wrap">
    <a class="brand" href="{brand}" aria-label="E9 Digital, home"><span class="brand-mark" aria-hidden="true"></span>E9 Digital</a>
    <nav class="nav" aria-label="Main">
      <ul class="nav-links">
        <li><a href="{p}#services">Services</a></li>
        <li><a href="{p}#about">About</a></li>
        <li><a href="{p}#contact">Contact</a></li>
      </ul>
      <a class="btn btn-primary btn-sm" href="{book}">Book a call</a>
    </nav>
  </div>
</header>
'''


def form(selected, intro=True):
    assert selected in SERVICES
    opts = '\n'.join(
        f'                <option value="{e(s)}"{" selected" if s == selected else ""}>{e(s)}</option>' for s in SERVICES)
    intro_html = INTRO + chr(10) if intro else ''
    return intro_html + f'''        <!-- Submissions go to Web3Forms, which emails them to the address registered against this access key.
             A Web3Forms access key is designed to sit in public HTML; it only lets people send to that inbox. -->
        <form class="form" id="contact-form" action="https://api.web3forms.com/submit" method="POST">
          <input type="hidden" name="access_key" value="7c6c4381-654d-4470-9a02-3e49eaf3080d">
          <input type="hidden" name="subject" id="cf-subject" value="New enquiry: {e(selected)}">
          <input type="hidden" name="from_name" value="E9 Digital Website">
          <input type="checkbox" name="botcheck" class="form-honeypot" tabindex="-1" autocomplete="off" aria-hidden="true">

          <div class="form-row">
            <div class="field">
              <label for="cf-name">Name</label>
              <input type="text" id="cf-name" name="name" autocomplete="name" required>
            </div>
            <div class="field">
              <label for="cf-company">Company <span class="optional">(optional)</span></label>
              <input type="text" id="cf-company" name="company" autocomplete="organization">
            </div>
          </div>
          <div class="form-row">
            <div class="field">
              <label for="cf-email">Email</label>
              <input type="email" id="cf-email" name="email" autocomplete="email" required>
            </div>
            <div class="field">
              <label for="cf-phone">Mobile <span class="optional">(optional)</span></label>
              <input type="tel" id="cf-phone" name="phone" autocomplete="tel" aria-describedby="cf-phone-hint">
              <p class="field-hint" id="cf-phone-hint">If you'd prefer a call.</p>
            </div>
          </div>
          <div class="field">
            <label for="cf-service">Service</label>
            <select id="cf-service" name="service">
{opts}
            </select>
          </div>
          <div class="field">
            <label for="cf-message">Message</label>
            <textarea id="cf-message" name="message" rows="4" required></textarea>
          </div>
          <div class="form-actions">
            <button type="submit" class="btn btn-primary" id="cf-submit">Send message</button>
            <p class="form-status" id="cf-status" role="status" aria-live="polite"></p>
          </div>
          <p class="form-privacy">Your details are only used to reply to your enquiry. <a href="/privacy/">Privacy notice</a></p>
        </form>'''


INTRO = '''        <p class="form-intro">Share a little about your business and what you'd like your team to achieve. Replies within one working day.</p>'''

FOOTER = '''
<footer class="site-footer">
  <div class="wrap">
    <ul class="footer-list">
      <li>&copy; 2026 E9 Digital</li>
      <li>Available in person or online</li>
      <li><a href="/privacy/">Privacy</a></li>
    </ul>
  </div>
</footer>
</body>
</html>
'''


def ticks(items):
    return '\n'.join(f'            <li>{TICK}<span>{e(i)}</span></li>' for i in items)


def option(name, meta, price, items, lead=None):
    lead_html = f'\n          <p class="option-lead">{e(lead)}</p>' if lead else ''
    price_html = f'\n          <p class="option-price">{e(price)}</p>' if price else ''
    return f'''        <li class="option">
          <h3>{e(name)}</h3>
          <p class="option-meta">{e(meta)}</p>{price_html}{lead_html}
          <ul class="ticks">
{ticks(items)}
          </ul>
        </li>'''


def enquiry_section(selected):
    return f'''
  <section class="section" id="contact" aria-labelledby="contact-title">
    <div class="wrap connect">
      <div>
        <h2 class="section-title" id="contact-title">Get in touch</h2>
{INTRO}
      </div>
      <div>
{form(selected, intro=False)}
      </div>
    </div>
  </section>
'''


def page_hero(title, lede, extra=''):
    return f'''
  <section class="page-hero" aria-labelledby="page-title">
    <div class="wrap">
      <p class="crumb"><a href="/#services">&larr; Services</a></p>
      <h1 id="page-title">{e(title)}</h1>
      <p class="page-lede">{e(lede)}</p>{extra}
    </div>
  </section>
'''


def write(rel, content):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(content)
    print('wrote', rel)


# ───────────────────────── Homepage ─────────────────────────
HOME_DESC = ('Most teams have only scratched the surface of AI. E9 Digital provides practical training and support '
             'that unlocks what it can really do for your business, without putting your information at risk.')


def card(href, chips, name, tagline, body, price):
    chip_html = '\n'.join(f'            <li class="chip">{e(c)}</li>' for c in chips)
    return f'''        <li class="service">
          <ul class="chips" aria-label="Format">
{chip_html}
          </ul>
          <h3><a class="card-link" href="{href}">{e(name)}</a></h3>
          <p class="service-tagline">{e(tagline)}</p>
          <p class="service-body">{e(body)}</p>
          <div class="service-foot">
            <p class="price">{e(price)}</p>
            <span class="card-arrow" aria-hidden="true">&rarr;</span>
          </div>
        </li>'''


home = head('E9 Digital | Practical AI training and support for businesses', HOME_DESC, '/',
            'E9 Digital | Helping your team become confident and secure AI experts') + header(True) + f'''
<main id="main">

  <!-- 1. Hero -->
  <section class="hero" id="top" aria-labelledby="hero-title">
    <div class="wrap hero-grid">
      <div>
        <h1 id="hero-title">Helping your team become confident and <span class="grad">secure AI experts</span>.</h1>
        <p class="hero-lede">Most teams have only scratched the surface of AI. E9 Digital provides practical training and support that unlocks what it can really do for your business, without putting your information at risk.</p>
        <div class="hero-actions">
          <a class="btn btn-primary" href="#contact">Book a 30-minute call</a>
          <a class="btn btn-secondary" href="#services">View services</a>
        </div>
      </div>

      <aside class="outcomes" aria-labelledby="outcomes-title">
        <h2 class="outcomes-title" id="outcomes-title">What changes for your team</h2>
        <ul class="outcomes-list">
{ticks(["Know which AI tools to use, and when", "Use AI on everyday work with confidence", "Keep company and customer information safe", "Build simple tools without waiting on developers"])}
        </ul>
      </aside>
    </div>
  </section>

  <!-- 2. Services: each whole card links to its page -->
  <section class="section" id="services" aria-labelledby="services-title">
    <div class="wrap">
      <h2 class="section-title" id="services-title">Services</h2>

      <ul class="services">
{card("/workshop/", ["Half day or full day", "In person or online"], "AI Workshop", "Get your whole team using AI well.",
      "A hands-on session built around your team's real work. Everyone leaves knowing which tools to use, how to get good results, and what information to keep out of them.",
      "From £1,250 + VAT")}
{card("/builder/", ["1 or 2 weeks", "In person or online"], "AI Builder programme", "Your team builds the tools your business needs.",
      "Guided training that takes your team from using chatbots to building secure tools of their own, including database and cloud basics. Everything they build belongs to you.",
      "Tailored quote")}
{card("/private-ai/", ["12 months' support"], "Private AI & agents", "Your own AI, under your control.",
      "A private AI workspace for your business, with your own team of AI agents handling the repetitive work. Designed around how you operate, with support for a year.",
      "Tailored quote")}
      </ul>
    </div>
  </section>

  <!-- 3. About + Contact -->
  <section class="section" id="contact" aria-labelledby="contact-title">
    <div class="wrap connect">
      <div id="about">
        <h2 class="section-title" id="contact-title">Get in touch</h2>
        <h3 class="about-heading">Experience and expertise</h3>
        <p class="about-text">E9 Digital brings years of experience designing secure technology across defence, the public sector and commercial organisations, with a track record of delivering results. That same expertise is now available to growing businesses that want to get more from AI.</p>
        <p class="about-note">Available in person or online.</p>
        <!--
          CASE STUDY SLOT (intentionally empty).
          A short case study card can go here later, under the About text.
        -->
      </div>

      <div>
{form("Not sure")}
      </div>
    </div>
  </section>

</main>
''' + FOOTER
write('index.html', home)

# ───────────────────────── /workshop/ ─────────────────────────
ws_note = '''
      <p class="note"><strong>Founding offer:</strong> the first three workshops are £850 + VAT (half day) or £1,500 + VAT (full day), in return for honest feedback and a short testimonial.</p>'''
workshop = head('AI Workshop | E9 Digital',
                'A hands-on AI workshop that gets your whole team using AI well, on your own work. Half day or full day, in person or online, for up to 12 people.',
                '/workshop/', 'AI Workshop | E9 Digital') + header(False) + '\n<main id="main">\n' + page_hero(
    'AI Workshop',
    'A hands-on session that gets your whole team using AI well, on your own work. Not a demo, not a lecture: your team leaves with tools set up for their actual jobs.',
    ws_note) + f'''
  <section class="section" aria-labelledby="before-title">
    <div class="wrap">
      <h2 class="section-title" id="before-title">Before the day</h2>
      <p class="section-intro">A short call with you, and a two-minute questionnaire for each attendee about their role and recurring tasks, so the session is built around your business.</p>
    </div>
  </section>

  <section class="section section-follow" aria-labelledby="options-title">
    <div class="wrap">
      <h2 class="section-title" id="options-title">Options</h2>
      <ul class="options" aria-label="Workshop options">
{option("Half day", "About 3.5 hours · Up to 12 people", "From £1,250 + VAT", [
    "What AI is good at, and what it isn't, in plain English",
    "Getting good results, practised on your own documents and tasks",
    "Using it safely: what never goes in, and how to check what comes out",
    "Everyone leaves with a prompt library for their role, two or three AI assistants set up for their repeat tasks, and a one-page guide to safe use",
    "Two weeks of follow-up support",
])}
{option("Full day", "Up to 12 people", "From £2,250 + VAT", [
    "Working with long documents, quotes and spreadsheets",
    "A written AI policy for your business, drafted together on the day",
    "A simple tool built live, so your team sees what's possible",
    "A 30-day rollout plan, plus a check-in call after 30 days",
], lead="Everything in the half day, plus:")}
      </ul>

      <div class="cta-row">
        <a class="btn btn-primary" href="#contact" data-service="AI Workshop – half day">Enquire about a workshop</a>
      </div>
    </div>
  </section>
''' + enquiry_section('AI Workshop – half day') + '\n</main>\n' + FOOTER
write('workshop/index.html', workshop)

# ───────────────────────── /builder/ ─────────────────────────
steps = ['Choose a real problem worth solving', 'Plan the tool together', 'Build it step by step with AI',
         'Make it safe and get it online: a proper database, cloud hosting, who can see what, backups, and a test copy before it goes live',
         'Launch it, and learn how to maintain and improve it']
steps_html = '\n'.join(f'        <li>{e(s)}</li>' for s in steps)
builder = head('AI Builder programme | E9 Digital',
               'Your team learns to build the tools your business needs, without hiring developers, working on a real problem from your business. 1 or 2 weeks, in person or online.',
               '/builder/', 'AI Builder programme | E9 Digital') + header(False) + '\n<main id="main">\n' + page_hero(
    'AI Builder programme',
    'Your team learns to build the tools your business needs, without hiring developers. They work on a real problem from your business and finish with a working, secure tool.') + f'''
  <section class="section" aria-labelledby="how-title">
    <div class="wrap">
      <h2 class="section-title" id="how-title">How it works</h2>
      <ol class="steps">
{steps_html}
      </ol>
    </div>
  </section>

  <section class="section section-follow" aria-labelledby="options-title">
    <div class="wrap">
      <h2 class="section-title" id="options-title">Options</h2>
      <ul class="options" aria-label="Programme options">
{option("1 week", "Up to 4 people", None, [
    "Five guided days, which can be spread over two to three weeks",
    "A working, secured tool built on your real problem",
    "Database basics: storing, organising and protecting your business data",
    "Cloud basics: putting tools online, keeping them running and keeping costs under control",
    "A playbook for building the next one",
])}
{option("2 weeks", "Up to 4 people", None, [
    "More advanced database and cloud skills, plus connecting tools together, automating tasks and stronger security",
    "A second week of hands-on practice: your team builds a second tool or extends the first",
    "Daily check-ins and two review sessions",
    "A final review of everything built, so it's safe to rely on",
], lead="Everything in the 1-week programme, plus:")}
      </ul>
      <p class="quote-line">Every programme is shaped around your team and the tool you want to build. Get in touch for a tailored quote.</p>
      <p class="small-line">Based on experience building and securing a real system for a UK trade business.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#contact" data-service="AI Builder – 1 week">Enquire about the programme</a>
      </div>
    </div>
  </section>
''' + enquiry_section('AI Builder – 1 week') + '\n</main>\n' + FOOTER
write('builder/index.html', builder)

# ───────────────────────── /private-ai/ ─────────────────────────
tiles = ['Weekly reports, written and sent for review', 'Sorting the inbox and flagging what matters',
         'Chasing unpaid invoices', 'Drafting quotes and proposals', 'Summarising meetings and actions',
         'Answering common customer questions']
tiles_html = '\n'.join(f'        <li>{e(t)}</li>' for t in tiles)
private = head('Private AI & agents | E9 Digital',
               'Your own AI, running inside your business and under your control: a private workspace your team can use safely, and AI agents taking on the repetitive work.',
               '/private-ai/', 'Private AI & agents | E9 Digital') + header(False) + '\n<main id="main">\n' + page_hero(
    'Private AI & agents',
    'Your own AI, running inside your business and under your control. A private workspace your team can use safely, and a team of AI agents taking on the repetitive work.') + f'''
  <section class="section" aria-labelledby="team-title">
    <div class="wrap">
      <h2 class="section-title" id="team-title">What an AI team can do</h2>
      <ul class="tiles">
{tiles_html}
      </ul>
    </div>
  </section>

  <section class="section section-follow" aria-labelledby="foundation-title">
    <div class="wrap">
      <h2 class="section-title" id="foundation-title">A foundation to build on</h2>
      <p class="foundation">Your private AI environment isn't a finished product. It's a secure foundation your business owns. With the training included, your team can go on to create new tools, assistants and automations whenever you need them, all inside an environment you control.</p>
    </div>
  </section>

  <section class="section section-follow" aria-labelledby="included-title">
    <div class="wrap">
      <h2 class="section-title" id="included-title">What's included</h2>
      <ul class="ticks included">
{ticks([
    "A private AI workspace set up inside your business's own Microsoft environment",
    "AI agents designed around how your business runs, each with a clear job",
    "Clear controls: nothing is sent, spent or deleted without a person approving it",
    "Training for your team on using the environment and building on it",
    "12 months of support, with new agents added as your business grows",
])}
      </ul>
      <p class="quote-line">Every setup is designed around your business, so pricing follows a short conversation. Microsoft usage costs are billed to you directly.</p>
      <div class="cta-row">
        <a class="btn btn-primary" href="#contact" data-service="Private AI &amp; agents">Start the conversation</a>
      </div>
    </div>
  </section>
''' + enquiry_section('Private AI & agents') + '\n</main>\n' + FOOTER
write('private-ai/index.html', private)

# ───────────────────────── /privacy/ ─────────────────────────
privacy = head('Privacy notice | E9 Digital',
               'How E9 Digital uses the details you enter in the enquiry form.',
               '/privacy/', 'Privacy notice | E9 Digital') + header(False, book='/#contact') + '''
<main id="main">

  <section class="page-hero" aria-labelledby="page-title">
    <div class="wrap">
      <h1 id="page-title">Privacy notice</h1>
    </div>
  </section>

  <section class="section section-follow" aria-label="Privacy notice text">
    <div class="wrap prose">
      <p>E9 Digital collects the details you enter in the enquiry form: your name, company, email address, mobile number (if given), the service you're interested in and your message.</p>
      <p>These details are used only to reply to your enquiry and to arrange any follow-up you ask for. They are never sold or shared for marketing.</p>
      <p>We use your details because you've asked us to get in touch, and to take steps you've requested before any agreement is made. This is our legitimate interest in responding to enquiries.</p>
      <p>The form is processed by Web3Forms, which delivers your enquiry to E9 Digital by email.</p>
      <p>Enquiry details are kept only as long as needed to deal with your enquiry and any work that follows, and are deleted within 12 months if no work goes ahead.</p>
      <p>You can ask to see, correct or delete your details at any time by sending a request through the <a href="/#contact">enquiry form</a>.</p>
      <p>E9 Digital is responsible for the personal details collected through this website.</p>
      <p>If you're unhappy with how your details have been handled, you can complain to the Information Commissioner's Office (<a href="https://ico.org.uk">ico.org.uk</a>).</p>
    </div>
  </section>

</main>
''' + FOOTER
write('privacy/index.html', privacy)
