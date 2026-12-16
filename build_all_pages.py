import os
import html
import site_data

print("=== Starting build_all_pages.py ===")

# --- SVG ICONS (Clean, minimal, 24x24 viewBox, stroke-width 2, no emojis) ---
ICON_CALENDAR = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" style="width:18px;height:18px;margin-right:6px;vertical-align:-3px;"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>'''
ICON_MAP_PIN = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" style="width:18px;height:18px;margin-right:6px;vertical-align:-3px;"><path d="M21 10c0 7-9 13-9 13s-9-6-9-13a9 9 0 0 1 18 0z"></path><circle cx="12" cy="10" r="3"></circle></svg>'''
ICON_CLOCK = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true" style="width:18px;height:18px;margin-right:6px;vertical-align:-3px;"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>'''
ICON_CHECK = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:18px;height:18px;"><polyline points="20 6 9 17 4 12"></polyline></svg>'''
ICON_CHEVRON = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:18px;height:18px;"><polyline points="9 18 15 12 9 6"></polyline></svg>'''
ICON_CAR = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:32px;height:32px;"><path d="M19 17h2c.6 0 1-.4 1-1v-3c0-.9-.7-1.7-1.5-1.9C18.7 10.6 16 10 16 10s-1.3-1.4-2.2-2.3c-.5-.4-1.1-.7-1.8-.7H5c-.6 0-1.1.4-1.4.9l-1.5 2.8C2.1 10.7 2 11.2 2 11.7V16c0 .6.4 1 1 1h2"></path><circle cx="7" cy="17" r="2"></circle><path d="M9 17h6"></path><circle cx="17" cy="17" r="2"></circle></svg>'''
ICON_HEART = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:28px;height:28px;"><path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path></svg>'''
ICON_GIFT = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:28px;height:28px;"><polyline points="20 12 20 22 4 22 4 12"></polyline><rect x="2" y="7" width="20" height="5"></rect><line x1="12" y1="22" x2="12" y2="7"></line><path d="M12 7H7.5a2.5 2.5 0 0 1 0-5C11 2 12 7 12 7z"></path><path d="M12 7h4.5a2.5 2.5 0 0 0 0-5C13 2 12 7 12 7z"></path></svg>'''
ICON_BANK = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:28px;height:28px;"><line x1="3" y1="21" x2="21" y2="21"></line><line x1="3" y1="10" x2="21" y2="10"></line><polyline points="5 6 12 3 19 6"></polyline><line x1="4" y1="10" x2="4" y2="21"></line><line x1="20" y1="10" x2="20" y2="21"></line><line x1="8" y1="14" x2="8" y2="17"></line><line x1="12" y1="14" x2="12" y2="17"></line><line x1="16" y1="14" x2="16" y2="17"></line></svg>'''
ICON_TRENDING = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:28px;height:28px;"><polyline points="23 6 13.5 15.5 8.5 10.5 1 18"></polyline><polyline points="17 6 23 6 23 12"></polyline></svg>'''
ICON_GRAD = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:26px;height:26px;"><path d="M22 10v6M2 10l10-5 10 5-10 5z"></path><path d="M6 12v5c0 2 4 3 6 3s6-1 6-3v-5"></path></svg>'''
ICON_USERS = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:26px;height:26px;"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>'''
ICON_SHIELD = '''<svg class="icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="width:26px;height:26px;"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"></path></svg>'''

SVG_HEART_CLIP = '''  <svg width="0" height="0" style="position:absolute;visibility:hidden;">
    <defs>
      <clipPath id="heart-clip" clipPathUnits="objectBoundingBox">
        <path d="M 0.5, 0.95 C 0.45, 0.90, 0.05, 0.65, 0.02, 0.38 C -0.02, 0.18, 0.12, 0.02, 0.30, 0.02 C 0.40, 0.02, 0.46, 0.08, 0.5, 0.16 C 0.54, 0.08, 0.60, 0.02, 0.70, 0.02 C 0.88, 0.02, 1.02, 0.18, 0.98, 0.38 C 0.95, 0.65, 0.55, 0.90, 0.5, 0.95 Z" />
      </clipPath>
    </defs>
  </svg>'''

def get_head(title, description):
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <link rel="icon" type="image/png" sizes="64x64" href="assets/favicon.png">
  <link rel="apple-touch-icon" sizes="512x512" href="assets/kandelia_icon_mark.png">
  <link rel="stylesheet" href="styles.css">
</head>
<body>
  <!-- Skip Link for Accessibility -->
  <a href="#main-content" class="skip-link">Skip to main content</a>
'''

def get_header(active="home"):
    return f'''  <!-- Global Header -->
  <header class="site-header" role="banner">
    <div class="w header-container">
      <a href="/" class="brand-link" aria-label="Kandelia Home">
        <img src="assets/kandelia_logo_horizontal_no_tag_rgb.png" alt="Kandelia" class="brand-logo" width="220" height="60" style="height:52px; width:auto; display:block;">
      </a>

      <!-- Desktop Navigation Menu -->
      <nav class="main-nav" aria-label="Main Navigation">
        <div class="nav-item">
          <a href="/about" class="nav-link {'active' if active=='about' else ''}">About Us</a>
        </div>
        <div class="nav-item">
          <a href="/stories" class="nav-link {'active' if active=='stories' else ''}">Stories and Impact</a>
        </div>
        <div class="nav-item">
          <a href="/get-help" class="nav-link {'active' if active=='get-help' else ''}">Get Help</a>
        </div>
        <div class="nav-item">
          <a href="/ways-to-give" class="nav-link {'active' if active=='ways-to-give' else ''}">Take Action</a>
        </div>
        <div class="nav-item">
          <a href="/our-partners" class="nav-link {'active' if active=='our-partners' else ''}">Our Partners</a>
        </div>
      </nav>

      <a class="btn btn-coral" href="https://kandelia-bloom.kindful.com/embeds/75568458-194c-4924-8a1b-de2cd76e4f92" target="_blank" rel="noopener">Donate</a>

      <button class="mobile-toggle" id="mobile-menu-toggle" aria-expanded="false" aria-controls="mobile-navigation-drawer">
        Menu <svg class="icon menu-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><line x1="3" y1="12" x2="21" y2="12"></line><line x1="3" y1="6" x2="21" y2="6"></line><line x1="3" y1="18" x2="21" y2="18"></line></svg>
      </button>
    </div>

    <!-- Mobile Navigation Drawer -->
    <nav class="mobile-nav-drawer" id="mobile-navigation-drawer" aria-label="Mobile Navigation">
      <a href="/about" class="{'active' if active=='about' else ''}">About Us</a>
      <a href="/stories" class="{'active' if active=='stories' else ''}">Stories and Impact</a>
      <a href="/get-help" class="{'active' if active=='get-help' else ''}">Get Help</a>
      <a href="/ways-to-give" class="{'active' if active=='ways-to-give' else ''}">Take Action</a>
      <a href="/our-partners" class="{'active' if active=='our-partners' else ''}">Our Partners</a>
      <a class="btn btn-coral btn-donate" href="https://kandelia-bloom.kindful.com/embeds/75568458-194c-4924-8a1b-de2cd76e4f92" target="_blank" rel="noopener">Donate</a>
    </nav>
  </header>'''

def get_support_banner():
    return '''    <!-- Support Our Work CTA Banner (Restored Community Photo with rounded-2xl) -->
    <section class="section-support-banner" id="support-banner">
      <div class="w">
        <div class="support-banner-card">
          <!-- Left Side Visual: Community Photograph with soft rounded corners (rounded-2xl) -->
          <div class="support-banner-photo-col">
            <div class="support-banner-photo-frame">
              <img src="assets/image_1.jpeg" alt="Warm Kandelia community and refugee families" loading="lazy">
            </div>
          </div>

          <!-- Right Content Block -->
          <div class="support-banner-content-col">
            <div class="support-heading-badge-wrap">
              <h3 style="color:#FFFFFF !important;">Support Our Work</h3>
            </div>
            <p class="support-banner-lead" style="color:rgba(255,255,255,0.92) !important;">
              Together, we can ensure every immigrant and refugee family has the resources, voice, and community to flourish.
            </p>
            <div class="support-banner-action">
              <a class="btn btn-coral btn-lg support-donate-pill-btn" href="https://kandelia-bloom.kindful.com/embeds/75568458-194c-4924-8a1b-de2cd76e4f92" target="_blank" rel="noopener">Support &amp; Donate Today&nbsp;→</a>
            </div>
          </div>
        </div>
      </div>
    </section>'''

def get_footer():
    return '''  <!-- Global Footer -->
  <footer class="site-footer" id="contact" role="contentinfo">
    <div class="w">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="footer-logo-wrap-clean">
            <img src="assets/kandelia_logo_horizontal_reverse.png" alt="Kandelia — Removing barriers to immigrant and refugee success" width="240" height="66" style="width:100%; max-width:240px; height:auto; display:block;">
          </div>
          <div class="footer-contact-info" style="margin-top:12px;">
            <p style="margin-bottom:6px;">Phone: 206-760-1573<br>Email: <a href="mailto:help@kandelia.org" style="color:#fff;">help@kandelia.org</a></p>
            <p style="margin-bottom:8px;">Tax ID: 91-1122532<br><span style="white-space:nowrap;">Registered 501(c)(3) Nonprofit Organization</span></p>
          </div>
          <div class="footer-brand-actions">
            <a href="mailto:help@kandelia.org" class="btn btn-outline btn-sm" style="border-color:rgba(255,255,255,0.6); color:#FFFFFF;">Contact Us</a>
            <a href="https://linkedin.com/company/kandelia" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm" style="border-color:rgba(255,255,255,0.6); color:#FFFFFF;" aria-label="Kandelia on LinkedIn">LinkedIn →</a>
            <a href="https://www.facebook.com/KandeliaSeattle" target="_blank" rel="noopener noreferrer" class="social-circle-btn" aria-label="Facebook">
              <svg class="icon" width="18" height="18" viewBox="0 0 24 24" fill="currentColor" style="width:18px;height:18px;flex-shrink:0;"><path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"></path></svg>
            </a>
            <a href="https://www.instagram.com/kandelia_/" target="_blank" rel="noopener noreferrer" class="social-circle-btn" aria-label="Instagram">
              <svg class="icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" style="width:18px;height:18px;flex-shrink:0;"><rect x="2" y="2" width="20" height="20" rx="5" ry="5"></rect><path d="M16 11.37A4 4 0 1 1 12.63 8 4 4 0 0 1 16 11.37z"></path><line x1="17.5" y1="6.5" x2="17.51" y2="6.5"></line></svg>
            </a>
          </div>
        </div>

        <div class="footer-col">
          <h4>Navigate</h4>
          <ul>
            <li><a href="/about">About Us</a></li>
            <li><a href="/stories">Stories and Impact</a></li>
            <li><a href="/get-help">Get Help</a></li>
            <li><a href="/ways-to-give">Take Action</a></li>
            <li><a href="/our-partners">Our Partners</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Connect</h4>
          <ul>
            <li><a href="/careers">Work With Us</a></li>
            <li><a href="/contact">Contact Us</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Support Kandelia</h4>
          <ul>
            <li><a href="https://careasy.org/kandelia" target="_blank" rel="noopener noreferrer">Vehicle Donation (CARS)</a></li>
          </ul>
          <div style="margin-top:14px;">
            <a class="btn btn-coral btn-sm" href="https://kandelia-bloom.kindful.com/embeds/75568458-194c-4924-8a1b-de2cd76e4f92" target="_blank" rel="noopener">Donate</a>
          </div>
        </div>
      </div>

      <!-- Stay in the Loop Newsletter Signup -->
      <div class="footer-stay-in-loop">
        <div style="max-width:760px; margin:0 auto; text-align:center;">
          <h4 style="font-size:1.25rem; color:#FFFFFF; margin-bottom:6px; font-weight:700;">Stay in the Loop with Kandelia</h4>
          <p style="font-size:0.92rem; color:rgba(255,255,255,0.85); margin-bottom:14px; line-height:1.45;">Receive community updates, student stories, and event invitations a few times a year.</p>
          <form class="footer-stay-in-loop-form" onsubmit="event.preventDefault(); handleFooterNewsletter(this);">
            <input type="text" name="first_name" class="footer-stay-in-loop-input" placeholder="First Name" required>
            <input type="text" name="last_name" class="footer-stay-in-loop-input" placeholder="Last Name" required>
            <input type="email" name="email" class="footer-stay-in-loop-input" placeholder="Email Address" required>
            <label style="display:inline-flex; align-items:center; gap:8px; color:#FFFFFF; font-size:0.9rem; font-weight:600; cursor:pointer; padding:6px 10px; background:rgba(255,255,255,0.1); border-radius:10px;">
              <span class="footer-captcha-box" role="checkbox" aria-checked="false" aria-label="I'm not a robot" tabindex="0" style="width:20px; height:20px; border:2px solid #FFFFFF; border-radius:4px; display:inline-flex; align-items:center; justify-content:center; background:rgba(255,255,255,0.12); flex-shrink:0;"></span>
              <span>I'm not a robot</span>
            </label>
            <button type="submit" class="btn btn-coral" style="border-radius:30px; padding:10px 24px; font-weight:700; cursor:pointer;">Subscribe</button>
            <div class="footer-newsletter-feedback" role="alert" style="width:100%; text-align:center; margin-top:8px; font-size:0.9rem; min-height:20px;"></div>
          </form>
        </div>
      </div>

      <div class="footer-bottom">
        <div>
          &copy; <span id="copyright-year">2026</span> Kandelia. Registered 501(c)(3) non-profit organization. Tax ID: 91-1122532.
        </div>
        <div class="footer-bottom-links">
          <a href="/privacy-policy">Privacy Policy</a>
          <a href="#terms-of-use" class="open-terms-modal">Terms of Use</a>
          <a href="/stories#metrics">Financial Transparency</a>
        </div>
      </div>
    </div>
  </footer>

  <!-- Global Modal Overlay (Accessible pop-ups for bios, stories, and videos) -->
  <div class="modal-overlay" id="global-modal-overlay" aria-hidden="true" role="dialog" aria-modal="true" aria-labelledby="modal-title">
    <div class="modal-dialog">
      <div class="modal-header">
        <h3 class="modal-title" id="modal-title">Title</h3>
        <button class="modal-close" id="modal-close-button" aria-label="Close modal">&times;</button>
      </div>
      <div class="modal-body" id="modal-body">
      </div>
    </div>
  </div>

  <!-- Scripts -->
  <script src="script.js?v=20260405"></script>
</body>
</html>'''

def get_testimonial_carousel_html(carousel_id="testimonials-carousel", heading="Voices of Trust & Gratitude", participants_only=False, custom_items=None, badge="Community Perspectives", lead="What students, parents, and community participants say about Kandelia."):
    if custom_items is not None:
        items = custom_items
    else:
        items = [t for t in site_data.TESTIMONIALS if not participants_only or ("educator" not in t["role"].lower() and "partnership" not in t["category"].lower())]
    out = f'''    <!-- MOVING TESTIMONIALS CAROUSEL (Image 4 Design: Green bar, Avatar MC, Nav dots & arrows) -->
    <section class="section-testimonials" id="{carousel_id}-section" style="padding:80px 0; background-color:#F4FBE8;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 48px;">
          <span class="badge badge-green" style="margin-bottom:12px;">{badge}</span>
          <h2>{heading}</h2>
          <p class="lead">{lead}</p>
        </div>

        <div class="carousel-container" id="{carousel_id}" aria-label="Community Testimonials Carousel">
          <div class="carousel-track-wrapper">
'''
    for idx, test in enumerate(items):
        initials = "".join([part[0] for part in test['author'].split() if part[0].isalpha()])[:2]
        out += f'''            <div class="carousel-slide {'active' if idx==0 else ''}" role="group" aria-roledescription="slide" aria-label="Testimonial {idx+1} of {len(items)}">
              <blockquote class="testimonial-quote">
                "{test['quote']}"
              </blockquote>
              <div class="testimonial-author-block">
                <div class="author-avatar">{initials}</div>
                <div class="author-info">
                  <b>{test['author']}</b>
                  <span>{test['role']} • {test['category']}</span>
                </div>
              </div>
            </div>\n'''

    out += f'''          </div>

          <!-- Carousel Navigation Controls with arrows and elongated center dots pill -->
          <div class="carousel-controls">
            <button class="carousel-btn carousel-btn-prev" aria-label="Previous testimonial">&#8592;</button>
            <div class="carousel-dots">
