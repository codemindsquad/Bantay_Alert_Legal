from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[2]

def icon(name, extra=''):
    paths = {
        'arrow': '<path d="M4 12h16m-6-6 6 6-6 6"/>',
        'up': '<path d="M12 20V4m-6 6 6-6 6 6"/>',
        'mail': '<rect x="3" y="5" width="18" height="14" rx="1"/><path d="m3 6 9 7 9-7"/>',
        'home': '<path d="m3 10 9-7 9 7M5 9v12h5v-7h4v7h5V9"/>',
        'menu': '<path d="M4 6h16M4 12h16M4 18h16"/>',
        'alert': '<path d="m12 3 10 18H2L12 3Z"/><path d="M12 9v5m0 3v.1"/>',
        'bell': '<path d="M6 8a6 6 0 0 1 12 0v6l2 3H4l2-3V8Zm4 12h4M12 2V1"/>',
        'report': '<path d="M7 3h10l3 3v15H4V3h3Zm2 5h6M8 12h8m-8 4h6"/>',
        'shield': '<path d="m12 2 8 3v6c0 5-4 8-8 11-4-3-8-6-8-11V5l8-3Z"/><path d="m8 12 3 3 5-6"/>',
    }
    return f'<svg class="icon {extra}" viewBox="0 0 24 24" aria-hidden="true">{paths[name]}</svg>'

def brand(footer=False):
    return '''<a class="brand" href="index.html" aria-label="Bantay Alert System home">
          <img src="assets/brand-mark.svg" alt="" width="72" height="72">
          <span><span class="brand-name">BANTAY ALERT SYSTEM</span><span class="brand-location">HINUNANGAN, SOUTHERN LEYTE</span></span>
        </a>'''

def header(active):
    entries = [
        ('index.html', icon('home') + '<span>Home</span>'),
        ('index.html#about', 'About Bantay Alert'),
        ('privacy_policy.html', 'Privacy Policy'),
        ('data_deletion.html', 'Data Deletion'),
        ('terms-of-service.html', 'Terms and Conditions'),
        ('index.html#contact', 'Contact'),
    ]
    links = '\n'.join(f'        <a href="{href}"' + (' aria-current="page"' if href == active else '') + f'>{label}</a>' for href, label in entries)
    return f'''  <a class="skip" href="#main">Skip to content</a>
  <header class="site-header">
    <div class="utility-bar">
      <div class="container utility-inner">
        <p>Community alerts &amp; emergency reporting for Hinunangan</p>
        <a href="mailto:codemindsquad@gmail.com">{icon('mail')}codemindsquad@gmail.com</a>
      </div>
    </div>
    <div class="container masthead">
      <div class="masthead-note"><strong>Community first.</strong><span>Awareness. Preparedness. Response.</span></div>
      {brand()}
      <div class="masthead-note"><strong>Legal &amp; information</strong><span>Your information. Your choices.</span></div>
    </div>
    <div class="nav-wrap">
      <div class="container nav-inner">
        <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="site-nav" hidden><span>Menu</span>{icon('menu')}</button>
        <nav class="site-nav" id="site-nav" aria-label="Main navigation">
{links}
        </nav>
      </div>
    </div>
  </header>'''

def footer():
    return f'''  <footer class="site-footer">
    <div class="container footer-main">
      <div class="footer-brand">
        {brand(True)}
        <p>Community alerts, incident reporting, and disaster-safety information for the people of Hinunangan.</p>
      </div>
      <div>
        <p class="footer-heading">Policies &amp; information</p>
        <nav class="footer-links" aria-label="Legal and support">
          <a href="privacy_policy.html">Privacy Policy</a>
          <a href="data_deletion.html">Data Deletion</a>
          <a href="terms-of-service.html">Terms and Conditions</a>
          <a href="index.html#about">About Bantay Alert</a>
        </nav>
      </div>
      <div class="footer-contact">
        <p class="footer-heading">Get in touch</p>
        <p>For application support and questions<br>about your personal information.</p>
        <a href="mailto:codemindsquad@gmail.com">codemindsquad@gmail.com</a>
      </div>
    </div>
    <div class="container footer-bottom">
      <p>&copy; 2026 Bantay Alert System. Hinunangan, Southern Leyte.</p>
      <a href="#top">Back to top {icon('up')}</a>
    </div>
  </footer>'''