'''
    for idx in range(len(items)):
        out += f'''              <button class="carousel-dot {'active' if idx==0 else ''}" data-index="{idx}" aria-label="Go to testimonial {idx+1}"></button>\n'''

    out += f'''            </div>
            <button class="carousel-btn carousel-btn-next" aria-label="Next testimonial">&#8594;</button>
          </div>
        </div>
      </div>
    </section>'''
    return out


# ==============================================================================
# 1. GENERATE index.html (HOME PAGE - CLEAN HERO WITH ZERO FLOATING BADGES/STATS/DOTS)
# ==============================================================================
print("Generating index.html...")
home_html = get_head("Kandelia | Immigrant & Refugee Belonging in Seattle", "Kandelia removes barriers to immigrant and refugee success through holistic education, family navigation, and community equity in Seattle.")
home_html += get_header("home")
home_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- HERO SECTION (CLEAN: No top badge line, No stats 2x2 row, No moving dotted ring, No floating badges on photo) -->
    <section class="section-hero" id="hero">
      <div class="w hero-grid">
        <div class="hero-content">
          <h1 class="hero-title">
            Removing Barriers to Immigrant and Refugee Success
          </h1>
          <p class="hero-lead" style="font-weight:600; color:var(--navy); margin-bottom:12px;">
            “We remove barriers to opportunities so immigrant and refugee communities can flourish without compromising values, heritage or ethnicity.”
          </p>
          <p class="hero-lead" style="margin-top:0;">
            Our goal is for newly arrived immigrant and refugee students to have equitable access and choice for educational and career opportunities.
          </p>

          <div class="hero-actions">
            <a class="btn btn-primary btn-lg" href="/get-help">Get Help →</a>
            <a class="btn btn-outline btn-lg" href="/giving">Support Our Work</a>
          </div>
        </div>

        <div class="hero-media-wrapper">
          <div class="hero-organic-composition">
            <!-- Main Image Frame with Organic Curve (Clean photo with no floating stats or badges) -->
            <div class="hero-image-frame-enhanced">
              <img src="assets/image_1.jpeg" alt="Smiling Kandelia students outside their school in Seattle" class="hero-main-img">
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- KANDELIA'S GOLDEN ANNIVERSARY -->
    <section class="event-banner-section" id="milestone-gala">
      <div class="w">
        <div class="event-card event-card-navy">
          <div class="event-2col-grid">
            <!-- Left Column: Existing verified community image -->
            <div class="event-image-col">
              <div class="event-layered-image-wrap" style="position:relative;">
                <div class="event-image-frame">
                  <img src="assets/image_2.jpeg" alt="Kandelia group looking out over the Seattle skyline" loading="lazy">
                </div>
                <div class="floating-sticker event-gala-pill">50th Anniversary</div>
              </div>
            </div>

            <!-- Right Column: Official 50th Anniversary Logo & Verified Copy -->
            <div class="event-content-col" style="display:flex; flex-direction:column; align-items:flex-start; gap:14px;">
              <div style="background:#FFFFFF; border-radius:14px; padding:12px 16px; display:inline-block; max-width:190px; margin:0; box-shadow:0 8px 24px rgba(0,0,0,0.18);">
                <img src="assets/Kandelia-50th-113026-FINAL_logo-1-goldwht1.png" alt="Kandelia’s Golden Anniversary — Fifty years of weaving newcomers into the fabric of our community" style="width:100%; height:auto; display:block;">
              </div>
              <h2 class="event-title" style="font-size:clamp(1.45rem, 2.1vw, 1.8rem); line-height:1.22; margin:0;">
                Kandelia’s Golden Anniversary
              </h2>
              <p class="event-desc" style="font-size:1rem; line-height:1.55; margin:0;">
                Fifty years of weaving newcomers into the fabric of our community.
              </p>

              <div class="event-cta-row" style="margin:4px 0 0; display:flex; flex-wrap:wrap; gap:12px; align-items:center;">
                <a class="event-ticket-btn" href="https://kandelia-bloom.kindful.com/e/golden50" target="_blank" rel="noopener noreferrer">
                  Get Your Gala Tickets →
                </a>
                <a class="btn btn-outline" href="assets/Kandelia-2027-Golden-Anniversary-Sponsorship.pdf" target="_blank" rel="noopener noreferrer" style="border-color:rgba(255,255,255,0.8); color:#FFFFFF;">
                  View Sponsorship Opportunities
                </a>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- HOW WE HELP SECTION (EQUAL-HEIGHT BALANCED CARDS) -->
    <section class="section-who-we-help" id="who-we-help" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 48px;">
          <span class="badge badge-teal" style="margin-bottom:12px;">Holistic Pathways</span>
          <h2>How We Help</h2>
          <p class="lead">From recently arrived high school newcomers to multi-generational immigrant households, we meet community members with dignity, cultural responsiveness, and barrier-free resources.</p>
        </div>

        <div class="who-we-help-grid">
          <!-- Card 1: Youth Program -->
          <div class="who-card-equal">
            <img src="assets/image_3.jpeg" alt="Kandelia high school students smiling in a classroom" style="width:100%; height:190px; object-fit:cover; border-radius:14px; margin-bottom:18px; display:block;" loading="lazy">
            <h3>Youth Program</h3>
            <ul class="program-feature-list" style="margin:0 0 18px; text-align:left;">
              <li>{ICON_CHECK} 1-on-1 academic mentoring &amp; English conversation practice</li>
              <li>{ICON_CHECK} Graduation audit &amp; college / vocational application guidance</li>
              <li>{ICON_CHECK} Paid summer youth leadership stipends and community projects</li>
            </ul>
            <div class="card-action">
              <a href="/get-help#high-school" class="card-link-btn">
                Explore Youth Program {ICON_CHEVRON}
              </a>
            </div>
          </div>

          <!-- Card 2: Family Program -->
          <div class="who-card-equal">
            <img src="assets/image_4.jpeg" alt="Kandelia family gathering in a collaborative workshop" style="width:100%; height:190px; object-fit:cover; border-radius:14px; margin-bottom:18px; display:block;" loading="lazy">
            <h3>Family Program</h3>
            <ul class="program-feature-list" style="margin:0 0 18px; text-align:left;">
              <li>{ICON_CHECK} Multilingual adult ESL cohorts and computer workshops</li>
              <li>{ICON_CHECK} School district portal orientation and healthcare navigation</li>
              <li>{ICON_CHECK} Direct emergency family rental assistance and utility stabilization</li>
            </ul>
            <div class="card-action">
              <a href="/get-help#family" class="card-link-btn">
                Explore Family Program {ICON_CHEVRON}
              </a>
            </div>
          </div>

          <!-- Card 3: Community Partnerships -->
          <div class="who-card-equal">
            <img src="assets/image_9.jpeg" alt="Community partners collaborating at Kandelia" style="width:100%; height:190px; object-fit:cover; border-radius:14px; margin-bottom:18px; display:block;" loading="lazy">
            <h3>Community Partnerships</h3>
            <ul class="program-feature-list" style="margin:0 0 18px; text-align:left;">
              <li>{ICON_CHECK} Kandelia Changemakers community advocacy and awareness</li>
              <li>{ICON_CHECK} Convening Seattle World School &amp; regional partner organizations</li>
              <li>{ICON_CHECK} Community connections across generations, cultures, and languages</li>
            </ul>
            <div class="card-action">
              <a href="/get-help#community" class="card-link-btn">
                Explore Community Partnerships {ICON_CHEVRON}
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- OUR IMPACT SECTION (4 ANIMATED COUNT-UP STATISTICS) -->
    <section class="section-our-impact mangrove-leaves-light" id="our-impact" style="padding:64px 0; border-top:1px solid rgba(30,34,170,0.10);">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 48px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">2026 Impact</span>
          <h2>Our Impact</h2>
        </div>

        <div class="milestones-4grid">
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="739" style="font-size:2.6rem; font-weight:700; color:var(--navy); line-height:1.15; margin-bottom:10px;">739</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">community members served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="200" style="font-size:2.6rem; font-weight:700; color:var(--teal-dark); line-height:1.15; margin-bottom:10px;">200</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">parents and caregivers served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="143" style="font-size:2.6rem; font-weight:700; color:var(--coral); line-height:1.15; margin-bottom:10px;">143</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">high school students served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="26" style="font-size:2.6rem; font-weight:700; color:#2A6615; line-height:1.15; margin-bottom:10px;">26</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">countries represented among our program participants</p>
          </div>
        </div>
      </div>
    </section>

{get_testimonial_carousel_html("home-testimonials-carousel", heading="In Their Words", participants_only=True)}

'''
home_html += get_support_banner()
home_html += '''
  </main>
'''
home_html += get_footer()

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(home_html)
print("index.html written successfully!")


# ==============================================================================
# 2. GENERATE about.html (ABOUT US, VALUES, 4 MILESTONES, STAFF PHOTO, 2 LEADERS, 9 BOARD PHOTOS, CAREERS)
# ==============================================================================
print("Generating about.html...")
about_html = get_head("About Kandelia | 50 Years of Immigrant & Refugee Belonging", "Learn about Kandelia's 50-year history, mission platform, staff leadership, board of directors, and career opportunities in Seattle.")
about_html += get_header("about")
about_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- PAGE HERO (MISSION RESTATED) -->
    <section class="inner-hero" id="mission">
      <div class="w inner-hero-content">
        <span class="badge badge-sage">About Us</span>
        <h1 class="inner-hero-title">About Kandelia</h1>
        <p class="inner-hero-lead">
          "We remove barriers to opportunities so immigrant and refugee communities can flourish without compromising values, heritage or ethnicity."
        </p>
      </div>
    </section>

    <!-- 1. OUR STORY (VIDEO) -->
    <section class="section-our-story" id="our-story" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:780px; margin:0 auto 36px;">
          <span class="badge badge-coral" style="margin-bottom:12px;">Our Story</span>
          <h2>Hear Our Story</h2>
          <p class="lead">
            Born over 40 years ago as the Vietnamese Friendship Association (VFA), Kandelia honors our heritage while expanding support to all immigrant and refugee youth and families.
          </p>
        </div>

        <div style="max-width:860px; margin:0 auto; text-align:center;">
          <div style="position:relative; width:100%; aspect-ratio:16/9; border-radius:20px; overflow:hidden; box-shadow:0 8px 28px rgba(30,34,170,0.08); background:#0B0E2D;">
            <iframe src="https://www.youtube.com/embed/Taw6qW1OS8I" title="Kandelia Story Video" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen style="position:absolute; inset:0; width:100%; height:100%; border:0;"></iframe>
          </div>
          <p style="margin-top:14px; font-size:0.95rem; color:var(--text-muted);">
            <a href="https://youtu.be/Taw6qW1OS8I" target="_blank" rel="noopener noreferrer" style="color:var(--navy); font-weight:700; text-decoration:underline;">Click here to hear our story on YouTube →</a>
          </p>
        </div>
      </div>
    </section>

    <!-- 2. OUR HISTORY (VFA-TO-KANDELIA OVERVIEW + TIMELINE) -->
    <section class="section-timeline mangrove-leaves-light" id="history" style="padding:64px 0;">
      <div class="w">
        <div class="section-header text-center" style="max-width:820px; margin:0 auto 44px;">
          <span class="badge badge-sage" style="margin-bottom:12px;">Our History • Five Decades</span>
          <h2>From VFA to Kandelia (1978–2028)</h2>
          <p class="lead" style="margin-bottom:16px;">
            Kandelia was born over 40 years ago as the Vietnamese Friendship Association (VFA) to support Vietnamese immigrants and refugees moving to Seattle after the Vietnam war by responding to short-term resettlement needs.
          </p>
          <p style="font-size:1.02rem; color:var(--text-body); line-height:1.7; margin:0;">
            Our new name honors our Vietnamese heritage and reflects what our families and students have experienced. Kandelias are a type of mangrove found in Vietnam and many other Asian countries whose seedlings can travel great distances before taking root in a new home—and over the years, we expanded to serve all immigrant and refugee communities by focusing on youth development, education, and whole family support.
          </p>
        </div>

        <div class="milestones-4grid">
          <div class="milestone-card-clean">
            <span class="milestone-year-pill">1978</span>
            <h3 style="font-size:1.2rem; color:var(--navy); margin-bottom:8px;">Founded in Mutual Aid</h3>
            <p style="font-size:0.95rem; color:var(--text-body); line-height:1.55; margin:0;">
              Established as the Southeast Asian Refugee Support network to provide direct translation, emergency relief, and community orientation for arriving families.
            </p>
          </div>

          <div class="milestone-card-clean">
            <span class="milestone-year-pill">1995</span>
            <h3 style="font-size:1.2rem; color:var(--navy); margin-bottom:8px;">Public Schools Partnership</h3>
            <p style="font-size:0.95rem; color:var(--text-body); line-height:1.55; margin:0;">
              Formed formal after-school tutoring partnerships inside high schools, ensuring bilingual homework help and credit recovery for newly arrived ELL students.
            </p>
          </div>

          <div class="milestone-card-clean">
            <span class="milestone-year-pill">2020</span>
            <h3 style="font-size:1.2rem; color:var(--navy); margin-bottom:8px;">Direct Relief &amp; Digital Access</h3>
            <p style="font-size:0.95rem; color:var(--text-body); line-height:1.55; margin:0;">
              Rapidly mobilized over $240,000 in direct emergency assistance, distributed hundreds of cellular-connected laptops, and established virtual support circles.
            </p>
          </div>

          <div class="milestone-card-clean" style="border-color:var(--teal); box-shadow:0 6px 18px rgba(42,210,201,0.15);">
            <span class="milestone-year-pill" style="color:var(--coral);">May 2027</span>
            <h3 style="font-size:1.2rem; color:var(--navy); margin-bottom:8px;">50th Anniversary Gala</h3>
            <p style="font-size:0.95rem; color:var(--text-body); line-height:1.55; margin:0;">
              Gathering five decades of alumni, families, educators, and community champions at the Seattle Center Pavilion for our landmark celebration.
            </p>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. OUR WORK (3 COLUMNS: IMAGE, HEADER BELOW, OVERVIEW) -->
    <section class="section-our-work" id="our-work" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 48px;">
          <span class="badge badge-teal" style="margin-bottom:12px;">Our Work</span>
          <h2>How We Serve Our Community</h2>
          <p class="lead">Centering youth, partnering with whole families, and convening regional allies across King County.</p>
        </div>

        <div class="ways-3card-grid">
          <div class="way-3card">
            <img src="assets/image_3.jpeg" alt="Kandelia high school students smiling in a classroom" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.35rem; color:var(--navy); margin-bottom:12px;">Supporting Students</h3>
              <p style="margin-bottom:0;">
                Kandelia champions youth and builds them up so they can be their full authentic selves through after-school tutoring, English comprehension, one-on-one homework help, and college &amp; career readiness.
              </p>
            </div>
          </div>

          <div class="way-3card">
            <img src="assets/image_4.jpeg" alt="Kandelia family gathering in a collaborative workshop" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.35rem; color:var(--navy); margin-bottom:12px;">Whole Family Support</h3>
              <p style="margin-bottom:0;">
                Kandelia provides whole family support—offering English literacy and computer workshops, parent education, and individualized case management so immigrant and refugee families can stabilize and thrive.
              </p>
            </div>
          </div>

          <div class="way-3card">
            <img src="assets/image_9.jpeg" alt="Community partners collaborating at Kandelia" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.35rem; color:var(--navy); margin-bottom:12px;">Community Partnerships</h3>
              <p style="margin-bottom:0;">
                Kandelia brings neighbors, supporters, and partner organizations together—including Seattle World School and regional allies—to remove systemic barriers and create lasting community connections.
              </p>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- STAFF PHOTO SECTION (LARGE GROUP PHOTO WITH "Kandelia staff" CAPTION DIRECTLY BELOW) -->
    <section class="section-staff" id="team" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-teal" style="margin-bottom:12px;">Our Team</span>
          <h2>Kandelia Staff & Leadership</h2>
          <p class="lead">Experienced educators, youth advocates, and community organizers with deep roots in King County.</p>
        </div>

        <!-- Large Staff Group Photograph with Caption -->
        <div style="max-width:960px; margin:0 auto 48px;">
          <div style="border-radius:24px; overflow:hidden; box-shadow:0 12px 36px rgba(30,34,170,0.08); border:1px solid rgba(42,210,201,0.25);">
            <img src="assets/7B9A1052.jpeg" alt="Kandelia staff team gathering together" style="width:100%; height:auto; display:block;">
          </div>
          <p style="font-size:1.05rem; font-weight:600; color:var(--navy); margin-top:14px; text-align:center;">Kandelia dedicated staff & leadership team</p>
        </div>

        <!-- Co-Executive Directors (Separate 2-Card Container) -->
        <div style="max-width:760px; margin:0 auto 32px;">
          <div style="background:#FFFFFF; border-radius:20px; padding:28px 32px; border:1px solid rgba(30,34,170,0.14); box-shadow:0 4px 16px rgba(30,34,170,0.04);">
            <div style="text-align:center; margin-bottom:22px;">
              <h3 style="font-size:1.45rem; color:var(--navy); font-weight:700; margin:0 0 6px;">Co-Executive Directors</h3>
              <p style="font-size:0.94rem; color:var(--text-muted); margin:0;">Guiding Kandelia’s vision, programs, and community partnerships.</p>
            </div>
            <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:24px;">
              <div style="background:#F8FAFC; border-radius:16px; padding:16px; border:1px solid rgba(30,34,170,0.10); text-align:center;">
                <div style="aspect-ratio:4/5; border-radius:12px; overflow:hidden; margin-bottom:12px; background:#E2E8F0;">
                  <img src="assets/co_exec_kristina.png" alt="Kristina — Co-Executive Director" style="width:100%; height:100%; object-fit:cover; object-position:top center; display:block;" loading="lazy">
                </div>
                <div style="font-weight:700; color:var(--navy); font-size:1.08rem;">Kristina</div>
                <div style="font-size:0.88rem; color:var(--text-muted); margin-top:3px;">Co-Executive Director</div>
              </div>
              <div style="background:#F8FAFC; border-radius:16px; padding:16px; border:1px solid rgba(30,34,170,0.10); text-align:center;">
                <div style="aspect-ratio:4/5; border-radius:12px; overflow:hidden; margin-bottom:12px; background:#E2E8F0;">
                  <img src="assets/co_exec_tamthy.png" alt="Tamthy — Co-Executive Director" style="width:100%; height:100%; object-fit:cover; object-position:top center; display:block;" loading="lazy">
                </div>
                <div style="font-weight:700; color:var(--navy); font-size:1.08rem;">Tamthy</div>
                <div style="font-size:0.88rem; color:var(--text-muted); margin-top:3px;">Co-Executive Director</div>
              </div>
            </div>
          </div>
        </div>

        <!-- EXECUTIVE DIRECTORS (ONLY TWO CARDS WITH REAL PHOTOS & MODAL BIO EXPANSION) -->
        <!-- All Staff Team & Program Coordinators (Direct from kandelia.org) -->
        <div style="max-width:960px; margin:40px auto 0;">
          <div style="background:#FFFFFF; border-radius:18px; padding:28px 32px; border:1px solid rgba(30,34,170,0.12); box-shadow:0 4px 14px rgba(30,34,170,0.04);">
            <div style="text-align:center; margin-bottom:20px;">
              <span class="badge badge-teal" style="margin-bottom:8px;">Program Staff & Coordinators</span>
              <h4 style="font-size:1.3rem; color:var(--navy); font-weight:700; margin:0;">
                Our Dedicated Staff Team
              </h4>
              <p style="font-size:0.92rem; color:var(--text-muted); margin-top:6px; margin-bottom:0;">
                Our multilingual team coordinates high school tutoring, adult education, and community assistance across King County.
              </p>
            </div>
            <div class="staff-directory-grid">
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Carolina</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Administrative Coordinator</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Gaugdy</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Family Program Coordinator</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Gustavo</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Youth Program Coordinator</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Kelebet</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Youth Program Manager</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Kristina</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Co-Executive Director</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Sieng</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Community Engagement Manager</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Tamthy</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Co-Executive Director</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Thu</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Family Program Manager</div>
              </div>
              <div style="padding:14px 18px; background:#F8FAFC; border-radius:12px; border-left:4px solid var(--teal);">
                <div style="font-weight:700; color:var(--navy); font-size:1rem;">Xochilt</div>
                <div style="font-size:0.86rem; color:var(--text-muted); margin-top:2px;">Development Coordinator</div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- BOARD OF DIRECTORS (ALL 9 MEMBERS WITH REAL PHOTOS & MODAL BIO EXPANSION) -->
    <section class="section-board" id="board" style="padding:80px 0; background-color:#F0F2FA;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 48px;">
          <span class="badge badge-sage" style="margin-bottom:12px;">Governance & Stewardship</span>
          <h2>Our Board of Directors</h2>
          <p class="lead">Passionate educators, legal advocates, finance executives, and alumni providing strategic fiduciary governance.</p>
        </div>

        <div class="board-grid-enhanced">
'''

board_photos = [f"assets/board_{i}.jpg" for i in range(1, 10)]

for idx, board in enumerate(site_data.BOARD_MEMBERS):
    photo_src = board.get('photo', board_photos[idx] if idx < len(board_photos) else "assets/board_1.jpg")
    subline = board.get('languages') or board.get('tenure', '')
    escaped_name = html.escape(board['name'])
    escaped_role = html.escape(board['role'])
    escaped_subline = html.escape(subline)
    escaped_bio = html.escape(board['bio'])
    escaped_quote = html.escape(board.get('quote', ''))
    about_html += f'''          <div class="board-card-enhanced open-board-bio"
               role="button"
               tabindex="0"
               data-name="{escaped_name}"
               data-role="{escaped_role}"
               data-tenure="{escaped_subline}"
               data-bio="{escaped_bio}"
               data-quote="{escaped_quote}"
               data-photo="{photo_src}">
            <div class="board-member-photo-frame">
              <img src="{photo_src}" alt="{escaped_name}" loading="lazy">
            </div>
            <h3 class="board-member-name">{escaped_name}</h3>
            <div class="board-member-role">{escaped_role}</div>
            <div class="board-member-meta">{escaped_subline}</div>
            <div class="board-member-actions">
              <button class="btn btn-outline btn-sm"
                      type="button"
                      style="width:100%; text-align:center; display:flex; justify-content:center; align-items:center;"
                      tabindex="-1">
                Read Bio →
              </button>
            </div>
          </div>\n'''

about_html += f'''        </div>

        <div style="max-width:720px; margin:40px auto 0; background:#FFFFFF; border-radius:18px; padding:24px 28px; border:1px solid rgba(30,34,170,0.14); text-align:center; box-shadow:0 4px 14px rgba(30,34,170,0.04);">
          <h3 style="font-size:1.2rem; color:var(--navy); margin-bottom:8px;">Interested in joining our board?</h3>
          <p style="font-size:0.96rem; color:var(--text-body); line-height:1.6; margin-bottom:16px;">
            Kandelia is seeking applicants for at-large positions on our Board of Directors committed to serving immigrant and refugee communities.
          </p>
          <div style="display:flex; justify-content:center; align-items:center; flex-wrap:wrap; gap:12px;">
            <a href="assets/2026-10-Kandelia-Board-Job-Description.pdf" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">
              View Board Job Description (PDF) →
            </a>
            <a href="/careers" class="btn btn-outline btn-sm">
              Explore Careers →
            </a>
          </div>
        </div>
      </div>
    </section>

{get_testimonial_carousel_html(
    "staff-board-carousel",
    heading="Board & Leadership Perspectives",
    custom_items=[{"quote": q["quote"], "author": q["author"], "role": q["title"], "category": "Board of Directors"} for q in site_data.STAFF_BOARD_QUOTES if q["author"] == "Anne Gerry"],
    badge="Board Voices",
    lead="Perspectives from Kandelia’s Board of Directors."
)}

'''
about_html += get_footer()

with open('about.html', 'w', encoding='utf-8') as f:
    f.write(about_html)
print("about.html written successfully!")


# ==============================================================================
# 3. GENERATE get-help.html (TWO PILLARS: YOUTH & FAMILY, NO BUTTONS ON PILLARS, MAIN BUTTON ON ELIGIBILITY, NO SUPPORT BANNER)
# ==============================================================================
print("Generating get-help.html...")
help_html = get_head("Get Help & Programs | Kandelia", "Explore Kandelia's culturally responsive youth and family programs in King County.")
help_html += get_header("get-help")
help_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- PAGE HERO -->
    <section class="inner-hero" id="overview">
      <div class="w inner-hero-content">
        <span class="badge badge-teal">Community Support</span>
        <h1 class="inner-hero-title">Get Support at Kandelia</h1>
        <p class="inner-hero-lead">
          We partner with newly arrived immigrant and refugee youth and families across King County with free, culturally affirming educational, digital, and emergency navigation programs.
        </p>
      </div>
    </section>

    <!-- 1. TOP PROGRAM NAVIGATION (2 CLICKABLE ANCHOR IMAGE CARDS) -->
    <section class="section-program-nav" style="padding:48px 0; background-color:#F8FAFC; border-bottom:1px solid rgba(42,210,201,0.18);">
      <div class="w" style="max-width:960px; margin:0 auto;">
        <div class="pillars-2grid">
          <a href="#high-school" class="pillar-2card" style="text-decoration:none; color:inherit; display:flex; flex-direction:column;">
            <img src="assets/image_3.jpeg" alt="High school students participating in Kandelia youth programs" class="pillar-2card-img" loading="lazy">
            <div class="pillar-2card-body" style="padding:22px 26px;">
              <span class="badge badge-sage" style="width:fit-content; margin-bottom:8px;">Ages 14–21</span>
              <h2 style="font-size:1.35rem; color:var(--navy); margin-bottom:6px;">High School Program</h2>
              <span style="font-weight:700; color:var(--teal-dark); font-size:0.95rem;">Jump to High School Program ↓</span>
            </div>
          </a>

          <a href="#family" class="pillar-2card" style="text-decoration:none; color:inherit; display:flex; flex-direction:column;">
            <img src="assets/image_4.jpeg" alt="Parents and caregivers gathered at a Kandelia family workshop" class="pillar-2card-img" loading="lazy">
            <div class="pillar-2card-body" style="padding:22px 26px;">
              <span class="badge badge-teal" style="width:fit-content; margin-bottom:8px;">Parents &amp; Adults</span>
              <h2 style="font-size:1.35rem; color:var(--navy); margin-bottom:6px;">Family Program</h2>
              <span style="font-weight:700; color:var(--teal-dark); font-size:0.95rem;">Jump to Family Program ↓</span>
            </div>
          </a>
        </div>
      </div>
    </section>

    <!-- 2. HIGH SCHOOL PROGRAM (3 FLEXIBLE CARDS + ELIGIBILITY + CONTACT) -->
    <section id="high-school" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 44px;">
          <span class="badge badge-sage" style="margin-bottom:12px;">Ages 14–21 • Seattle World School</span>
          <h2>High School Program</h2>
          <p class="lead">Supporting newly arrived immigrant and refugee youth with academic, career, and mentorship pathways.</p>
        </div>

        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:28px; margin-bottom:44px;">
          <!-- Card 1: English Classes -->
          <div class="way-3card">
            <img src="assets/updates/DSC00283-300x200.jpg" alt="High school students gathered outdoors during Kandelia English Conversation Club" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.3rem; color:var(--navy); margin-bottom:10px;">English Classes</h3>
              <p style="margin-bottom:0;">
                Weekly Beginner’s English classes where students build on their school-day English learning, alongside Conversation Club where students practice English in real-world settings like grocery store vocabulary trips.
              </p>
            </div>
          </div>

          <!-- Card 2: Job Readiness and Career -->
          <div class="way-3card">
            <img src="assets/image_5.jpeg" alt="Kandelia youth participant outdoors with a camera" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.3rem; color:var(--navy); margin-bottom:10px;">Job Readiness and Career</h3>
              <p style="margin-bottom:0;">
                Tailored Job Readiness Training in collaboration with Seattle World School: “Get Hired” (building resumes, finding jobs, and applying) and “Follow your Dreams” (exploring career paths through classes, field trips, and guest speakers).
              </p>
            </div>
          </div>

          <!-- Card 3: Mentorship -->
          <div class="way-3card">
            <img src="assets/image_9.jpeg" alt="Seattle World School students smiling outside with a Kandelia staff mentor" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.3rem; color:var(--navy); margin-bottom:10px;">Mentorship</h3>
              <p style="margin-bottom:0;">
                Culturally responsive peer mentoring and weekly drop-in mentorship with Youth Program staff at Seattle World School—providing a safe space for academic support, advice, and connections to community resources.
              </p>
            </div>
          </div>
        </div>

        <!-- High School Eligibility & Contact -->
        <div class="eligibility-card" style="max-width:920px; margin:0 auto; background:#F8FAFC; border-radius:20px; padding:32px; border:1px solid rgba(42,210,201,0.25);">
          <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:12px;">You’re eligible if:</h3>
          <ul style="list-style-type:disc; padding-left:22px; margin-bottom:22px; font-size:0.98rem; color:var(--text-body); line-height:1.7;">
            <li>You or a family member are an immigrant, refugee, asylee, or humanitarian parolee residing in King County.</li>
            <li>For youth programs: You are between the ages of 14 and 21 and enrolled in a King County middle or high school.</li>
            <li>All languages, countries of origin, and immigration documentation statuses are embraced without barrier or disclosure requirements.</li>
          </ul>
          <div style="background:#FFFFFF; border-radius:14px; padding:20px 24px; border:1px solid rgba(30,34,170,0.12); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px;">
            <div>
              <strong style="color:var(--navy); display:block; margin-bottom:4px;">High School Program Contact</strong>
              <span style="font-size:0.95rem; color:var(--text-body);">Email <a href="mailto:help@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">help@kandelia.org</a> or call <strong>206-760-1573</strong></span>
            </div>
            <button type="button" class="btn btn-primary btn-sm open-intake-modal">Enroll or Contact Advocate →</button>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. FAMILY PROGRAM (3 FLEXIBLE CARDS + ELIGIBILITY + CONTACT) -->
    <section id="family" style="padding:80px 0; background-color:#F0FAF9; border-top:1px solid rgba(42,210,201,0.2);">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 44px;">
          <span class="badge badge-teal" style="margin-bottom:12px;">Parents &amp; Caregivers</span>
          <h2>Family Program</h2>
          <p class="lead">Equipping parents and caregivers with English classes, digital skills, and whole-family workshops.</p>
        </div>

        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(280px, 1fr)); gap:28px; margin-bottom:44px;">
          <!-- Card 1: English Classes -->
          <div class="way-3card">
            <img src="assets/updates/DSC00761-1-300x200.jpg" alt="Kandelia community participants smiling inside a classroom" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.3rem; color:var(--navy); margin-bottom:10px;">English Classes</h3>
              <p style="margin-bottom:0;">
                Multilingual adult English classes offered throughout the calendar year, including English for Beginners 1 and 2, English Conversation, English Pronunciation, and Intermediate English.
              </p>
            </div>
          </div>

          <!-- Card 2: Digital Literacy Classes -->
          <div class="way-3card">
            <img src="assets/image_7.jpeg" alt="Kandelia educational mural artwork featuring books, pencils, and learning tools" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.3rem; color:var(--navy); margin-bottom:10px;">Digital Literacy Classes</h3>
              <p style="margin-bottom:0;">
                Digital Literacy and Digital Navigation classes supporting caregivers with The Source (Seattle Public Schools portal), email, digital banking, online applications, free Wi-Fi hotspots, and subsidized home computer setups.
              </p>
            </div>
          </div>

          <!-- Card 3: Workshops -->
          <div class="way-3card">
            <img src="assets/image_4.jpeg" alt="Kandelia parents and caregivers gathered at a community workshop" class="way-3card-img" loading="lazy">
            <div class="way-3card-body">
              <h3 style="font-size:1.3rem; color:var(--navy); margin-bottom:10px;">Workshops</h3>
              <p style="margin-bottom:0;">
                Self-sufficiency workshops including Know Your Rights, Financial Literacy, Guiding Good Choices, CPR Training, How to use Canva, The Source, High School &amp; Early Childhood Education, plus healthcare and tenant rights navigation.
              </p>
            </div>
          </div>
        </div>

        <!-- Family Program Eligibility & Contact -->
        <div class="eligibility-card" style="max-width:920px; margin:0 auto; background:#FFFFFF; border-radius:20px; padding:32px; border:1px solid rgba(42,210,201,0.25);">
          <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:12px;">You’re eligible if:</h3>
          <ul style="list-style-type:disc; padding-left:22px; margin-bottom:22px; font-size:0.98rem; color:var(--text-body); line-height:1.7;">
            <li>You or a family member are an immigrant, refugee, asylee, or humanitarian parolee residing in King County.</li>
            <li>For adult workshops: You are a parent, caregiver, or adult seeking English language or digital literacy skills.</li>
            <li>All languages, countries of origin, and immigration documentation statuses are embraced without barrier or disclosure requirements.</li>
          </ul>
          <div style="background:#F0F2FA; border-radius:14px; padding:20px 24px; border:1px solid rgba(30,34,170,0.12); display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:16px;">
            <div>
              <strong style="color:var(--navy); display:block; margin-bottom:4px;">Family Program Contact</strong>
              <span style="font-size:0.95rem; color:var(--text-body);">Email <a href="mailto:help@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">help@kandelia.org</a> or call <strong>206-760-1573</strong></span>
            </div>
            <button type="button" class="btn btn-primary btn-sm open-intake-modal">Enroll or Contact Advocate →</button>
          </div>
        </div>
      </div>
    </section>

    <!-- COMMUNITY ENGAGEMENT, CHANGEMAKERS & PARTNERS -->
    <section class="section-community-engagement mangrove-pattern-light" id="community" style="padding:72px 0; border-top:1px solid rgba(30,34,170,0.10);">
      <div class="w" style="max-width:1040px; margin:0 auto;">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">Rooted in Community</span>
          <h2>Community Engagement &amp; Partners</h2>
          <p class="lead">Kandelia brings neighbors, supporters, partners, and peers together to remove barriers to immigrant and refugee success.</p>
        </div>

        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(300px, 1fr)); gap:28px;">
          <!-- Kandelia Changemakers -->
          <div style="background:#F0FAF9; border-radius:20px; padding:32px; border:1px solid rgba(42,210,201,0.28);">
            <span class="badge badge-teal" style="margin-bottom:12px;">Community Leadership</span>
            <h3 style="font-size:1.35rem; color:var(--navy); margin-bottom:12px;">Kandelia Changemakers Program</h3>
            <p style="font-size:0.98rem; color:var(--text-body); line-height:1.7; margin-bottom:14px;">
              Kandelia Changemakers are community members who are passionate about addressing systemic inequities so that immigrant and refugee families and communities can flourish. Our Changemakers draw on their unique skills and life experiences to raise funds and awareness for Kandelia’s work.
            </p>
            <p style="font-size:0.98rem; color:var(--text-body); line-height:1.7; margin:0;">
              Changemakers activate and engage their networks to champion change. Reach out to our Community Engagement team at <a href="mailto:Engagement@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">Engagement@kandelia.org</a> to learn more!
            </p>
          </div>

          <!-- Community Engagement Partners -->
          <div style="background:#F0F2FA; border-radius:20px; padding:32px; border:1px solid rgba(30,34,170,0.18);">
            <span class="badge badge-blue" style="margin-bottom:12px;">Convener Network</span>
            <h3 style="font-size:1.35rem; color:var(--navy); margin-bottom:12px;">Community Engagement Partners</h3>
            <p style="font-size:0.96rem; color:var(--text-body); line-height:1.65; margin-bottom:14px;">
              We are grateful to all our community partners, past and present, including:
            </p>
            <ul style="list-style:disc; padding-left:20px; font-size:0.95rem; color:var(--text-body); line-height:1.75; margin:0;">
              <li>Seattle World School</li>
              <li>Asian Counseling and Referral Service</li>
              <li>El Centro de la Raza</li>
              <li>Coyote Central</li>
              <li>Horn of Africa Services</li>
              <li>International Community Health Services</li>
              <li>Jack Straw Cultural Center</li>
              <li>Refugee Women’s Alliance</li>
              <li>Seattle Parks and Recreation</li>
              <li>Soccer Without Borders</li>
            </ul>
          </div>
        </div>
      </div>
    </section>

  </main>
'''
help_html += get_footer()

with open('get-help.html', 'w', encoding='utf-8') as f:
    f.write(help_html)
print("get-help.html written successfully!")


# ==============================================================================
# 4. GENERATE ways-to-give.html (EXACTLY THREE CARDS: GIVE, VOLUNTEER, PARTNER WITH UPDATED LINKS)
# ==============================================================================
print("Generating ways-to-give.html...")
ways_html = get_head("Ways to Give | Kandelia", "Explore flexible pathways to support Kandelia: direct giving, volunteering, and institutional partnerships.")
ways_html += get_header("ways-to-give")
ways_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- PAGE HERO -->
    <section class="inner-hero" id="overview">
      <div class="w inner-hero-content">
        <span class="badge badge-green">Take Action &amp; Give</span>
        <h1 class="inner-hero-title">Ways to Give &amp; Take Action</h1>
        <p class="inner-hero-lead">
          Your partnership ensures immigrant and refugee youth stay on track to graduate, while equipping newcomer parents with the tools to build economic resilience.
        </p>
      </div>
    </section>

    <!-- 1. TAKE ACTION ACCORDION CARDS (GIVE, VOLUNTEER, PARTNER) -->
    <section id="take-action" style="padding:72px 0; background-color:#FFFFFF;">
      <div class="w" style="max-width:920px; margin:0 auto;">
        <div class="section-header text-center" style="max-width:740px; margin:0 auto 40px;">
          <span class="badge badge-teal" style="margin-bottom:12px;">Take Action</span>
          <h2>Three Ways to Support Our Mission</h2>
          <p class="lead">Expand any option below to see examples and take action directly.</p>
        </div>

        <div class="faq-list" style="display:flex; flex-direction:column; gap:18px;">
          <!-- Accordion 1: Give -->
          <div class="faq-item active" id="give">
            <button type="button" class="faq-question" aria-expanded="true">
              <span>Give to Kandelia</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer" style="max-height:800px;">
              <div class="faq-answer-inner" style="padding-top:8px;">
                <p style="margin-bottom:14px;">
                  Your tax-deductible contributions directly fund high school tutoring, adult digital workshops, and emergency family relief funds. Choose from flexible one-time, monthly, or fund-designated gifts. You can also mail checks to <strong>PO Box 28058, Seattle, WA 98118</strong>, or email Xochilt at <a href="mailto:Fundraising@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">Fundraising@kandelia.org</a> for other donation options.
                </p>
                <ul style="list-style:disc; padding-left:22px; margin-bottom:20px; line-height:1.7;">
                  <li>One-time or monthly online donations</li>
                  <li>Vehicle donations through CARS (<a href="https://careasy.org/kandelia" target="_blank" rel="noopener noreferrer" style="color:var(--navy); text-decoration:underline;">careasy.org/kandelia</a>)</li>
                  <li>Check donations by mail to PO Box 28058, Seattle, WA 98118</li>
                  <li>Employer matching gifts and other giving options via Fundraising@kandelia.org</li>
                </ul>
                <div style="display:flex; gap:12px; flex-wrap:wrap;">
                  <a href="/giving" class="btn btn-primary">Go to Donate / Giving Page →</a>
                  <a href="https://kandelia-bloom.kindful.com/embeds/75568458-194c-4924-8a1b-de2cd76e4f92" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Donate Online (Kindful)</a>
                </div>
              </div>
            </div>
          </div>

          <!-- Accordion 2: Volunteer -->
          <div class="faq-item" id="volunteer">
            <button type="button" class="faq-question" aria-expanded="false">
              <span>Volunteer With Us</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner" style="padding-top:8px;">
                <p style="margin-bottom:14px;">
                  Share your skills, professional experience, and cultural empathy. Volunteers connect neighbors near and far to local immigrant and refugee youth and their families in meaningful and impactful ways.
                </p>
                <ul style="list-style:disc; padding-left:22px; margin-bottom:20px; line-height:1.7;">
                  <li>After-school tutoring and academic mentoring</li>
                  <li>Career mentoring and job readiness support</li>
                  <li>Digital literacy coaching for parents and caregivers</li>
                  <li>Event volunteering for community gatherings and our May 2027 50th Anniversary Gala</li>
                </ul>
                <a href="https://docs.google.com/forms/d/e/1FAIpQLSeXxISZyibWTeAGMH7MU5rUYerKFk0--B1PB0rmNZNR4c20HQ/viewform" target="_blank" rel="noopener noreferrer" class="btn btn-primary">
                  Sign Up to Volunteer →
                </a>
              </div>
            </div>
          </div>

          <!-- Accordion 3: Partner -->
          <div class="faq-item" id="partner">
            <button type="button" class="faq-question" aria-expanded="false">
              <span>Partner With Us</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner" style="padding-top:8px;">
                <p style="margin-bottom:14px;">
                  School districts, corporate employers, and regional foundations partner with Kandelia through institutional grants, corporate matching gifts, community sponsorships, and paid youth internship placements.
                </p>
                <ul style="list-style:disc; padding-left:22px; margin-bottom:20px; line-height:1.7;">
                  <li>Institutional grants and program sponsorships</li>
                  <li>Corporate matching gifts and workplace giving</li>
                  <li>Paid youth internship placements and career exploration</li>
                  <li>Community event sponsorships (Roots &amp; Routes and Gala)</li>
                </ul>
                <div style="display:flex; gap:12px; flex-wrap:wrap;">
                  <a href="mailto:info@kandelia.org" class="btn btn-primary">Email info@kandelia.org →</a>
                  <button type="button" class="btn btn-outline open-partner-modal" aria-label="Open partnership contact information">Partnership Details</button>
                </div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. STAY IN THE LOOP (NEWSLETTER + HUMAN VERIFICATION + SOCIAL LINKS) -->
    <section id="stay-in-the-loop" style="padding:72px 0; background-color:#F0FAF9; border-top:1px solid rgba(42,210,201,0.2);">
      <div class="w" style="max-width:780px; margin:0 auto;">
        <div class="section-header text-center" style="margin-bottom:32px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">Stay Connected</span>
          <h2>Stay in the Loop</h2>
          <p class="lead">Sign up with your name and email, or follow Kandelia on social media for community updates and event invitations.</p>
        </div>

        <form id="newsletter-signup-form" style="background:#FFFFFF; border-radius:20px; padding:32px; border:1px solid rgba(42,210,201,0.25); box-shadow:0 6px 20px rgba(30,34,170,0.04); margin-bottom:28px;">
          <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:16px; margin-bottom:16px;">
            <div>
              <label for="newsletter-first-name" style="display:block; font-size:0.9rem; font-weight:700; color:var(--navy); margin-bottom:6px;">First Name *</label>
              <input type="text" id="newsletter-first-name" name="first_name" required placeholder="First Name" style="width:100%; padding:12px 14px; border-radius:10px; border:1px solid #CBD5E1; font-size:0.98rem;">
            </div>
            <div>
              <label for="newsletter-last-name" style="display:block; font-size:0.9rem; font-weight:700; color:var(--navy); margin-bottom:6px;">Last Name *</label>
              <input type="text" id="newsletter-last-name" name="last_name" required placeholder="Last Name" style="width:100%; padding:12px 14px; border-radius:10px; border:1px solid #CBD5E1; font-size:0.98rem;">
            </div>
          </div>

          <div style="margin-bottom:18px;">
            <label for="newsletter-email-input" style="display:block; font-size:0.9rem; font-weight:700; color:var(--navy); margin-bottom:6px;">Email Address *</label>
            <input type="email" id="newsletter-email-input" name="email" required placeholder="you@example.org" style="width:100%; padding:12px 14px; border-radius:10px; border:1px solid #CBD5E1; font-size:0.98rem;">
          </div>

          <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:16px;">
            <label id="human-captcha-label" style="display:inline-flex; align-items:center; gap:12px; padding:10px 14px; background:#F8FAFC; border-radius:12px; border:1px solid #E2E8F0; cursor:pointer; user-select:none;">
              <div id="human-captcha-box" class="captcha-checkbox-box" role="checkbox" aria-checked="false" aria-label="I'm not a robot" tabindex="0" style="width:24px; height:24px; border:2px solid var(--navy); border-radius:6px; display:flex; align-items:center; justify-content:center; cursor:pointer; background:#FFFFFF; color:var(--navy); flex-shrink:0;"></div>
              <span style="font-size:0.95rem; color:var(--text-body); font-weight:600;">I'm not a robot</span>
            </label>

            <button type="submit" class="btn btn-primary btn-lg" style="min-width:160px;">Subscribe</button>
          </div>
          <div id="newsletter-feedback-msg" class="newsletter-feedback" role="alert" style="margin-top:12px; font-size:0.95rem;"></div>
        </form>

        <div style="text-align:center;">
          <p style="font-size:0.95rem; color:var(--text-muted); margin-bottom:14px; font-weight:600;">Follow Kandelia on Social Media</p>
          <div style="display:flex; justify-content:center; gap:12px; flex-wrap:wrap;">
            <a href="https://www.facebook.com/KandeliaSeattle" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Facebook →</a>
            <a href="https://www.instagram.com/kandelia_/" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">Instagram →</a>
            <a href="https://linkedin.com/company/kandelia" target="_blank" rel="noopener noreferrer" class="btn btn-outline btn-sm">LinkedIn →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. IMPACT SNAPSHOT (VERIFIED HOMEPAGE FIGURES) -->
    <section class="section-our-impact mangrove-pattern-light" id="impact-snapshot" style="padding:72px 0; border-top:1px solid rgba(30,34,170,0.10);">
      <div class="w">
        <div class="section-header text-center" style="max-width:740px; margin:0 auto 40px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">2026 Impact Snapshot</span>
          <h2>Our Community Reach</h2>
        </div>

        <div class="milestones-4grid">
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="739" style="font-size:2.6rem; font-weight:700; color:var(--navy); line-height:1.15; margin-bottom:10px;">739</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">community members served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="200" style="font-size:2.6rem; font-weight:700; color:var(--teal-dark); line-height:1.15; margin-bottom:10px;">200</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">parents and caregivers served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="143" style="font-size:2.6rem; font-weight:700; color:var(--coral); line-height:1.15; margin-bottom:10px;">143</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">high school students served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="26" style="font-size:2.6rem; font-weight:700; color:#2A6615; line-height:1.15; margin-bottom:10px;">26</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">countries represented among program participants</p>
          </div>
        </div>
      </div>
    </section>

    <!-- OUR SPONSORS (COMMUNITY BACKING — MOVED BELOW VIEW DONATION TIERS) -->
    <section class="section-sponsors" id="sponsors" style="padding:72px 0; background-color:#FFFFFF; border-top:1px solid rgba(42,210,201,0.18);">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">Community Backing</span>
          <h2>Our Sponsors &amp; Institutional Supporters</h2>
          <p class="lead">We are deeply grateful to the foundations, public agencies, and corporate partners who sponsor Roots &amp; Routes and our Celebration of Cultures Gala.</p>
        </div>

        <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(300px, 1fr)); gap:28px; max-width:1040px; margin:0 auto;">
          <div style="background:#F0FAF9; border-radius:20px; padding:28px 32px; border:1px solid rgba(42,210,201,0.28);">
            <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:14px;">Roots &amp; Routes Event Sponsors</h3>
            <ul style="list-style:disc; padding-left:20px; font-size:0.96rem; color:var(--text-body); line-height:1.8; margin:0;">
              <li>Arcora Foundation</li>
              <li>Fred Hutch</li>
              <li>Sheng-Yen Lu Foundation</li>
              <li>Puget Sound Energy</li>
              <li>Seattle Credit Union</li>
            </ul>
          </div>

          <div style="background:#F0F2FA; border-radius:20px; padding:28px 32px; border:1px solid rgba(30,34,170,0.18);">
            <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:14px;">A Celebration of Cultures Gala Sponsors</h3>
            <ul style="list-style:disc; padding-left:20px; font-size:0.96rem; color:var(--text-body); line-height:1.75; margin:0; columns:2; column-gap:20px;">
              <li>Seattle Education Association (SEA)</li>
              <li>The Vida Agency</li>
              <li>Fred Hutch</li>
              <li>King County Metro</li>
              <li>Southeast Seattle Education Coalition (SESEC)</li>
              <li>United Way of King County</li>
              <li>Arcora Foundation</li>
              <li>Stritmatter Kessler Koehler Moore</li>
              <li>Sheng-Yen Lu Foundation</li>
              <li>NextDeavor</li>
              <li>Harper Consulting Group</li>
              <li>Makari Consulting</li>
              <li>Umpqua Bank</li>
              <li>WA State Commission on Asian Pacific American Affairs (CAPAA)</li>
            </ul>
          </div>
        </div>
      </div>
    </section>