def document(head, body):
    head = re.sub(r'  <style>.*?</style>', '''  <link rel="icon" href="assets/brand-mark.svg" type="image/svg+xml">
  <link rel="preload" href="assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>
  <link rel="stylesheet" href="assets/site.css">
  <script src="assets/site.js" defer></script>''', head, flags=re.S)
    return head + '\n<body id="top">\n' + body + '\n</body>\n</html>\n'

home = (ROOT / 'index.html').read_text(encoding='utf-8')
head = home.split('</head>')[0] + '</head>'
home_body = f'''{header('index.html')}
  <main id="main" tabindex="-1">
    <section class="hero" aria-labelledby="welcome-title">
      <div class="container hero-inner">
        <div class="hero-copy">
          <p class="eyebrow">Bantay Alert · Legal &amp; information</p>
          <h1 id="welcome-title">A safer community.<br>A clearer understanding.</h1>
          <p class="lead">Learn how Bantay Alert supports Hinunangan, how your information is handled, and the choices available to you.</p>
          <div class="hero-actions">
            <a class="button button-light" href="#documents">Explore our policies {icon('arrow')}</a>
            <a class="text-link" href="#about">About Bantay Alert</a>
          </div>
        </div>
        <div class="hero-art" aria-hidden="true">
          <img src="assets/community-emblem.svg" alt="" width="480" height="420">
          <p>AWARENESS &nbsp; / &nbsp; PREPAREDNESS &nbsp; / &nbsp; RESPONSE</p>
        </div>
      </div>
    </section>
    <aside class="emergency-strip" aria-label="Emergency information">
      <div class="container emergency-inner">
        {icon('alert')}
        <p><strong>During an emergency</strong> Contact the appropriate emergency authority directly. Bantay Alert supplements official emergency channels.<br>This website and the support email are not emergency reporting channels.</p>
      </div>
    </aside>
    <div class="container resources">
      <section id="documents" aria-labelledby="documents-title">
        <p class="eyebrow">Legal resources</p>
        <div class="section-heading"><h2 id="documents-title">Policies &amp; information</h2></div>
        <div class="section-rule" aria-hidden="true"></div>
        <p class="section-description">Understand how the application works with your information and find the right guidance for your next step.</p>
        <ul class="documents">
          <li><a class="document-link" href="privacy_policy.html"><span class="document-number" aria-hidden="true">01</span><span><strong>Privacy Policy</strong><span class="document-description">Information processed, its uses, service providers, and your privacy choices.</span></span>{icon('arrow')}</a></li>
          <li><a class="document-link" href="data_deletion.html"><span class="document-number" aria-hidden="true">02</span><span><strong>Data Deletion</strong><span class="document-description">How to request removal of your account information or data received through Facebook Login.</span></span>{icon('arrow')}</a></li>
          <li><a class="document-link" href="terms-of-service.html"><span class="document-number" aria-hidden="true">03</span><span><strong>Terms and Conditions</strong><span class="document-description">Responsibilities and conditions for using the mobile app and administrator control room.</span></span>{icon('arrow')}</a></li>
        </ul>
      </section>
      <aside class="support-panel" id="contact" aria-labelledby="contact-title">
        <div>
          <p class="eyebrow">Contact &amp; support</p>
          <h2 id="contact-title">Here to help.</h2>
          <p>Contact the application administrator for assistance with Bantay Alert or your personal information.</p>
          <a class="support-email" href="mailto:codemindsquad@gmail.com">{icon('mail')}<span>codemindsquad@gmail.com</span></a>
        </div>
        <ul class="support-topics">
          <li>Application support</li>
          <li>Privacy &amp; policy questions</li>
          <li>Account &amp; data requests</li>
        </ul>
        <p class="support-note">Please do not send passwords, verification codes, or unnecessary sensitive information.</p>
      </aside>
    </div>
    <section class="about-section" id="about" aria-labelledby="about-title">
      <div class="container about-inner">
        <div class="about-title">
          <p class="eyebrow">About Bantay Alert</p>
          <h2 id="about-title">Built around the people of Hinunangan.</h2>
          <div class="section-rule" aria-hidden="true"></div>
        </div>
        <div class="about-copy">
          <p>Bantay Alert helps residents report incidents, follow community alerts, and access disaster-safety information. Authorized administrators use the control room to review reports and coordinate response information.</p>
          <p>This website provides application information, legal documents, and a way to contact the application administrator.</p>
          <ul class="capabilities">
            <li>{icon('bell')}Community alerts</li>
            <li>{icon('report')}Incident reporting</li>
            <li>{icon('shield')}Safety information</li>
          </ul>
        </div>
      </div>
    </section>
  </main>
{footer()}'''
(ROOT / 'index.html').write_text(document(head, home_body), encoding='utf-8')