'''
ways_html += get_support_banner()
ways_html += '''
  </main>
'''
ways_html += get_footer()

with open('ways-to-give.html', 'w', encoding='utf-8') as f:
    f.write(ways_html)
print("ways-to-give.html written successfully!")


# ==============================================================================
# 5. GENERATE stories.html (AUTHENTIC STORIES + MOVING TESTIMONIALS CAROUSEL)
# ==============================================================================
print("Generating stories.html...")
stories_html = get_head("Stories & Impact | Kandelia", "Read authentic immigrant and refugee stories, client testimonials, and 2026 impact outcomes from Kandelia in Seattle.")
stories_html += get_header("stories")
stories_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- PAGE HERO -->
    <section class="inner-hero" id="overview">
      <div class="w inner-hero-content">
        <span class="badge badge-teal">Stories &amp; Impact</span>
        <h1 class="inner-hero-title">Stories &amp; Community Impact</h1>
        <p class="inner-hero-lead">
          Explore Kandelia’s 2026 Impact Report, verified program outcomes, and authentic newcomer journeys across King County.
        </p>
      </div>
    </section>

    <!-- 1. FEATURED 2026 IMPACT REPORT (PINNED TO TOP) -->
    <section class="section-report" id="metrics" style="padding:72px 0 56px; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px; text-align:center; display:flex; flex-direction:column; align-items:center;">
          <span class="badge badge-teal" style="margin-bottom:12px;">Featured Publication</span>
          <h2>2026 Community Impact Report</h2>
          <p class="lead" style="text-align:center; margin:0 auto;">Kandelia’s goal is for immigrant and refugee students to have equitable access and choice for educational and career opportunities.</p>
        </div>

        <div class="pinned-report-card">
          <div class="report-cover-box" style="background:#1F22AA; border-radius:20px; padding:32px 24px; color:#FFFFFF; display:flex; flex-direction:column; justify-content:space-between; min-height:240px; box-shadow:0 10px 30px rgba(31,34,170,0.15);">
            <div>
              <span class="badge" style="margin-bottom:12px; border:none; background:rgba(255,255,255,0.2); color:#FFFFFF; font-size:0.75rem; text-transform:uppercase; letter-spacing:0.05em; padding:4px 12px; border-radius:20px; display:inline-block;">Annual Report</span>
              <div style="font-size:1.6rem; font-weight:700; line-height:1.2; color:#FFFFFF; margin-top:8px;">2026 Impact Report</div>
            </div>
            <div>
              <img src="assets/kandelia_logo_horizontal_reverse.png" alt="Kandelia Logo" style="height:32px; width:auto; opacity:0.95; display:block;">
            </div>
          </div>

          <div class="report-details-body">
            <span class="badge badge-sage" style="margin-bottom:10px; background:#E6FAF9; color:#14857F; border-color:rgba(42,210,201,0.3);">Impact Report 2026</span>
            <h3>Serving Students, Families &amp; Communities</h3>
            <p>Read the full 2026 Impact Report PDF for program outcomes across Youth Programs, Family Programs, and Kandelia &amp; Seattle World School Summer Academy.</p>
            <ul class="report-datapoints">
              <li><svg class="icon check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true" style="width:18px;height:18px;margin-right:8px;vertical-align:-2px;"><polyline points="20 6 9 17 4 12"></polyline></svg><strong>739</strong> household &amp; community members impacted this year</li>
              <li><svg class="icon check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true" style="width:18px;height:18px;margin-right:8px;vertical-align:-2px;"><polyline points="20 6 9 17 4 12"></polyline></svg><strong>200</strong> Family Programs participants served</li>
              <li><svg class="icon check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true" style="width:18px;height:18px;margin-right:8px;vertical-align:-2px;"><polyline points="20 6 9 17 4 12"></polyline></svg><strong>143</strong> Youth Programs high school participants served</li>
              <li><svg class="icon check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" aria-hidden="true" style="width:18px;height:18px;margin-right:8px;vertical-align:-2px;"><polyline points="20 6 9 17 4 12"></polyline></svg><strong>26</strong> countries represented among program participants</li>
            </ul>
            <div style="display:flex; gap:14px; flex-wrap:wrap;">
              <a href="assets/2026-Kandelia-Impact-Report.pdf" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Download 2026 Impact Report (PDF)&nbsp;→</a>
              <a href="/impact-report-2026" class="btn btn-outline">View Report Page</a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 2. KEY IMPACT STATISTICS (VERIFIED 2026 IMPACT REPORT PDF FIGURES) -->
    <section class="section-our-impact mangrove-pattern-light" id="impact-stats" style="padding:64px 0; border-top:1px solid rgba(30,34,170,0.10); border-bottom:1px solid rgba(30,34,170,0.10);">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">2026 Report Highlights</span>
          <h2>Key Impact Statistics</h2>
        </div>

        <div class="milestones-4grid">
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="739" style="font-size:2.6rem; font-weight:700; color:var(--navy); line-height:1.15; margin-bottom:10px;">739</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">community members served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="200" style="font-size:2.6rem; font-weight:700; color:var(--teal-dark); line-height:1.15; margin-bottom:10px;">200</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">parents and caregivers served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="143" style="font-size:2.6rem; font-weight:700; color:var(--coral); line-height:1.15; margin-bottom:10px;">143</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">high school students served</p>
          </div>
          <div class="milestone-card-clean" style="text-align:center; background:#FFFFFF;">
            <div class="impact-count" data-target="26" style="font-size:2.6rem; font-weight:700; color:#2A6615; line-height:1.15; margin-bottom:10px;">26</div>
            <p style="font-size:1rem; color:var(--text-body); font-weight:600; margin:0;">countries represented among our program participants</p>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. LATEST STORIES (9 ROOTS & ROUTES + 2 RECENT UPDATES) -->
    <section style="padding:80px 0; background-color:#FFFFFF;" id="stories-grid-container">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-sage" style="margin-bottom:12px;">Participant Journeys &amp; Recent Updates</span>
          <h2>Latest Stories</h2>
          <p class="lead">Click on any story card to read the full narrative directly on this page.</p>
        </div>

        <div class="stories-3col-grid">
          <!-- Story: Sunflower & Tulip's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Sunflower &amp; Tulip&#x27;s Story"
               data-title="Sunflower &amp; Tulip&#x27;s Story"
               data-subtitle="Friendship, Cultural Identity &amp; New Beginnings in Seattle"
               data-image="assets/story_sunflower_tulip.jpg"
               data-quote="Moving to a new place on the other side of the world can feel next to impossible. But finding community made Seattle feel like home."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;The students who shared their story for this piece chose to be anonymous, and are represented with their favorite flower as their name.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;Moving to a new place is never easy, and when that place is on the other side of the world, it can feel next to impossible to adjust. That’s exactly what &lt;strong class=&quot;story-highlight&quot;&gt;Sunflower&lt;/strong&gt; and &lt;strong class=&quot;story-highlight&quot;&gt;Tulip&lt;/strong&gt;, two teens from Central Asia, faced when they left everything familiar behind and came to &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt; just over a year ago. Although they came from different countries, their stories overlap in many ways and helped them to become friends.&lt;/p&gt;
            &lt;p&gt;Sunflower, a self-described “city girl”, spent most of her life in &lt;strong class=&quot;story-highlight&quot;&gt;Astana&lt;/strong&gt;, the capital of &lt;strong class=&quot;story-highlight&quot;&gt;Kazakhstan&lt;/strong&gt;. When she and her mom decided to move to the U.S., it was important for them to find a place that felt somewhat familiar. They did tons of research when deciding where to move, looking for a community of people from Kazakhstan and people who speak Kazakh or Russian.&lt;/p&gt;
            &lt;p&gt;They soon ruled out Pennsylvania, New York, Chicago, and Alaska before settling on Seattle. Here, they felt they’d have a familiar climate while still getting the city feel, and be able to set down roots in a liberal-minded community. Sunflower shared that since she identifies as queer, she wanted to be in a city that felt welcoming and comfortable. “Younger people in Kazakhstan might be more accepting, but the older generation isn’t as open-minded.”&lt;/p&gt;
            &lt;p&gt;For Tulip’s family, the decision to move was a mix of research and connection. They considered Portland first but didn’t know anyone there to help with the immigration process. Then they found a family connection in Seattle—a friend of Tulip’s mom had a sister in the city—and that made all the difference. Even though they’d read about Seattle being expensive and rainy, they decided to take the leap.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_sunflower_2.jpg&quot; alt=&quot;Sunflower and Tulip&#x27;s journey from Central Asia to Seattle&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Once they arrived, both Sunflower and Tulip realized just how different life in Seattle was from what they knew. For Sunflower, the culture shock was immediate. Homelessness was unfamiliar to her—there are no homeless people in Astana. She also noticed that Seattle at night is much darker than her hometown, where streets are lit up all the time. Public transportation in Seattle felt limited, too, compared to the efficient options back home.&lt;/p&gt;
            &lt;p&gt;Tulip struggled with how spread out everything felt, especially in &lt;strong class=&quot;story-highlight&quot;&gt;Renton&lt;/strong&gt;, where her family first settled. In her home country, “you would go into a street, and there’s market, market, market, market!”—but in Renton she had to walk for an hour both ways to get groceries. She felt like she barely saw people out and about and wondered where everyone was. Once her family moved to a more walkable neighborhood and got a car, things started to feel better.&lt;/p&gt;
            &lt;p&gt;Both Sunflower and Tulip find comfort in the foods they grew up eating. Tulip’s favorite is mantu, a Central Asian dumpling steamed with meat and onions, often served with yogurt or a flavorful sauce. Sunflower enjoys dishes like manti, which is similar to mantu, as well as piroshky (stuffed pastries) and samsa (savory baked pastry). Cooking these dishes helps them stay connected to their roots, though Sunflower admitted she is not a fan of cooking—she laughed while telling us she has even burnt soup before, yet still prepares food for her mom after a long day.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_sunflower_3.jpg&quot; alt=&quot;Traditional Central Asian mantu dumplings&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Feeling comfortable in a new country takes time. Tulip shares that it was a dream come true to move to Seattle with her family, but her first six months here were very hard. Being here with family has helped make Seattle feel like home to her. Last summer, her family went on a road trip to California, and returning to Seattle afterward felt comforting—like coming home.&lt;/p&gt;
            &lt;p&gt;Sunflower moved here with her mom, and has a slightly different experience. “In the whole USA, we have no relatives. No one.” She’s grateful for all of the friends she’s made, but she would love to meet more people her own age who speak Russian or Kazakh. She also misses her friends and family back in Kazakhstan, and worries that her young nephew is starting to forget her. Still, she hopes that once she and her mom move to a more permanent apartment without a roommate, Seattle will feel more like home.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_sunflower_4.jpg&quot; alt=&quot;Sunflower and Tulip community connection in Seattle&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“It was very hard for me because I had nobody over here. I had a bad feeling like ‘Will I ever find a friend here?’ Then out of nowhere a very nice person came—a Sunflower popped up.”&lt;/blockquote&gt;
            &lt;p&gt;For both Tulip and Sunflower, making new friends has helped with the adjustment to living in Seattle. Tulip remembers being perceived as a cold person and an introvert when she first arrived, even though she’s friendly and outgoing.&lt;/p&gt;
            &lt;p&gt;Both laughed while sharing how they first met at school. “I think I forced her to talk with me,” Sunflower recalls. “She yapped and yapped,” Tulip remembers, “and eventually, I talked back.” They became close friends during a trip to &lt;strong class=&quot;story-highlight&quot;&gt;Camp Orkila&lt;/strong&gt;, a Pacific Northwest favorite.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_sunflower_5.jpg&quot; alt=&quot;Students building friendship during the Camp Orkila trip&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Something the two have in common is being thrust into adult responsibilities that most teenagers never experience. They became translators, navigators, and primary support for their families—managing everything from green card applications to technology challenges. “I had to grow up fast,” Tulip explains. “Dealing with debit cards, transportation passes, phone plans—things I never thought about before.” While this was challenging, Tulip also feels proud and confident she’ll be able to take care of herself if she moves to another city for college. In addition to their at-home responsibilities, both Tulip and Sunflower take classes at &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt; and are part of the Running Start program.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_sunflower_6.jpg&quot; alt=&quot;Seattle World School and Kandelia youth community&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“Starting a new life is super hard and you will struggle a lot. In time it will get better, and you will finally see that you’re doing so much better than you could have imagined.”&lt;/blockquote&gt;
            &lt;p&gt;What advice would Sunflower and Tulip offer to someone moving to Seattle from another country? Brace yourself for challenges and believe that you can navigate them. Tulip acknowledges that starting fresh in a new environment is never easy, but she reminds others that it’s okay not to have everything figured out right away.&lt;/p&gt;
            &lt;p&gt;With your support, Kandelia helps students like Tulip and Sunflower find community and belonging in their new Seattle home.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_sunflower_tulip.jpg" alt="Sunflower &amp; Tulip&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Sunflower &amp; Tulip&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Sunflower (from Astana, Kazakhstan) and Tulip navigated the shock of relocating across the world, bonded at Seattle World School, and found their voices through Kandelia&#x27;s welcoming community.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Patrick's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Patrick&#x27;s Story"
               data-title="Patrick&#x27;s Story"
               data-subtitle="From Kenya to Seattle World School: Resilience, Rain &amp; Academic Growth"
               data-image="assets/story_patrick.jpg"
               data-quote="Seattle is my favorite! SWS and Kandelia helped me adjust to life in America, learn English, and believe in my future."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;Now a soon-to-be graduate of the University of Washington, Patrick reflects on arriving in Seattle from Kenya at 16 and building community through Kandelia.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;We met &lt;strong class=&quot;story-highlight&quot;&gt;Patrick&lt;/strong&gt; when he was 16 years old and had just moved to &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt; from &lt;strong class=&quot;story-highlight&quot;&gt;Kenya&lt;/strong&gt;. After enrolling at &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt; (SWS), he got connected with Kandelia and started building a community for himself here. Today, he shares his journey, the support that helped him along the way, and his plans to give back to the city he loves.&lt;/p&gt;
            &lt;p&gt;Patrick’s journey to Seattle began when his mother, who had come to the U.S. as a refugee in 2008, sponsored him to join her in 2014. Adjusting to life in a new country came with its challenges and moments of discovery. For Patrick, one of the first surprises was the bathrooms. He laughed, recalling his initial reaction: “This is so sustainable! You just flush, just like that! This is so easy!”&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_patrick_2.jpg&quot; alt=&quot;Patrick working on a woodworking project during high school in Seattle&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
              &lt;figcaption class=&quot;story-interstitial-caption&quot;&gt;Hands-on learning during Patrick’s high school years in Seattle.&lt;/figcaption&gt;
            &lt;/figure&gt;
            &lt;p&gt;Although Patrick arrived with a basic understanding of English, he noted that many people often spoke too fast. “I knew how to say ‘hi’, ‘how are you?’, but sometimes I would miss what people were saying because they were talking too fast. I would struggle with complex words.”&lt;/p&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“For me, that’s how I connected to the school when I was here—through Kandelia. Kandelia brings the community. Sometimes it’s very hard to feel that belonging, but with Kandelia you feel like there is a sense of community.”&lt;/blockquote&gt;
            &lt;p&gt;Enrolling at Seattle World School, a public school designed for newcomers, meant Patrick was surrounded by other students who were newly arrived and learning English. It also meant he found Kandelia, where he became involved in every program he could: soccer, homework help, field trips, and Saturday school, to name a few.&lt;/p&gt;
            &lt;p&gt;Patrick quickly grew to love Seattle. “Oh my god, Seattle is my favorite! I love the rain—people hate the rain, I love rain. I think all four seasons are beautiful,” he shared. “Seattle is just unique. It feels like home, because it’s the home I’ve known since coming to the U.S.” Now completing a degree in Community, Environment, and Planning at the &lt;strong class=&quot;story-highlight&quot;&gt;University of Washington&lt;/strong&gt;, he hopes to work with the Department of Transportation and already volunteers with Kandelia’s Food Access Program.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_patrick_3.jpg&quot; alt=&quot;Patrick volunteering with Kandelia&#x27;s Food Access Program&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
              &lt;figcaption class=&quot;story-interstitial-caption&quot;&gt;Patrick volunteering with Kandelia’s Food Access Program, packing fresh produce for local families.&lt;/figcaption&gt;
            &lt;/figure&gt;
            &lt;p&gt;Amidst all the new experiences in the U.S., Patrick has held on to his Kenyan roots. Christmas is especially meaningful to him and his family, who cook traditional dishes like chapati and mukimo during the holiday season.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_patrick_4.jpg&quot; alt=&quot;Patrick studying at the University of Washington library&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
              &lt;figcaption class=&quot;story-interstitial-caption&quot;&gt;Patrick studying at the University of Washington as he prepares to graduate in Community, Environment, and Planning.&lt;/figcaption&gt;
            &lt;/figure&gt;
            &lt;p&gt;Patrick’s journey from Kenya to Seattle has helped shape his passions and goals. As he looks forward to his future, he is eager to continue making a positive impact on the community that embraced him.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_patrick.jpg" alt="Patrick&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Patrick&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Arriving from Kenya at 16, Patrick adjusted to Seattle&#x27;s fast-paced English, embraced the rain, and flourished at Seattle World School with support from Kandelia&#x27;s teachers and mentors.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Ana's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Ana&#x27;s Story"
               data-title="Ana&#x27;s Story"
               data-subtitle="Courage, Chemistry &amp; Building a Future from Oaxaca to Seattle"
               data-image="assets/story_ana.jpg"
               data-quote="Even when things are hard, you have to keep moving forward. Kandelia gave me the confidence to excel in school and pursue my dreams."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;This story is about a student’s move from Oaxaca to Seattle. The name has been changed as requested by the student.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;When we first talked to &lt;strong class=&quot;story-highlight&quot;&gt;Ana&lt;/strong&gt;, a 19-year-old who has been in &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt; only two months, she was a little reserved. As we asked her questions about what she liked, we got to the topic of food and that really got the conversation rolling. She easily shared her top three favorites: pozole, mole, and tamales (the mole kind)—always paired with a Mexican Coke.&lt;/p&gt;
            &lt;p&gt;Ana is from &lt;strong class=&quot;story-highlight&quot;&gt;San Pedro el Alto&lt;/strong&gt;, a small town nestled in the Central Valley of &lt;strong class=&quot;story-highlight&quot;&gt;Oaxaca&lt;/strong&gt;, &lt;strong class=&quot;story-highlight&quot;&gt;Mexico&lt;/strong&gt;. Her move to Seattle has her navigating a world very different from where she grew up. San Pedro el Alto is a close-knit community surrounded by nature, where traditions like Día de los Muertos and celebrations of the Mexican Revolution bring people together. “Here, those traditions aren’t the same,” Ana says, noting how much she misses the vibrant culture of her hometown.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_ana_2.jpg&quot; alt=&quot;Ana reflecting on her roots in Oaxaca, Mexico&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“He was so sad and asked me why I wasn’t leaving. He said he didn’t want to go if I wasn’t going. I didn’t want him to go through that alone, so I decided I had to come.”&lt;/blockquote&gt;
            &lt;p&gt;The decision to come to Seattle was difficult for Ana. She had an older brother already living here, and her mom and younger brother were moving to join him. Her father, however, was staying in Mexico. Ana couldn’t imagine leaving her father alone, and at first planned to stay with him—until her younger brother, whom she helped raise since she was 10, asked why she wasn’t boarding the plane.&lt;/p&gt;
            &lt;p&gt;At first, Ana’s father was hurt by her decision to leave, and the distance has made communication challenging. Yet Ana is grateful to be with her siblings and to explore a new chapter in her life. She shared that it’s hard to live away from family, but she finds Seattle beautiful and has been struck by the city’s abundance of nature.&lt;/p&gt;
            &lt;p&gt;Each day, Ana takes the bus to school, where she enjoys her math and chemistry classes. Though math can be tough, she admires her teacher’s charisma, and she loves the hands-on experiments in chemistry. After school, Ana participates in Kandelia’s Job Readiness Training program, which is helping her build skills for her future. In her free time, she likes to play basketball.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_ana_3.jpg&quot; alt=&quot;Ana participating in Seattle school and Kandelia programs&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Ana finds comfort in the little things that remind her of home: the sound of rain, the trees, and even the storms, which feel familiar. However, she’s not a fan of Seattle’s early sunsets and dark winter days. And while she appreciates Seattle’s beauty, the visible homelessness near her neighborhood worries her, a sentiment shared by many of her newcomer peers.&lt;/p&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“Come to Seattle instead. There is protection and support for immigrants in Seattle.”&lt;/blockquote&gt;
            &lt;p&gt;Despite these challenges, Ana remains hopeful. She’s slowly exploring the city—from downtown Seattle to its many lakes—and discovering what it takes to build a life in a new place, one step at a time. With your support, Kandelia helps students like Ana find community and belonging in their new Seattle home.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_ana.jpg" alt="Ana&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Ana&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">A 19-year-old student from San Pedro el Alto in Oaxaca, Mexico, Ana overcame separation from her father and language barriers to master math, chemistry, and English with Kandelia&#x27;s guidance.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: A Mother's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: A Mother&#x27;s Story"
               data-title="A Mother&#x27;s Story"
               data-subtitle="Fleeing Violence in El Salvador to Protect Her Children &amp; Build a Life in Seattle"
               data-image="assets/story_mother.jpg"
               data-quote="Thanks to the good people I met at Kandelia, my son was able to study and we found safety, dignity, and real hope."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;This story comes directly from a parent who has received Kandelia’s support. She asked us to share her experience moving from El Salvador to Seattle.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;I want to share with you the story of my life in &lt;strong class=&quot;story-highlight&quot;&gt;El Salvador&lt;/strong&gt;. I am a mother of two children, with a stable job that my whole family depended on. I never imagined that one day I would have to leave my country, much less be separated from my family.&lt;/p&gt;
            &lt;p&gt;However, I lived in an environment filled with violence, and the most painful thing was when people tried to kill my son. That was the moment that made me make the hardest decision of my life: to separate from my family and move to the United States.&lt;/p&gt;
            &lt;p&gt;Moving to another country is not easy, especially when you risk your life and that of your child in the hope of finding a better future. My journey began by leaving El Salvador and crossing &lt;strong class=&quot;story-highlight&quot;&gt;Guatemala&lt;/strong&gt; and &lt;strong class=&quot;story-highlight&quot;&gt;Mexico&lt;/strong&gt;, where we walked for hours and hours through the desert before crossing the river into the United States. At many points we had no food or water, and the conditions in the vehicles were unbearable.&lt;/p&gt;
            &lt;p&gt;In 2012, we arrived in &lt;strong class=&quot;story-highlight&quot;&gt;Los Angeles&lt;/strong&gt;, California. A cousin welcomed me, but a week later I was told I had to leave. I didn’t know what to do or where to go. Then, a friend of my sister’s met us in &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt;, where we started over.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_mother_2.jpg&quot; alt=&quot;Finding safety and community in Seattle through Kandelia&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“Thanks to the good people I met—whom today I call my angels—my son was able to start studying at Seattle World School. It was there that I really understood there are organizations that support immigrants and refugees.”&lt;/blockquote&gt;
            &lt;p&gt;When we arrived here, I was told that my son could not study because he did not have documents. Finding &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt; and Kandelia changed everything for our family. I am deeply grateful to God and my angels for giving us a new opportunity. Although I am not with my whole family, I have found an adoptive family here, which makes me feel safe and at home.&lt;/p&gt;
            &lt;p&gt;Today I can say that I am a woman, a mother, a friend, and a support for all those who, like me, had to leave their country of origin and be separated from their loved ones. Thank you, and I hope more people will join in donating to Kandelia so we can give light to more people in need.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_mother.jpg" alt="A Mother&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">A Mother&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">A courageous mother who fled life-threatening violence in El Salvador shares her journey of finding safety, school enrollment, and whole-family stability through Kandelia.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Vidia's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Vidia&#x27;s Story"
               data-title="Vidia&#x27;s Story"
               data-subtitle="Years of Resettlement from Iran to Running Start College Scholar"
               data-image="assets/story_vidia.jpg"
               data-quote="Every challenge I faced made me stronger. Kandelia gave me the resources to conquer transit, master English, and dream big."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;The student who shared their story for this piece chose to be anonymous—their name has been changed here.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;Kandelia’s students and families come from all over the world. Each arrives in &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt; under different circumstances and for countless reasons, but almost all share one thing: the hope for a future full of opportunities.&lt;/p&gt;
            &lt;p&gt;&lt;strong class=&quot;story-highlight&quot;&gt;Vidia&lt;/strong&gt; didn’t know what to expect when she first arrived in Seattle. Her family had spent years in the resettlement process, moving first from her home country of &lt;strong class=&quot;story-highlight&quot;&gt;Iran&lt;/strong&gt; to &lt;strong class=&quot;story-highlight&quot;&gt;Turkey&lt;/strong&gt;. She spent six years in Turkey, but her memories there are shaped by racism and a feeling of not belonging. After six years, her family finally moved to the United States.&lt;/p&gt;
            &lt;p&gt;Vidia was connected to Kandelia soon after arriving in Seattle. In her earliest days at &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt;, she remembers getting lost on the way home after Kandelia’s English class. The bus routes were confusing, and her phone died so she couldn’t navigate on her own. A Kandelia staff member stayed and took the bus with her to make sure she got home safely. Small moments like these reflect what community means: showing up for immigrant and refugee youth not just in classrooms, but in everyday life.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_vidia_2.jpg&quot; alt=&quot;Vidia navigating Seattle with support from Kandelia&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Once in Seattle, Vidia stayed for a short time with relatives in a small, crowded apartment. Things began to change when her family moved in with a host family who helped them adjust. “She was a really nice lady,” Vidia says of her host. “She showed us around. We went to some parks, some beaches. She really helped us, like getting our IDs and documents. It really felt like I was in the United States.”&lt;/p&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“The opportunities I have here… I can do Running Start, going to high school and also college, and have job opportunities. I just want to be a leader, you know.”&lt;/blockquote&gt;
            &lt;p&gt;Now, a few years later, Vidia is a high school senior enrolled in Running Start, balancing college courses, high school classes, student government, and a part-time job. She hopes to attend a great university and eventually law school. Outside of school, she enjoys at-home dance breaks and “getting hot chocolate… sleeping with the sound of rain,” embracing small comforts after a life full of change.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_vidia_3.jpg&quot; alt=&quot;Vidia thriving in Running Start and student leadership&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Seattle has offered a new beginning that has started to feel like home for Vidia. Please consider supporting Kandelia so students like Vidia can continue to pursue their education, discover their passions, and shape their futures.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_vidia.jpg" alt="Vidia&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Vidia&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">After years in refugee resettlement moving from Iran through Turkey, Vidia arrived in Seattle, mastered English and transit systems, and is now thriving in Running Start college courses.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Vera's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Vera&#x27;s Story"
               data-title="Vera&#x27;s Story"
               data-subtitle="A Love for Animals, Island Roots &amp; Finding Belonging on Stage"
               data-image="assets/story_vera.jpg"
               data-quote="The community being built here is full of kindness. Kandelia is like a family that always has your back."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;The student who shared their story for this piece chose to be anonymous—their name has been changed here.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;Animals have always played a central role in &lt;strong class=&quot;story-highlight&quot;&gt;Vera’s&lt;/strong&gt; life. Growing up on a relatively remote island in the &lt;strong class=&quot;story-highlight&quot;&gt;Philippines&lt;/strong&gt;, he collected animal figurines and rescued stray dogs, cats, and even turtles. “We lived in a rural area,” he shares, “so every time we would go out, we would hear meows and tiny barks, and we’d rescue them.” Perhaps the most important was &lt;strong class=&quot;story-highlight&quot;&gt;Ocho&lt;/strong&gt;, a beloved dog who was a huge part of Vera’s childhood.&lt;/p&gt;
            &lt;p&gt;Vera’s parents first introduced the idea of moving to the United States when he was in ninth grade. It wasn’t until the move was weeks away that it all became real—leaving the Philippines, his loved ones, and Ocho, who had recently developed a brain tumor.&lt;/p&gt;
            &lt;p&gt;The move to &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt; was a huge change. “At first, I didn’t like Seattle,” he said, describing a traumatic experience being yelled at by a stranger on the street. The city felt intimidating and unfamiliar, a sharp contrast to the safe, rural environment he had known before.&lt;/p&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“I liked it because the community being built here is so amazing and diverse. It’s my first time being around people who don’t speak my language, but they also faced the same struggles I did, which gives a sense of comfort.”&lt;/blockquote&gt;
            &lt;p&gt;Despite the challenges, he quickly found a sense of belonging at &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt; and in Kandelia’s programs—even performing as a singer at Kandelia’s Back to School Fair. “If the school cannot provide it, there’s Kandelia,” he says. Through Kandelia’s Student Success Coaching program, he receives guidance on job applications and planning toward his goal of becoming a veterinarian.&lt;/p&gt;
            &lt;p&gt;Apart from high school and Kandelia programs, Vera also takes part in Running Start, taking college courses alongside his high school studies, and enjoys gaming, K-dramas, and anime. During Vera’s first months in Seattle, Ocho had to be put to sleep back home—a heartbreaking loss that only strengthened Vera’s commitment to becoming a veterinarian.&lt;/p&gt;
            &lt;p&gt;Like many newcomers, Vera’s first year in the U.S. was marked by loss, but also new connections and possibilities. Thank you for supporting Kandelia and students like Vera.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_vera.jpg" alt="Vera&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Vera&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Growing up on a remote island rescuing animals, Vera faced early hardships in Seattle before finding a vibrant multicultural community at Seattle World School and performing at Kandelia&#x27;s fair.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Silvia's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Silvia&#x27;s Story"
               data-title="Silvia&#x27;s Story"
               data-subtitle="A Venezuelan Mother&#x27;s Courage: Overcoming Hardship with Faith and Gratitude"
               data-image="assets/story_silvia.jpg"
               data-quote="No importan las dificultades, siempre hay un nuevo comienzo. Gracias a Kandelia por abrirnos las puertas con tanto amor."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;The mother who shared her story for this piece chose to be anonymous—her name has been changed here. Presented in both Spanish and English.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;Hoy quiero compartir una parte de mi historia. No lo hago solo por mí, sino por todas las personas que, como yo, algún día tuvieron que dejar su tierra para buscar un futuro mejor. / Today I want to share a part of my story—not only for me, but for all the people who, like me, had to leave their home to find a better future.&lt;/p&gt;
            &lt;p&gt;En el año 2018 salí de mi país &lt;strong class=&quot;story-highlight&quot;&gt;Venezuela&lt;/strong&gt;, junto a mi hijo menor. La situación que vivíamos era muy dura: la escasez de alimentos, los constantes cortes de luz, la falta de agua, la inseguridad… Recuerdo que estuvimos tres días buscando carne o pollo y no encontramos nada. Solo queso. / In 2018, I left Venezuela with my younger son due to severe shortages of food, electricity, and water—forcing us to start new in an unfamiliar place.&lt;/p&gt;
            &lt;p&gt;Primero llegamos a &lt;strong class=&quot;story-highlight&quot;&gt;Perú&lt;/strong&gt;. Luego, en 2022, tuvimos la oportunidad de reunirnos con mi hija en &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt;. Salimos con lo poco que cabía en dos maletas, pero con el corazón lleno de emoción: mis hijos volverían a estar juntos y yo conocería a mi primera nieta. / First we arrived in Peru, and later in 2022 we reunited with my daughter in Seattle, carrying two suitcases and hearts full of hope.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_silvia_2.jpg&quot; alt=&quot;Silvia reuniting with family in Seattle&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Gracias a mi hijo, conocí &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt; y después la organización Kandelia. En Kandelia pude estudiar computación y obtener mi primer certificado en Estados Unidos. También estudié inglés, y ahora puedo defenderme y avanzar. / Through my son, I found Kandelia, where I earned my first computing certificate in the United States and studied English so I can advocate for myself.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_silvia_3.jpg&quot; alt=&quot;Silvia celebrating her computing and English milestones at Kandelia&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“Nunca subestimen la fuerza que nace cuando se ama a la familia y cuando se sueña con un futuro diferente. Cada paso, incluso los más difíciles, nos acercan a una nueva oportunidad.”&lt;/blockquote&gt;
            &lt;p&gt;Por eso quiero agradecer a todo el personal que hace posible esta organización. Si algo he aprendido como madre soltera, como latina y como inmigrante, es que sí podemos salir adelante con fe, trabajo y esperanza. / Thank you to everyone who believes in immigrants and supports Latino families. With faith, work, love, and hope, each difficult step moves us closer to a new opportunity. Muchas gracias.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_silvia.jpg" alt="Silvia&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Silvia&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Leaving Venezuela in 2018 through Peru, Silvia reunited with her daughter in Seattle, learning English, volunteering, and finding compassionate support from Kandelia&#x27;s family team.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Leslie's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Leslie&#x27;s Story"
               data-title="Leslie&#x27;s Story"
               data-subtitle="One Week to Decide: From Shaking with Fear to Speaking with Confidence"
               data-image="assets/story_leslie.jpg"
               data-quote="When I arrived I was shaking with fear. Now I know I can speak up, make friends, and succeed anywhere."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;The student who shared their story for this piece chose to be anonymous—their name has been changed here.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;&lt;strong class=&quot;story-highlight&quot;&gt;Leslie&lt;/strong&gt; had one week to decide whether to come to the United States. Her aunt and uncle, already living in &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt;, offered to support her if she wanted to help accompany her two younger cousins. In the end, her goal of learning English was the deciding factor. “Here I’m going to learn English faster,” she says. Still, she was nervous about being judged for not speaking English yet.&lt;/p&gt;
            &lt;p&gt;Leslie says that when she first arrived in Seattle she was afraid. “I’m not going to lie, I was kind of shaking.” She didn’t have many expectations, and everything felt unfamiliar. “I’m also from a city, but not like this. When I got here I just saw buildings, buildings, buildings.”&lt;/p&gt;
            &lt;p&gt;Making friends made the biggest difference in adjusting to life in Seattle. “Everything was in English, and I was like, ‘What about me, stuck in the corner?’” she recalls. “But then I started to get to know other people from other countries. We talked and I said to myself, ‘I can adapt over time. Let’s give it a chance.’”&lt;/p&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“No matter what level of English someone has at the beginning, they get encouragement that it’s ok and that they can learn.”&lt;/blockquote&gt;
            &lt;p&gt;Even though she’s still fairly new to Seattle, Leslie found her comfort zone at &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt;, where speaking English doesn’t feel scary. Through Kandelia’s Beginner English and English Conversation classes, she receives support without judgment and stays focused on her goals.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_leslie_2.jpg&quot; alt=&quot;Leslie building confidence in English at Seattle World School&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Looking ahead, Leslie is interested in studying law or psychology—particularly supporting teenagers. “I understand how they think,” she says. “I want to support them in those moments when they don’t have anyone else, so they don’t have to keep things to themselves.”&lt;/p&gt;
            &lt;p&gt;If Leslie could give advice to someone new coming to Seattle, she’d keep it simple: “More than anything, don’t be afraid to come to a place you don’t know. Once you’ve arrived you’ll look back and realize you’ve learned more than you ever expected.” Thank you for supporting Kandelia’s work with students finding their footing in a new place.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_leslie.jpg" alt="Leslie&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Leslie&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">With just one week to make a life-changing decision to move to the US, Leslie overcame language anxiety at Seattle World School and built confidence in Kandelia&#x27;s English conversation circles.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Story: Merida's Story -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read full story: Merida&#x27;s Story"
               data-title="Merida&#x27;s Story"
               data-subtitle="From &#x27;I&#x27;m in a Freezer!&#x27; to College Running Start Excellence"
               data-image="assets/story_merida.jpg"
               data-quote="People here are so kind and helpful. At Kandelia, they never let you feel like you are alone."
               data-story-html="
          &lt;div class=&quot;story-editorial-article&quot;&gt;
            &lt;p class=&quot;story-lead-in&quot;&gt;The student who shared their story for this piece chose to be anonymous—their name has been changed here.&lt;/p&gt;
            &lt;p class=&quot;story-dropcap-para&quot;&gt;&lt;strong class=&quot;story-highlight&quot;&gt;Merida&lt;/strong&gt; knew almost nothing about &lt;strong class=&quot;story-highlight&quot;&gt;Seattle&lt;/strong&gt; when faced with the choice of whether to move here—not even how to spell it. Her dad was already living here, and he told her that it rained a lot, that it was cold, and that people were very kind. He also shared that Seattle is welcoming and has opportunities for immigrants, so Merida decided to join him.&lt;/p&gt;
            &lt;p&gt;Merida’s first thought when she arrived? “I’m in a freezer!” Even wearing a jacket, gloves, and a hat off the airplane, she was shaking from the shock of leaving a warm climate. She also found her dad was right about the people: “I feel like every time they have the opportunity, they smile at you! Sometimes I’m waiting for my bus and people tell me to have a nice day, and in my head I’m like ‘What? I don’t even know you.’”&lt;/p&gt;
            &lt;p&gt;At &lt;strong class=&quot;story-highlight&quot;&gt;Seattle World School&lt;/strong&gt;, Merida is enrolled in Running Start, taking college courses alongside high school. Pre-calculus, she admits, is “almost a nightmare,” and at first her college professor’s slang was hard to follow. Over time she got used to his way of speaking—and even laughed learning how scientists taught a rat to play basketball.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_merida_2.jpg&quot; alt=&quot;Merida adjusting to Seattle weather and friendly neighbors&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_merida_3.jpg&quot; alt=&quot;Merida studying in Running Start and Seattle World School&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;blockquote class=&quot;story-pull-quote&quot;&gt;“I especially valued learning from teachers who have lived the experiences they teach about. A history class about Africa, led by a teacher from the continent, gave her insights she hadn’t had before.”&lt;/blockquote&gt;
            &lt;p&gt;Outside the classroom, Merida loves to draw while listening to Queen (“ninety-five percent of the songs in my playlist”) and watches Adam Sandler comedies with her family. Every year since enrolling, she has participated in Kandelia’s summer program, where warm, welcoming staff helped her earn graduation credits and build confidence.&lt;/p&gt;
            &lt;figure class=&quot;story-interstitial-figure&quot;&gt;
              &lt;img src=&quot;assets/story_merida_4.jpg&quot; alt=&quot;Merida participating in Kandelia&#x27;s summer program&quot; class=&quot;story-interstitial-img&quot; loading=&quot;lazy&quot;&gt;
            &lt;/figure&gt;
            &lt;p&gt;Merida has come a long way since arriving in the “freezer” we Seattleites call home. Her advice to newcomers in Seattle? “Always have an umbrella or something waterproof.” With your support, Kandelia continues providing the classes, mentorship, and encouragement immigrant students need to thrive.&lt;/p&gt;
          &lt;/div&gt;
        ">
            <div class="story-square-img-wrap">
              <img src="assets/story_merida.jpg" alt="Merida&#x27;s Story" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-coral" style="width:fit-content; margin-bottom:6px;">Roots &amp; Routes</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Merida&#x27;s Story</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Arriving bundled up in winter, Merida quickly warmed to Seattle&#x27;s kind people, conquering college-level courses through Running Start with academic encouragement from Kandelia.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Update: Summer School 2025 Recap -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read update: Summer School 2025 Recap"
               data-title="Summer School 2025 Recap"
               data-subtitle="July 14 – August 15, 2025 • Credit Recovery &amp; Enrichment"
               data-image="assets/updates/IMG_8931-300x225.jpg"
               data-quote="88 students passed their classes and met attendance requirements to gain credit towards graduation."
               data-story-html="&lt;div class=&quot;story-editorial-article&quot;&gt;&lt;p style=&quot;margin-bottom:1.25rem; line-height:1.7;&quot;&gt;Kandelia’s 2025 summer school program ran from July 14th to August 15th. Students attended classes Monday through Thursdays 9am to 12pm, followed by Kandelia’s after-school enrichment activities. Weekly field trips took place on Wednesday afternoons. This year’s classes included Biology, Physics, Language Arts, Algebra, Geometry, World History, Pre-Calculus, and Reading.&lt;/p&gt;&lt;p style=&quot;margin-bottom:1.25rem; line-height:1.7;&quot;&gt;This is a valuable program for the many immigrant and refugee students who need to catch up on content and credit towards graduation. Our students often come to Seattle with disrupted education or credits that won’t transfer to U.S. schools. Needing to work to help support themselves and their family is the most common barrier to student participation in this program. For the past three years Kandelia has offered a $500 stipend for students who pass both classes and meet the program’s 80% attendance requirements (4 absences or less), helping to offset the opportunity cost of participating in this program. This has resulted in consistently high program enrollment and completion. Students who are unbanked are able to cash their checks thanks to Kandelia’s partnership with Columbia Bank.&lt;/p&gt;&lt;h3 style=&quot;font-size:1.15rem; color:var(--navy); margin:18px 0 10px;&quot;&gt;Summer School By the Numbers&lt;/h3&gt;&lt;ul style=&quot;list-style:disc; padding-left:22px; margin-bottom:1.25rem; line-height:1.7;&quot;&gt;&lt;li&gt;122 students enrolled and 97 participated&lt;/li&gt;&lt;li&gt;88 students passed their classes and met attendance requirements to gain credit towards graduation&lt;/li&gt;&lt;li&gt;87 students earned $500 stipends, and one student who only needed to pass a Pre-Calculus class earned a $250 stipend 20 students participated in Kandelia’s after-school programming&lt;/li&gt;&lt;li&gt;13 students had perfect attendance&lt;/li&gt;&lt;li&gt;13 students received check cashing support&lt;/li&gt;&lt;/ul&gt;&lt;/div&gt;">
            <div class="story-square-img-wrap">
              <img src="assets/updates/IMG_8931-300x225.jpg" alt="Summer School 2025 Recap" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-teal" style="width:fit-content; margin-bottom:6px;">Program Update • Summer 2025</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Summer School 2025 Recap</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Kandelia&#x27;s 2025 summer school program (July 14 – August 15) supported 97 participating students with core classes, field trips, and $500 stipends.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
          <!-- Update: Roots & Routes: Our Stories, Our Futures -->
          <div class="story-square-card open-story-reader"
               role="button" tabindex="0"
               aria-label="Read update: Roots &amp; Routes: Our Stories, Our Futures"
               data-title="Roots &amp; Routes: Our Stories, Our Futures"
               data-subtitle="Alumni Storytelling &amp; Community Gathering"
               data-image="assets/updates/PXL_20250411_001000983-300x225.jpg"
               data-quote="Don’t be afraid to dream big, you don’t know what you can do until you start doing it."
               data-story-html="&lt;div class=&quot;story-editorial-article&quot;&gt;&lt;p style=&quot;margin-bottom:1.25rem; line-height:1.7;&quot;&gt;This April, we held a small event called Roots &amp;amp; Routes: Our Stories, Our Futures, where Kandelia alumni shared their experiences, joys, challenges, and the kinds of support that made the biggest impact in their transition to life in the US. Guests had the opportunity to learn more about what it’s like to be a newcomer, and the things we can all do to provide the environment newly arrived immigrants and refugees need.&lt;/p&gt;&lt;p style=&quot;margin-bottom:1.25rem; line-height:1.7;&quot;&gt;We heard a lot from our speakers about the hardships faced in their transition to the US, but we also heard pieces of hope and guidance that give us direction as we continue our work. One of our speakers, who recently graduated from the UW Foster School of Business and now works in DEI, shared a valuable and timely reminder: that this work matters “because of people like me – those who may start out with less but have so much to offer when given the chance.” She shared how isolating it can feel to be an immigrant in a place where you don’t speak the language, but how she found strength in connection. Through support at Seattle World School, she learned that “with clear direction students could make decisions with more confidence and hope.”&lt;/p&gt;&lt;p style=&quot;margin-bottom:1.25rem; line-height:1.7;&quot;&gt;Another of our speakers finished her story by offering the advice, “Don’t be afraid to dream big, you don’t know what you can do until you start doing it.” We are honored to have played a role in the lives of these newcomers, and hope stories like theirs can continue to be reminders of the power of community in supporting our immigrant and refugee neighbors.&lt;/p&gt;&lt;h3 style=&quot;font-size:1.15rem; color:var(--navy); margin:18px 0 10px;&quot;&gt;A huge thank you to the following organizations who sponsored this event!&lt;/h3&gt;&lt;/div&gt;">
            <div class="story-square-img-wrap">
              <img src="assets/updates/PXL_20250411_001000983-300x225.jpg" alt="Roots &amp; Routes: Our Stories, Our Futures" class="story-img-square" loading="lazy">
            </div>
            <div class="story-square-body">
              <span class="badge badge-teal" style="width:fit-content; margin-bottom:6px;">Community Event • April</span>
              <h3 style="font-size:1.25rem; color:var(--navy); margin-bottom:8px;">Roots &amp; Routes: Our Stories, Our Futures</h3>
              <p style="color:var(--text-body); line-height:1.6; font-size:0.96rem; margin-bottom:0;">Kandelia alumni shared their experiences, challenges, and words of hope at our Roots &amp; Routes storytelling gathering.</p>
              <div style="display:flex; justify-content:flex-start; align-items:center; margin-top:auto; padding-top:16px; border-top:1px solid #F0F2FA;">
                <button class="card-link-btn" type="button" style="background:none; border:none; padding:0; cursor:pointer; font-weight:700; color:var(--navy); font-size:0.98rem; display:inline-flex; align-items:center; gap:6px;">
                  Read Story <span aria-hidden="true">→</span>
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- 4. PAST UPDATES & ARCHIVE (EXPANDABLE / SECONDARY) -->
    <section class="section-archive" id="archive" style="padding:64px 0 80px; background-color:#F8FAFC; border-top:1px solid rgba(30,34,170,0.08);">
      <div class="w" style="max-width:920px; margin:0 auto;">
        <div class="section-header text-center" style="max-width:700px; margin:0 auto 32px;">
          <span class="badge badge-blue" style="margin-bottom:10px;">Historical Newsletter Archive</span>
          <h2 style="font-size:1.75rem;">Past Updates &amp; Archive</h2>
          <p class="lead" style="font-size:0.98rem;">Previous seasonal program recaps preserved with their original dates and historical context.</p>
        </div>

        <div class="faq-list" style="display:flex; flex-direction:column; gap:16px;">
          <div class="faq-item">
            <button type="button" class="faq-question" aria-expanded="false">
              <span>Summer School 2024 Recap (Archived • Summer 2024)</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner" style="padding-top:8px;">
                <img src="assets/updates/IMG_1606-300x169.jpg" alt="Summer School 2024 students and field trip" style="width:100%; max-width:480px; height:auto; border-radius:12px; margin-bottom:16px; display:block;" loading="lazy">
                <div class="story-editorial-article"><p style="margin-bottom:1.25rem; line-height:1.7;">This summer Kandelia ran another successful Summer School program in partnership with Seattle World School and Seattle Parks and Recreation. This program prevents summer learning loss, provides opportunities to practice English, and helps students catch up in core classes. Students also had hands-on learning opportunities while exploring the Seattle region thanks to weekly field trips planned in collaboration with Seattle Parks and Recreation. Field trip destinations included the Ballard Locks, the Duwamish LongHouse, the Museum of Flight, the Northwest African American Museum, and Bainbridge Island. Students who attended 80% or more of classes earned .5 credit towards graduation, as well as a $500 stipend. Stipends help offset the opportunity cost of attending school instead of getting a summer job, and makes a huge difference in student engagement.</p><h3 style="font-size:1.15rem; color:var(--navy); margin:18px 0 10px;">Summer School by the Numbers</h3><ul style="list-style:disc; padding-left:22px; margin-bottom:1.25rem; line-height:1.7;"><li>127 students registered, 100 participated, 89 attended at least 80% of programs, receiving $500 and 0.5 elective credit for HS</li><li>32 students participated in after summer school programs (music and open gym)</li><li>Kandelia supported 13 students to get their checks cashed at Umpqua bank</li><li>Survey Results: Kandelia classes help me build new skills –  94% Offers classes I’m interested in –  92% I feel safe –  96% I am able to practice and improve my English – 100% I see staff members as trusted adults – 96% I can be myself in programs – 96%</li><li>Kandelia classes help me build new skills –  94%</li><li>Offers classes I’m interested in –  92%</li><li>I feel safe –  96%</li><li>I am able to practice and improve my English – 100%</li><li>I see staff members as trusted adults – 96%</li><li>I can be myself in programs – 96%</li></ul></div>
              </div>
            </div>
          </div>

          <div class="faq-item">
            <button type="button" class="faq-question" aria-expanded="false">
              <span>Fall Programs Update (Archived • October / Fall Seasonal Update)</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner" style="padding-top:8px;">
                <img src="assets/updates/DSC00283-300x200.jpg" alt="Kandelia Fall Programs community gathering" style="width:100%; max-width:480px; height:auto; border-radius:12px; margin-bottom:16px; display:block;" loading="lazy">
                <div class="story-editorial-article"><h3 style="font-size:1.15rem; color:var(--navy); margin:18px 0 10px;">Strategic Planning and Kandelia’s Three Core Pillars</h3><p style="margin-bottom:1.25rem; line-height:1.7;">Over the past year, we’ve been working on strategic planning to ensure we’re using Kandelia’s resources to best meet immigrant and refugee community needs. Through many focus groups and listening sessions, we identified three areas of need that align with Kandelia’s strengths. Based on these findings, we are realigning our programs around three core pillars:</p><p style="margin-bottom:1.25rem; line-height:1.7;">Language equity , including English language acquisition, home language support, and advocacy and capacity building to help schools and other systems better support English language learners.</p><p style="margin-bottom:1.25rem; line-height:1.7;">Educational systems navigation , focused on supporting students and families to navigate school from middle and high school through the transition to post-secondary education.</p><p style="margin-bottom:1.25rem; line-height:1.7;">Employment and career navigation , including job readiness training, career exploration, and systems navigation.</p><h3 style="font-size:1.15rem; color:var(--navy); margin:18px 0 10px;">Youth Programs</h3><p style="margin-bottom:1.25rem; line-height:1.7;">On October 11th, Kandelia hosted a Back to School Fair where students and families could learn about local resources including our own youth programs, eat some free food, meet new and old friends, and get excited for the school year. We even had a photo booth! We’re so grateful to our community partners Bethany Presbyterian Church and Community Health Plan of Washington who made this event possible with their sponsorships! It was a great day to connect with students and build excitement around a new school year.</p><p style="margin-bottom:1.25rem; line-height:1.7;">This fall we are launching a mentorship program for students at Seattle World School. Kandelia has always excelled at providing a safe place for students to build connections with trusted adults. This mentorship program builds upon and formalizes this skillset to provide consistent support to students in need of extra intervention and support. Each Friday, students have the opportunity to drop in to spend time with members of our Youth Program staff, talk through any struggles they’re experiencing, and get support, advice, and connections to any resources they might need.</p><p style="margin-bottom:1.25rem; line-height:1.7;">Kandelia is launching a Job Readiness Training series that is specifically tailored to newcomers, and to the needs of our current students. The JRT program includes 3-4 week long series covering different topics, during which students meet once a week. Our first series is called “Get Hired” and is focused on how to build a resume, how to find jobs, how to apply, and all the other hard skills needed to find employment. Our second series is called “Follow your Dreams” and will introduce students to potential career paths through classes, field trips, and guest speakers. This JRT program is built in collaboration with SWS to ensure we’re not duplicating the school’s work in this area.</p><p style="margin-bottom:1.25rem; line-height:1.7;">Kandelia’s English classes continue to be an important resource for students hoping to increase their English skills. We will be holding weekly Beginner’s English classes where students can build on their school day English learning. Additionally, we’re offering a Conversation Club, where students can practice English in fun, real world settings – like a trip to the grocery store to practice vocabulary about food and money.</p><h3 style="font-size:1.15rem; color:var(--navy); margin:18px 0 10px;">Family Programs</h3><p style="margin-bottom:1.25rem; line-height:1.7;">Kandelia’s Family Programs run on the calendar year, which means we’ll begin enrolling new families into the program in the next few months. These classes continue to be well attended and are an important resource for the families and guardians of Seattle World School Students. Current classes include digital literacy, English for beginners, English conversation, social classes, as well as workshops and engagement events throughout the year to support self-sufficiency and foster community building.</p><h3 style="font-size:1.15rem; color:var(--navy); margin:18px 0 10px;">Food Access</h3><p style="margin-bottom:1.25rem; line-height:1.7;">This October we resumed our weekly food bag program where we provide fresh fruits, vegetables, meats, pantry staples, and culturally relevant foods for our students and families, available to be picked up from SWS each Thursday. Ahead of school breaks, we also provide supplemental groceries, basic necessities, and gift cards to grocery stores. Additionally, our Community Resource Coordinator will work closely with families throughout the year to assess needs and connect them with community resources. Starting next summer, we plan to connect each family with a local food bank and other community resources they can access more conveniently within their own neighborhoods, many of which are outside the SWS area of Seattle.</p></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
'''
stories_html += get_footer()

with open('stories.html', 'w', encoding='utf-8') as f:
    f.write(stories_html)
print("stories.html written successfully!")


# ==============================================================================
# 6. GENERATE giving.html (GIVING TIERS, MONTHLY DONOR, MOVING TESTIMONIALS CAROUSEL, NO SUPPORT BANNER)
# ==============================================================================
print("Generating giving.html...")
giving_html = get_head("Giving & Impact Tiers | Kandelia", "Support Kandelia's immigrant and refugee programs with transparent giving tiers, monthly donor membership, and vehicle donations.")
giving_html += get_header("giving")
giving_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- GIVING HERO -->
    <section class="giving-hero" id="hero">
      <div class="w giving-hero-content">
        <span class="badge badge-teal">Transparent Community Investment</span>
        <h1 class="giving-hero-title">
          Fueling Brighter Futures for Newcomer Families
        </h1>
        <p class="giving-hero-lead">
          Every contribution directly equips newly arrived immigrant and refugee youth and families with the mentorship, language access, and emergency relief they need to thrive.
        </p>

        <div class="giving-trust-pills">
          <div class="giving-trust-pill">{ICON_CHECK} 501(c)(3) Tax Deductible</div>
          <div class="giving-trust-pill">{ICON_CHECK} 100% Program Allocation</div>
          <div class="giving-trust-pill">{ICON_CHECK} Secure Kindful Gateway</div>
        </div>
      </div>
    </section>

    <!-- THREE GIVING CARDS + SINGLE PROMINENT CENTERED GIVE BUTTON -->
    <section class="section-impact-tiers" id="tiers" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 20px;">
          <span class="badge badge-sage" style="margin-bottom:12px;">Direct Community Outcomes</span>
          <h2>Featured Giving Tiers</h2>
          <p class="lead">See exactly how your gift translates into tangible resources for immigrant and refugee students and families.</p>
        </div>

        <div class="giving-tiers-3grid">
          <!-- Card 1: $50 -->
          <div class="tier-card-clean">
            <span class="badge badge-sage" style="width:fit-content;">Newcomer Essentials</span>
            <div class="tier-amount">$50</div>
            <div class="tier-title">Student Starter Pack</div>
            <p class="tier-outcome">
              Provides essential school supplies, bilingual orientation folders, and public transit passes for a newly arrived high school student entering King County public schools.
            </p>
          </div>

          <!-- Card 2: $100 -->
          <div class="tier-card-clean" style="border-color:var(--teal); box-shadow:0 8px 24px rgba(42,210,201,0.12);">
            <span class="badge badge-teal" style="width:fit-content;">Academic Mentorship</span>
            <div class="tier-amount" style="color:var(--teal-dark);">$100</div>
            <div class="tier-title">1-on-1 Tutoring & ELL Guidance</div>
            <p class="tier-outcome">
              Funds 4 hours of dedicated after-school tutoring, English language navigation, and college application mentoring for an immigrant or refugee student.
            </p>
          </div>

          <!-- Card 3: $250 -->
          <div class="tier-card-clean">
            <span class="badge badge-blue" style="width:fit-content;">Family Stability</span>
            <div class="tier-amount">$250</div>
            <div class="tier-title">Family Digital Access & Navigation</div>
            <p class="tier-outcome">
              Funds one full month of adult digital literacy training, family computer lab access, and direct support navigating school district portals and housing benefits.
            </p>
          </div>
        </div>

        <!-- SINGLE PROMINENT CENTERED GIVE BUTTON -->
        <div class="single-give-cta-wrap">
          <a class="btn btn-coral btn-lg" style="padding:16px 48px; font-size:1.15rem; font-weight:700; border-radius:var(--radius-pill); box-shadow:0 8px 24px rgba(244,54,76,0.35);" href="https://kandelia-bloom.kindful.com" target="_blank" rel="noopener">
            Give to Kandelia →
          </a>
        </div>
      </div>
    </section>

    <!-- MONTHLY DONOR! HIGHLIGHT SECTION -->
    <section class="section-monthly-donor" id="monthly-donor">
      <div class="w">
        <div class="monthly-donor-card">
          <div class="monthly-donor-content">
            <span class="badge badge-coral" style="margin-bottom:8px;">Flourishing Circle</span>
            <h3>Monthly Donor!</h3>
            <p>
              Join our community of monthly donors. Steady, predictable gifts help Kandelia plan ahead and keep English classes, mentorship, and career exploration going year-round for newly arrived youth and families.
            </p>
          </div>
          <div class="monthly-donor-action">
            <a class="btn btn-primary btn-lg" href="https://kandelia-bloom.kindful.com" target="_blank" rel="noopener">
              Become a Monthly Donor →
            </a>
          </div>
        </div>
      </div>
    </section>

    <!-- MORE MEANINGFUL WAYS TO SUPPORT KANDELIA (REMOVED MONTHLY GIVING AS REQUESTED) -->
    <section class="section-ways-to-give" style="padding:80px 0; background-color:#FFFFFF;">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-green" style="margin-bottom:12px;">Diverse Giving Options</span>
          <h2>More Meaningful Ways to Support Kandelia</h2>
          <p class="lead">From workplace matching gifts to vehicle donations, there are many flexible pathways to advance refugee and immigrant equity.</p>
        </div>

        <div class="giving-options-grid">
          <!-- Option 1: Employer Gift Matching -->
          <div class="way-card" style="background:#FFFFFF; border-radius:20px; padding:28px 24px; border:1px solid rgba(42,210,201,0.25); box-shadow:0 4px 14px rgba(30,34,170,0.04); display:flex; flex-direction:column;">
            <div class="way-icon-bubble" style="background:#F4FBE8; color:#2A6615; width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; margin-bottom:18px;">
              {ICON_GIFT}
            </div>
            <h3 class="way-title" style="font-size:1.2rem; color:var(--navy); margin-bottom:10px;">Employer Matching Gifts</h3>
            <p class="way-desc" style="font-size:0.95rem; color:var(--text-body); line-height:1.6; margin-bottom:16px;">
              Double or triple your impact! Major employers (Microsoft, Boeing, Starbucks, Google) match charitable gifts 1:1. Request a match through your company portal.
            </p>
            <div style="margin-top:auto;">
              <a href="https://kandelia-bloom.kindful.com" target="_blank" rel="noopener" class="btn btn-outline btn-sm">Check Match →</a>
            </div>
          </div>

          <!-- Option 2: DAFs & Stock -->
          <div class="way-card" style="background:#FFFFFF; border-radius:20px; padding:28px 24px; border:1px solid rgba(42,210,201,0.25); box-shadow:0 4px 14px rgba(30,34,170,0.04); display:flex; flex-direction:column;">
            <div class="way-icon-bubble" style="background:#E6FAF9; color:#14857F; width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; margin-bottom:18px;">
              {ICON_BANK}
            </div>
            <h3 class="way-title" style="font-size:1.2rem; color:var(--navy); margin-bottom:10px;">Donor-Advised Funds (DAF)</h3>
            <p class="way-desc" style="font-size:0.95rem; color:var(--text-body); line-height:1.6; margin-bottom:16px;">
              Recommend a grant from your DAF or make direct wire transfers to receive optimal tax benefits while uplifting our communities.
            </p>
            <div style="margin-top:auto;">
              <button type="button" class="btn btn-outline btn-sm open-daf-modal">Give via DAF / Wire →</button>
            </div>
          </div>

          <!-- Option 3: Dedicated Vehicle Donation Card -->
          <div class="way-card" style="background:#FFFFFF; border-radius:20px; padding:28px 24px; border:2px solid rgba(42,210,201,0.40); box-shadow:0 8px 20px rgba(42,210,201,0.08); display:flex; flex-direction:column;">
            <div class="way-icon-bubble" style="background:#ECEEFF; color:var(--teal); width:52px; height:52px; border-radius:14px; display:flex; align-items:center; justify-content:center; margin-bottom:18px;">
              {ICON_CAR}
            </div>
            <h3 class="way-title" style="font-size:1.2rem; color:var(--navy); margin-bottom:10px;">Vehicle Donation Program</h3>
            <p class="way-desc" style="font-size:0.95rem; color:var(--text-body); line-height:1.6; margin-bottom:16px;">
              The proceeds from your vehicle will directly benefit Kandelia's programs. Both Kandelia and CARS are 501(c)(3) nonprofit organizations, and donations through this program are tax deductible. Click the link below to fuel brighter futures!
            </p>
            <div style="margin-top:auto;">
              <a href="https://careasy.org/kandelia" target="_blank" rel="noopener noreferrer" class="btn btn-coral btn-sm">
                CARS Donation →
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- MOVING TESTIMONIALS CAROUSEL (ALSO ON GIVING PAGE AS REQUESTED) -->
    {get_testimonial_carousel_html("giving-testimonials-carousel")}

    <!-- DONATION & STEWARDSHIP FAQ ACCORDION (NO INTERNAL NOTES) -->
    <section class="section-donation-faq mangrove-pattern-light" id="faq" style="padding:80px 0; border-top:1px solid rgba(30,34,170,0.10);">
      <div class="w">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">Frequently Asked Questions</span>
          <h2>Donation & Stewardship FAQ</h2>
          <p class="lead">We believe in complete financial transparency, responsible stewardship, and making giving seamless and secure.</p>
        </div>

        <div class="faq-wrapper" style="max-width:820px; margin:0 auto;">
          <!-- FAQ 1 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>Is my donation tax-deductible?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Yes, absolutely. Kandelia is a registered 501(c)(3) tax-exempt non-profit organization recognized by the IRS. Contributions are fully tax-deductible to the maximum extent permitted by federal and state law. Immediately after your transaction completes through our Kindful gateway, you will receive an official digital tax receipt for your records.
              </div>
            </div>
          </div>

          <!-- FAQ 2 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>How are my donation dollars allocated?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Over 85% of every dollar goes directly into youth academic mentorship, adult digital literacy workshops, bilingual staff compensation, and direct emergency family relief funds across King County.
              </div>
            </div>
          </div>

          <!-- FAQ 3 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>Can I set up a recurring monthly donation?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Yes! When donating on our Kindful portal, simply select "Monthly" instead of "One-time". Recurring donations can be modified, paused, or cancelled at any time directly through your donor dashboard.
              </div>
            </div>
          </div>

          <!-- FAQ 4 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>What payment methods are accepted?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Our secure Kindful checkout accepts all major credit and debit cards (Visa, MasterCard, American Express, Discover), direct ACH bank transfers, Apple Pay, and Google Pay. We also welcome physical checks mailed to our Seattle office.
              </div>
            </div>
          </div>

          <!-- FAQ 5 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>How does employer matching work?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Thousands of companies match charitable donations dollar-for-dollar. After donating, search for "Kandelia" in your employer's CSR portal (e.g., Benevity, CyberGrants, YourCause) and submit your receipt. Email info@kandelia.org if you need assistance.
              </div>
            </div>
          </div>

          <!-- FAQ 6 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>How does vehicle donation with CARS work?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Donating your vehicle is quick and convenient. Visit our official CARS portal at careasy.org/kandelia or call their toll-free assistance line. CARS arranges complimentary vehicle pickup, completes the sale, delivers tax documentation, and passes the net proceeds directly to Kandelia.
              </div>
            </div>
          </div>

          <!-- FAQ 7 -->
          <div class="faq-item">
            <button class="faq-question" aria-expanded="false">
              <span>How can I give by check or offline pledge?</span>
              <svg class="faq-chevron" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><polyline points="6 9 12 15 18 9"></polyline></svg>
            </button>
            <div class="faq-answer">
              <div class="faq-answer-inner">
                Please make checks payable to <strong>Kandelia</strong> and mail to: <strong>PO Box 28058, Seattle, WA 98118</strong> (or visit our Columbia City office at <strong>3829B S. Edmunds St. Box 9, Seattle, WA 98118</strong> — from I-5S or I-5N take exit 163A Columbian Way down to Rainier, turn right onto Rainier, go two blocks and turn left onto Edmunds Street, one unit left of Empire Espresso). For other donation options, please email Xochilt at <a href="mailto:Fundraising@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">Fundraising@kandelia.org</a>.
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>
  </main>