for filename in ['privacy_policy.html', 'data_deletion.html', 'terms-of-service.html']:
    original = (ROOT / filename).read_text(encoding='utf-8')
    head = original.split('</head>')[0] + '</head>'
    terms = filename == 'terms-of-service.html'
    match = re.search(r'<main id="terms">(.*?)</main>' if terms else r'<article class="reading">(.*?)</article>', original, re.S)
    content = match.group(1).strip()
    old_header = re.search(r'<header>(.*?)</header>', content, re.S)
    title = re.search(r'<h1>(.*?)</h1>', old_header.group(1)).group(1)
    intro = re.search(r'<p class="(?:lead|intro)">.*?</p>', old_header.group(1), re.S).group(0)
    metadata = re.search(r'<div class="metadata">.*?</div>' if terms else r'<p class="updated">.*?</p>', old_header.group(1), re.S).group(0)
    content = content.replace(old_header.group(0), '', 1)
    content = re.sub(r'<details class="(?:contents|mobile-contents)">.*?</details>', '', content, flags=re.S)
    content = content.replace('<footer>', '<footer class="document-end">')
    section_links = '\n'.join(f'              <li><a href="#{anchor}">{label}</a></li>' for anchor, label in re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', content))
    body = f'''{header(filename)}
  <main id="main" tabindex="-1">
    <header class="document-banner">
      <div class="container">
        <nav class="breadcrumbs" aria-label="Breadcrumb"><a href="index.html">Home</a><span aria-hidden="true">/</span><span aria-current="page">{title}</span></nav>
        <p class="eyebrow">Bantay Alert · Legal &amp; information</p>
        <h1>{title}</h1>
        {intro}
        {metadata}
      </div>
    </header>
    <div class="container document-layout">
      <aside class="document-sidebar">
        <nav class="section-nav" aria-label="On this page">
          <details open>
            <summary>On this page</summary>
            <ul class="contents-list">
{section_links}
            </ul>
          </details>
        </nav>
        <div class="sidebar-help">
          <p><strong>Need assistance?</strong></p>
          <p>Contact the application administrator.</p>
          <a href="mailto:codemindsquad@gmail.com">codemindsquad@gmail.com</a>
        </div>
      </aside>
      <article class="reading"{' id="terms"' if terms else ''}>
{content.strip()}
      </article>
    </div>
  </main>
{footer()}'''
    (ROOT / filename).write_text(document(head, body), encoding='utf-8')
    print(f'Updated {filename}: {len(re.findall(r"<section ", content))} original sections preserved')