'''
giving_html += get_footer()

with open('giving.html', 'w', encoding='utf-8') as f:
    f.write(giving_html)
print("giving.html written successfully!")


# ==============================================================================
# 7. GENERATE careers.html (DEDICATED CAREERS PAGE WITH CULTURE, BENEFITS, OPEN ROLES & AYAB)
# ==============================================================================
print("Generating careers.html...")
careers_html = get_head("Careers & Work With Us | Kandelia", "Work with Kandelia — explore Staff, Contracted, Youth Leadership, and Board opportunities in Seattle.")
careers_html += get_header("careers")
careers_html += f'''
  <main id="main-content">
    {SVG_HEART_CLIP}

    <!-- 1. WORK WITH US HERO -->
    <section class="inner-hero" id="overview">
      <div class="w inner-hero-content">
        <span class="badge badge-teal">Work With Us</span>
        <h1 class="inner-hero-title">Work With Us at Kandelia</h1>
        <p class="inner-hero-lead">
          Do you want to help break down barriers so that immigrant and refugee communities can thrive? Please apply to join the Kandelia team, and send your resume and cover letter to <a href="mailto:hr@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">hr@kandelia.org</a>.
        </p>
        <div style="display:flex; gap:14px; justify-content:center; margin-top:24px; flex-wrap:wrap;">
          <a href="#open-positions" class="btn btn-primary btn-lg">Explore Opportunities ↓</a>
          <a href="/giving" class="btn btn-outline btn-lg">Donate to Kandelia →</a>
        </div>
      </div>
    </section>

    <!-- 2. SEPARATE OPPORTUNITY GROUPS (MATCHING OLD WEBSITE GROUPING) -->
    <section class="mangrove-pattern-light" id="open-positions" style="padding:72px 0;">
      <div class="w" style="max-width:880px; margin:0 auto;">
        <div class="section-header text-center" style="max-width:760px; margin:0 auto 40px;">
          <span class="badge badge-blue" style="margin-bottom:12px;">Opportunities</span>
          <h2>Work With Us</h2>
          <p class="lead">Review current availability across Staff, Board, Contractor, and AYAB positions.</p>
        </div>

        <div style="display:flex; flex-direction:column; gap:20px;">
          <!-- Group 1: Open staff positions -->
          <div class="careers-group" style="background:#FFFFFF; border-radius:20px; padding:28px; border:1px solid rgba(42,210,201,0.28); border-left:5px solid var(--teal);">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:12px;">
              <h3 style="font-size:1.35rem; color:var(--navy); margin:0;">Open staff positions:</h3>
              <span class="badge badge-teal">0 Open Positions</span>
            </div>
            <p style="font-size:0.98rem; color:var(--text-body); line-height:1.65; margin-bottom:16px;">
              Kandelia currently has no open staff positions.
            </p>
            <a href="mailto:hr@kandelia.org?subject=Staff%20Opportunity%20Inquiry" class="btn btn-outline btn-sm">Email hr@kandelia.org →</a>
          </div>

          <!-- Group 2: Open board positions -->
          <div class="careers-group" style="background:#FFFFFF; border-radius:20px; padding:28px; border:1px solid rgba(42,102,21,0.25); border-left:5px solid #2A6615;">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:12px;">
              <h3 style="font-size:1.35rem; color:var(--navy); margin:0;">Open board positions:</h3>
              <span class="badge badge-green">Accepting Applications</span>
            </div>
            <p style="font-size:0.96rem; color:var(--text-body); line-height:1.65; margin-bottom:12px;">
              Kandelia is seeking applicants for at-large positions on our Board of Directors. We are at a point of transition and growth and are looking for individuals who are committed to serving immigrant and refugee communities, and who are aligned with our organizational values.
            </p>
            <p style="font-size:0.96rem; color:var(--text-body); line-height:1.65; margin-bottom:16px;">
              Reach out to <a href="mailto:hr@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">hr@kandelia.org</a> with any questions.
            </p>
            <a href="assets/2026-10-Kandelia-Board-Job-Description.pdf" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Board Job Description (PDF) →</a>
          </div>

          <!-- Group 3: Open contractor positions -->
          <div class="careers-group" style="background:#FFFFFF; border-radius:20px; padding:28px; border:1px solid rgba(30,34,170,0.2); border-left:5px solid var(--navy);">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:12px;">
              <h3 style="font-size:1.35rem; color:var(--navy); margin:0;">Open contractor positions:</h3>
              <span class="badge badge-blue">0 Open Positions</span>
            </div>
            <p style="font-size:0.98rem; color:var(--text-body); line-height:1.65; margin-bottom:16px;">
              Kandelia currently has no open contractor positions.
            </p>
            <a href="mailto:hr@kandelia.org?subject=Contracted%20Opportunity%20Inquiry" class="btn btn-outline btn-sm">Email hr@kandelia.org →</a>
          </div>

          <!-- Group 4: Open AYAB positions -->
          <div class="careers-group" style="background:#FFFFFF; border-radius:20px; padding:28px; border:1px solid rgba(244,54,76,0.25); border-left:5px solid var(--coral);">
            <div style="display:flex; align-items:center; justify-content:space-between; gap:12px; flex-wrap:wrap; margin-bottom:12px;">
              <h3 style="font-size:1.35rem; color:var(--navy); margin:0;">Open AYAB positions:</h3>
              <span class="badge badge-coral">$400 Stipend</span>
            </div>
            <h4 style="font-size:1.12rem; color:var(--navy); margin-bottom:10px; font-weight:700;">Kandelia Alumni Youth Advisory Board — Now Accepting Members</h4>
            <p style="font-size:0.95rem; color:var(--text-body); line-height:1.65; margin-bottom:10px;">
              Kandelia is launching its first-ever Alumni Youth Advisory Board, a small group of young adults who attended Seattle Public Schools as Multilingual Learners after 2020.
            </p>
            <p style="font-size:0.95rem; color:var(--text-body); line-height:1.65; margin-bottom:16px;">
              Advisory Board members will meet once a month from October 2026 through April 2027 (no meeting in December) and are expected to attend six meetings. Members will receive $400 stipend for their participation.
            </p>
            <a href="assets/Kandelia-Alumni-Youth-Advisory-Board-Posting.pdf" target="_blank" rel="noopener noreferrer" class="btn btn-primary btn-sm">Click here to learn more! (PDF) →</a>
          </div>
        </div>
      </div>
    </section>

    <!-- 3. SIMPLE DONATE SECTION -->
    <section id="careers-donate" style="padding:56px 0; background-color:#FFFFFF; border-top:1px solid rgba(42,210,201,0.18);">
      <div class="w" style="max-width:820px; margin:0 auto; text-align:center;">
        <span class="badge badge-coral" style="margin-bottom:10px;">Support Our Work</span>
        <h2 style="font-size:1.75rem; color:var(--navy); margin-bottom:12px;">Support Kandelia’s Mission</h2>
        <p style="font-size:1.02rem; color:var(--text-body); line-height:1.65; margin-bottom:22px;">
          Together, we can ensure every immigrant and refugee family has the resources, voice, and community to flourish.
        </p>
        <a href="/giving" class="btn btn-primary btn-lg">Donate / View Giving Page →</a>
      </div>
    </section>

    <!-- 4. BOARD & LEADERSHIP QUOTES (REUSED FROM ABOUT US -> OUR TEAM) -->
{get_testimonial_carousel_html(
    "careers-quotes-carousel",
    heading="Board & Leadership Perspectives",
    custom_items=[{"quote": q["quote"], "author": q["author"], "role": q["title"], "category": "Board of Directors"} for q in site_data.STAFF_BOARD_QUOTES if q["author"] == "Anne Gerry"],
    badge="Board Voices",
    lead="Perspectives from Kandelia’s Board of Directors."
)}

    <!-- 5. VOLUNTEER & HR CONTACT -->
    <section id="volunteer" style="padding:64px 0; background-color:#FFFFFF; border-top:1px solid #E5E7EB;">
      <div class="w" style="max-width:880px; margin:0 auto; text-align:center;">
        <span class="badge badge-green" style="margin-bottom:12px;">Volunteering</span>
        <h2 style="font-size:1.75rem; color:var(--navy); margin-bottom:12px;">Interested in Volunteering?</h2>
        <p style="font-size:1.02rem; color:var(--text-body); line-height:1.7; max-width:680px; margin:0 auto 22px;">
          Interested in volunteering at Kandelia? Complete our Volunteer Interest Form or send your resume and cover letter for future job opportunities to <a href="mailto:hr@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">hr@kandelia.org</a>.
        </p>
        <div style="display:flex; justify-content:center; gap:14px; flex-wrap:wrap;">
          <a href="https://docs.google.com/forms/d/e/1FAIpQLSeXxISZyibWTeAGMH7MU5rUYerKFk0--B1PB0rmNZNR4c20HQ/viewform" target="_blank" rel="noopener noreferrer" class="btn btn-primary">
            Complete Volunteer Interest Form →
          </a>
          <a href="mailto:hr@kandelia.org?subject=Job%20Opportunity%20Inquiry%20-%20Resume%20%26%20Cover%20Letter" class="btn btn-outline">
            Send Resume to hr@kandelia.org →
          </a>
        </div>
      </div>
    </section>
  </main>
'''
careers_html += get_footer()

with open('careers.html', 'w', encoding='utf-8') as f:
    f.write(careers_html)
print("careers.html written successfully!")

# 8. IMPACT REPORT 2026 PAGE (impact-report-2026.html)
# ==============================================================================
print("Generating impact-report-2026.html...")
impact_html = get_head("2026 Kandelia Impact Report | Kandelia", "Verified 2026 Impact Report outcomes across Kandelia's Youth Programs and Family Programs in Seattle and King County.")
impact_html += get_header("impact")
impact_html += '''
  <main id="main-content">
    <section class="hero-inner-section" style="padding:72px 0 56px; background:linear-gradient(135deg, #F0FAF9 0%, #FFFFFF 100%); border-bottom:1px solid rgba(42,210,201,0.2);">
      <div class="w text-center" style="max-width:860px; margin:0 auto;">
        <span class="badge badge-green" style="margin-bottom:14px;">Annual Publication • 2026 Impact Report</span>
        <h1 style="color:var(--navy); margin-bottom:16px;">2026 Kandelia Impact Report</h1>
        <p class="lead" style="margin:0 auto 28px;">
          Kandelia’s goal is for immigrant and refugee students to have equitable access and choice for educational and career opportunities across our Youth and Family Programs.
        </p>
        <div style="display:flex; gap:14px; justify-content:center; flex-wrap:wrap;">
          <a href="assets/2026-Kandelia-Impact-Report.pdf" target="_blank" rel="noopener noreferrer" class="btn btn-primary">Download 2026 Impact Report (PDF) →</a>
          <a href="/stories#metrics" class="btn btn-outline">← Back to Stories &amp; Impact</a>
        </div>
      </div>
    </section>

    <section style="padding:64px 0; background:#FFFFFF;">
      <div class="w" style="max-width:1040px; margin:0 auto;">
        <div class="milestones-4grid" style="margin-bottom:48px;">
          <div class="milestone-card-item" style="background:#F0FAF9; border:1px solid rgba(42,210,201,0.3); border-radius:20px; padding:28px 22px; text-align:center;">
            <div style="font-size:2.4rem; font-weight:700; color:var(--navy); margin-bottom:6px;">739</div>
            <div style="font-weight:700; color:var(--teal-dark); margin-bottom:6px;">community members served</div>
            <p style="font-size:0.92rem; color:var(--text-body); margin:0;">Household members impacted across all Kandelia programs this year.</p>
          </div>
          <div class="milestone-card-item" style="background:#F4FBE8; border:1px solid rgba(151,215,0,0.35); border-radius:20px; padding:28px 22px; text-align:center;">
            <div style="font-size:2.4rem; font-weight:700; color:var(--navy); margin-bottom:6px;">200</div>
            <div style="font-weight:700; color:#2A6615; margin-bottom:6px;">parents and caregivers served</div>
            <p style="font-size:0.92rem; color:var(--text-body); margin:0;">Total Family Programs participants served through classes and support.</p>
          </div>
          <div class="milestone-card-item" style="background:#FEECEE; border:1px solid rgba(244,54,76,0.25); border-radius:20px; padding:28px 22px; text-align:center;">
            <div style="font-size:2.4rem; font-weight:700; color:var(--navy); margin-bottom:6px;">143</div>
            <div style="font-weight:700; color:var(--coral); margin-bottom:6px;">high school students served</div>
            <p style="font-size:0.92rem; color:var(--text-body); margin:0;">Total Youth Programs participants served at Seattle World School.</p>
          </div>
          <div class="milestone-card-item" style="background:#F0F2FA; border:1px solid rgba(30,34,170,0.2); border-radius:20px; padding:28px 22px; text-align:center;">
            <div style="font-size:2.4rem; font-weight:700; color:var(--navy); margin-bottom:6px;">26</div>
            <div style="font-weight:700; color:var(--navy); margin-bottom:6px;">countries represented among program participants</div>
            <p style="font-size:0.92rem; color:var(--text-body); margin:0;">Countries represented across Americas, Asia, Europe, and Africa.</p>
          </div>
        </div>

        <div class="story-editorial-article" style="background:#FFFFFF; border:1px solid rgba(42,210,201,0.25); border-radius:24px; padding:36px 32px; box-shadow:0 6px 24px rgba(30,34,170,0.04);">
          <h2 style="color:var(--navy); margin-bottom:16px;">Executive Summary</h2>
          <p><strong>Youth Programs:</strong> Kandelia’s Youth Program operates out of Seattle World School, serving 143 high school participants with English classes, summer school, career exploration opportunities, job readiness training, mentorship, and barrier removal funding. Through the Kandelia &amp; Seattle World School Summer Academy, 97 students participated and 87 completed the program with at least 80% attendance, earning graduation credit and a $500 stipend.</p>
          <p><strong>Family Programs:</strong> Kandelia’s Family Program served 200 parents and caregivers through English and digital literacy classes, self-sufficiency and Know Your Rights workshops, resource navigation support, immigration safety planning, and emergency financial assistance—helping families meet basic needs and build confidence navigating systems on their own.</p>
          <div style="margin-top:24px; padding-top:20px; border-top:1px solid #E5E7EB; display:flex; gap:14px; flex-wrap:wrap;">
            <a class="btn btn-coral" href="https://kandelia-bloom.kindful.com/embeds/75568458-194c-4924-8a1b-de2cd76e4f92" target="_blank" rel="noopener">Support Our Programs →</a>
            <a href="assets/2026-Kandelia-Impact-Report.pdf" target="_blank" rel="noopener noreferrer" class="btn btn-outline">Open Full 2026 Impact Report PDF</a>
          </div>
        </div>
      </div>
    </section>
  </main>
'''
impact_html += get_footer()

with open('impact-report-2026.html', 'w', encoding='utf-8') as f:
    f.write(impact_html)
print("impact-report-2026.html written successfully!")
print("=== All 8 pages built successfully! ===")


# ==============================================================================
# 9. COMMUNITY RESOURCES PAGE (resources.html - PADLET RETIRED PER CLIENT)
# ==============================================================================
print("Generating resources.html...")
resources_html = get_head("Community Support | Kandelia", "Direct program support and contact information for immigrant and refugee youth and families at Kandelia.")
resources_html += get_header("resources")
resources_html += '''
  <main id="main-content">
    <section class="hero-inner-section" style="padding:72px 0 48px; background:#F6F8FC; border-bottom:1px solid rgba(30,34,170,0.12);">
      <div class="w text-center" style="max-width:860px; margin:0 auto;">
        <span class="badge badge-blue" style="margin-bottom:14px;">Program Support</span>
        <h1 style="color:var(--navy); margin-bottom:16px;">Looking for Support &amp; Programs?</h1>
        <p class="lead" style="margin:0 auto;">
          Our former external resource board has been retired. Explore Kandelia’s High School and Family Programs or contact our team directly for assistance.
        </p>
      </div>
    </section>

    <section style="padding:56px 0 72px; background:#FFFFFF;">
      <div class="w text-center" style="max-width:760px; margin:0 auto;">
        <p style="font-size:1.05rem; color:var(--text-body); line-height:1.7; margin-bottom:24px;">
          Call <strong style="color:var(--navy);">206-760-1573</strong> or email <a href="mailto:help@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">help@kandelia.org</a> to connect with our High School and Family Program staff.
        </p>
        <a href="/get-help" class="btn btn-primary btn-lg">Explore Get Help Programs →</a>
      </div>
    </section>
'''
resources_html += get_support_banner()
resources_html += '''
  </main>
'''
resources_html += get_footer()

with open('resources.html', 'w', encoding='utf-8') as f:
    f.write(resources_html)
print("resources.html written successfully!")


# ==============================================================================
# 10. CALENDAR & EVENTS PAGE (calendar.html - 2026 ROUTES & ROOTS SPONSORSHIP)
# ==============================================================================
print("Generating calendar.html...")
calendar_html = get_head("Events & Calendar | Kandelia", "Upcoming Kandelia community events, Roots & Routes sponsorships, and seasonal gatherings.")
calendar_html += get_header("calendar")
calendar_html += '''
  <main id="main-content">
    <section class="hero-inner-section" style="padding:72px 0 48px; background:linear-gradient(135deg, #F0F2FA 0%, #FFFFFF 100%); border-bottom:1px solid rgba(30,34,170,0.12);">
      <div class="w text-center" style="max-width:860px; margin:0 auto;">
        <span class="badge badge-blue" style="margin-bottom:14px;">Calendar &amp; Sponsorships</span>
        <h1 style="color:var(--navy); margin-bottom:16px;">Events &amp; Community Gatherings</h1>
        <p class="lead" style="margin:0 auto;">
          Connect with Kandelia at upcoming community celebrations, Roots &amp; Routes showcases, and volunteer events.
        </p>
      </div>
    </section>

    <section style="padding:56px 0 72px; background:#FFFFFF;">
      <div class="w" style="max-width:960px; margin:0 auto; text-align:center;">
        <div style="background:#F8FAFC; border:1px solid rgba(42,210,201,0.25); border-radius:24px; padding:32px; box-shadow:0 6px 24px rgba(30,34,170,0.05);">
          <span class="badge badge-coral" style="margin-bottom:14px;">2026 Sponsorship Opportunity</span>
          <h2 style="color:var(--navy); margin-bottom:20px;">Routes &amp; Roots Sponsorship</h2>
          <img src="assets/2026-Sponsorship-for-Routes-and-Roots.png" alt="2026 Sponsorship for Routes and Roots" style="width:100%; max-width:820px; height:auto; border-radius:16px; margin:0 auto 24px; display:block; object-fit:contain;">
          <p style="font-size:1rem; color:var(--text-body); line-height:1.7; max-width:680px; margin:0 auto 24px;">
            Interested in sponsoring an upcoming Kandelia community event or Routes &amp; Roots gathering? Reach out to our team at <a href="mailto:Fundraising@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">Fundraising@kandelia.org</a> or <a href="mailto:info@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">info@kandelia.org</a>.
          </p>
          <a href="/ways-to-give#sponsors" class="btn btn-outline">View Current Event Sponsors →</a>
        </div>
      </div>
    </section>
'''
calendar_html += get_support_banner()
calendar_html += '''
  </main>
'''
calendar_html += get_footer()

with open('calendar.html', 'w', encoding='utf-8') as f:
    f.write(calendar_html)
print("calendar.html written successfully!")


# ==============================================================================
# 11. PRIVACY POLICY PAGE (privacy-policy.html)
# ==============================================================================
print("Generating privacy-policy.html...")
privacy_html = get_head("Privacy Policy | Kandelia", "Kandelia's Privacy Policy regarding website visitors, personal information, donor data, email communication, and cookies.")
privacy_html += get_header("privacy-policy")
privacy_html += '''
  <main id="main-content">
    <section class="hero-inner-section" style="padding:64px 0 40px; background:linear-gradient(135deg, #F0FAF9 0%, #FFFFFF 100%); border-bottom:1px solid rgba(42,210,201,0.2);">
      <div class="w text-center" style="max-width:820px; margin:0 auto;">
        <span class="badge badge-blue" style="margin-bottom:14px;">Legal &amp; Trust</span>
        <h1 style="color:var(--navy); margin-bottom:12px;">Privacy Policy</h1>
        <p class="lead" style="margin:0 auto;">
          Your privacy is critically important to us at Kandelia.
        </p>
      </div>
    </section>

    <section style="padding:56px 0 72px; background:#FFFFFF;">
      <div class="w" style="max-width:820px; margin:0 auto; font-size:1rem; color:var(--text-body); line-height:1.75;">
        <p style="margin-bottom:24px;">
          Your privacy is critically important to us at Kandelia. We don’t ask you for personal information unless we truly need it. We don’t share your personal information with anyone except to comply with the law, develop our products, or protect our rights. We don’t store personal information on our servers unless required for the ongoing operation of one of our programs.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Website Visitors</h2>
        <p style="margin-bottom:16px;">
          Kandelia collects non-personally-identifying information of the sort that web browsers and servers typically make available, such as the browser type, language preference, referring site, and the date and time of each visitor request. Kandelia’s purpose in collecting non-personally identifying information is to better understand how Kandelia’s visitors use its website. From time to time, Kandelia may release non-personally-identifying information in the aggregate, e.g., by publishing a report on trends in the usage of its website.
        </p>
        <p style="margin-bottom:24px;">
          Kandelia also collects potentially personally-identifying information like Internet Protocol (IP) addresses for logged in users and for users leaving comments on articles published. Kandelia only discloses logged in user and commenter IP addresses under the same circumstances that it uses and discloses personally-identifying information as described below, except that blog commenter IP addresses are visible and disclosed to the administrators of the blog where the comment was left.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Personally-Identifying Information</h2>
        <p style="margin-bottom:16px;">
          Certain visitors to Kandelia’s websites choose to interact with Kandelia in ways that require Kandelia to gather personally-identifying information. The amount and type of information that Kandelia gathers depends on the nature of the interaction. For example, we ask visitors who sign up for our newsletter at Kandelia.org to provide a name and email address.
        </p>
        <p style="margin-bottom:24px;">
          Those who donate to Kandelia are sometimes asked to provide additional information, including as necessary the personal and financial information required to process those transactions. In each case, Kandelia collects such information only insofar as is necessary or appropriate to fulfill the purpose of the visitor’s interaction with Kandelia. Kandelia does not disclose personally-identifying information other than as described below. And visitors can always refuse to supply personally-identifying information, with the caveat that it may prevent them from engaging in certain website-related activities.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Aggregated Statistics</h2>
        <p style="margin-bottom:24px;">
          Kandelia may collect statistics about the behavior of visitors to its website. For instance, Kandelia may monitor the most popular pages and articles on the Kandelia.org site or use spam screened by the Akismet service to help identify spammers. Kandelia may display this information publicly or provide it to others. However, Kandelia does not disclose personally-identifying information other than as described below.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Privacy Policy Changes</h2>
        <p style="margin-bottom:24px;">
          Although most changes are likely to be minor, Kandelia may change its Privacy Policy from time to time, and at Kandelia’s sole discretion. Kandelia encourages visitors to frequently check this page for any changes to its Privacy Policy.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Protection of Information</h2>
        <p style="margin-bottom:12px;">
          Kandelia discloses potentially personally-identifying, and personally-identifying information only to those of its employees, contractors and affiliated organizations that:
        </p>
        <ul style="list-style:disc; padding-left:24px; margin-bottom:16px;">
          <li>(i) need to know that information in order to process it on Kandelia’s behalf or to provide professional services</li>
          <li>(ii) that have agreed not to disclose it to others.</li>
        </ul>
        <p style="margin-bottom:24px;">
          Other than to its employees, contractors, and affiliated organizations, as described above, Kandelia discloses potentially personally-identifying and personally-identifying information only in response to a subpoena, court order or other governmental request, or when Kandelia believes in good faith that disclosure is reasonably necessary to protect the property or rights of Kandelia, third parties or the public at large.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Email Communication</h2>
        <p style="margin-bottom:24px;">
          Kandelia sends a newsletter and occasional nonprofit updates that we believe will be useful to individuals that subscribe to our website or social media accounts. Users may remove themselves from this mailing list by following the link provided in every email. We will not sell, distribute or lease your personal information to third parties.
        </p>

        <h2 style="font-size:1.35rem; color:var(--navy); margin:28px 0 10px;">Cookies</h2>
        <p style="margin-bottom:16px;">
          A cookie is a string of information that a website stores on a visitor’s computer, and that the visitor’s browser provides to the website each time the visitor returns. Kandelia uses cookies to help Kandelia identify and track visitors, their usage of Kandelia website, and their website access preferences.
        </p>
        <p style="margin-bottom:0;">
          Kandelia visitors who do not wish to have cookies placed on their computers should set their browsers to refuse cookies before using Kandelia’s websites, with the drawback that certain features of Kandelia’s websites may not function properly without the aid of cookies.
        </p>
      </div>
    </section>
  </main>
'''
privacy_html += get_footer()

with open('privacy-policy.html', 'w', encoding='utf-8') as f:
    f.write(privacy_html)
print("privacy-policy.html written successfully!")


# ==============================================================================
# 12. OUR PARTNERS PAGE (our-partners.html - 3-TIER STRUCTURE)
# ==============================================================================
print("Generating our-partners.html...")
partners_html = get_head("Our Partners | Kandelia", "Corporate and community partners supporting Kandelia's immigrant and refugee youth and family programs.")
partners_html += get_header("our-partners")
partners_html += '''
  <main id="main-content">
    <section class="inner-hero" id="partners-hero">
      <div class="w inner-hero-content">
        <span class="badge badge-blue">Community Backing</span>
        <h1 class="inner-hero-title">Our Partners</h1>
        <p class="inner-hero-lead">
          Recognizing the corporate and community partners helping immigrant and refugee families flourish across Seattle and King County.
        </p>
      </div>
    </section>

    <section style="padding:64px 0; background:#FFFFFF;">
      <div class="w" style="max-width:1040px; margin:0 auto; display:flex; flex-direction:column; gap:36px;">
        <!-- Tier 1: Larger Logos -->
        <div style="background:#F6F8FC; border:1px solid rgba(30,34,170,0.12); border-radius:20px; padding:32px; text-align:center;">
          <span class="badge badge-navy" style="margin-bottom:10px;">Tier 1</span>
          <h2 style="color:var(--navy); font-size:1.5rem; margin-bottom:10px;">Lead Corporate Partners</h2>
          <p style="color:var(--text-muted); font-size:0.95rem; margin:0;">Partner logos for this tier will be added once supplied by Kandelia.</p>
        </div>

        <!-- Tier 2: Smaller Logos -->
        <div style="background:#F6F8FC; border:1px solid rgba(30,34,170,0.12); border-radius:20px; padding:32px; text-align:center;">
          <span class="badge badge-teal" style="margin-bottom:10px;">Tier 2</span>
          <h2 style="color:var(--navy); font-size:1.4rem; margin-bottom:10px;">Supporting Partners</h2>
          <p style="color:var(--text-muted); font-size:0.95rem; margin:0;">Partner logos for this tier will be added once supplied by Kandelia.</p>
        </div>

        <!-- Tier 3: Partner Listing -->
        <div style="background:#FFFFFF; border:1px solid rgba(30,34,170,0.14); border-radius:20px; padding:32px; text-align:center;">
          <span class="badge badge-blue" style="margin-bottom:10px;">Tier 3</span>
          <h2 style="color:var(--navy); font-size:1.35rem; margin-bottom:10px;">Partner Listing</h2>
          <p style="color:var(--text-muted); font-size:0.95rem; margin-bottom:18px;">Official corporate partner listings will be added once supplied by Kandelia.</p>
          <a href="mailto:info@kandelia.org?subject=Corporate%20Partnership%20Inquiry" class="btn btn-primary">Partner With Us (info@kandelia.org) →</a>
        </div>
      </div>
    </section>
'''
partners_html += get_support_banner()
partners_html += '''
  </main>
'''
partners_html += get_footer()

with open('our-partners.html', 'w', encoding='utf-8') as f:
    f.write(partners_html)
print("our-partners.html written successfully!")


# ==============================================================================
# 13. CONTACT US / NEWSLETTER PAGE (contact.html)
# ==============================================================================
print("Generating contact.html...")
contact_html = get_head("Contact Us | Kandelia", "Contact Kandelia or sign up for our community newsletter.")
contact_html += get_header("contact")
contact_html += '''
  <main id="main-content">
    <section class="inner-hero" id="contact-hero">
      <div class="w inner-hero-content">
        <span class="badge badge-teal">Connect</span>
        <h1 class="inner-hero-title">Contact Us</h1>
        <p class="inner-hero-lead">
          Reach our team at <strong>206-760-1573</strong> or <a href="mailto:help@kandelia.org" style="color:var(--navy); font-weight:700; text-decoration:underline;">help@kandelia.org</a>, or sign up below to stay in the loop.
        </p>
      </div>
    </section>

    <section id="contact-newsletter" style="padding:64px 0; background:#FFFFFF;">
      <div class="w" style="max-width:720px; margin:0 auto;">
        <div class="section-header text-center" style="margin-bottom:28px;">
          <span class="badge badge-blue" style="margin-bottom:10px;">Stay in the Loop</span>
          <h2 style="color:var(--navy);">Sign Up for Kandelia Updates</h2>
          <p class="lead">Receive community updates, student stories, and event invitations a few times a year.</p>
        </div>

        <form id="newsletter-signup-form" style="background:#F6F8FC; border-radius:20px; padding:32px; border:1px solid rgba(30,34,170,0.12);">
          <div style="display:grid; grid-template-columns:repeat(auto-fit, minmax(220px, 1fr)); gap:16px; margin-bottom:16px;">
            <div>
              <label for="newsletter-first-name" style="display:block; font-size:0.9rem; font-weight:700; color:var(--navy); margin-bottom:6px;">First Name *</label>
              <input type="text" id="newsletter-first-name" name="first_name" required placeholder="First Name" style="width:100%; padding:12px 14px; border-radius:10px; border:1px solid #CBD5E1; font-size:0.98rem; background:#FFFFFF;">
            </div>
            <div>
              <label for="newsletter-last-name" style="display:block; font-size:0.9rem; font-weight:700; color:var(--navy); margin-bottom:6px;">Last Name *</label>
              <input type="text" id="newsletter-last-name" name="last_name" required placeholder="Last Name" style="width:100%; padding:12px 14px; border-radius:10px; border:1px solid #CBD5E1; font-size:0.98rem; background:#FFFFFF;">
            </div>
          </div>

          <div style="margin-bottom:18px;">
            <label for="newsletter-email-input" style="display:block; font-size:0.9rem; font-weight:700; color:var(--navy); margin-bottom:6px;">Email Address *</label>
            <input type="email" id="newsletter-email-input" name="email" required placeholder="you@example.org" style="width:100%; padding:12px 14px; border-radius:10px; border:1px solid #CBD5E1; font-size:0.98rem; background:#FFFFFF;">
          </div>

          <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:16px;">
            <label id="human-captcha-label" style="display:inline-flex; align-items:center; gap:12px; padding:10px 14px; background:#FFFFFF; border-radius:12px; border:1px solid #CBD5E1; cursor:pointer; user-select:none;">
              <div id="human-captcha-box" class="captcha-checkbox-box" role="checkbox" aria-checked="false" aria-label="I'm not a robot" tabindex="0" style="width:24px; height:24px; border:2px solid var(--navy); border-radius:6px; display:flex; align-items:center; justify-content:center; cursor:pointer; background:#FFFFFF; color:var(--navy); flex-shrink:0;"></div>
              <span style="font-size:0.95rem; color:var(--text-body); font-weight:600;">I'm not a robot</span>
            </label>

            <button type="submit" class="btn btn-coral btn-lg" style="min-width:160px;">Subscribe</button>
          </div>
          <div id="newsletter-feedback-msg" class="newsletter-feedback" role="alert" style="margin-top:12px; font-size:0.95rem;"></div>
        </form>
      </div>
    </section>
  </main>
'''
contact_html += get_footer()

with open('contact.html', 'w', encoding='utf-8') as f:
    f.write(contact_html)
print("contact.html written successfully!")
print("=== All 13 pages built successfully! ===")
