#!/usr/bin/env python3
"""
Samueli Foundation Homepage — Elementor REST API Inject (v3)
Matches v7/v8 mockup with vertical timeline spine, geometric confetti,
constrained charts, pill buttons, guided narrative scroll.
"""
import requests, json, random, string

BASE = "https://samueli.kinsta.cloud"
AUTH = ("brandastic", "O6gM FkBm 0gEd 7azQ 8aQH 7QgM")
HOME_ID = 11

# ── Assets ──
BLUE_LOGO = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Blue-Logo.svg"
COHEN_LOGO = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Cohen_Steinhardt_logo_blue_DIGITAL-1-scaled.png"
MAG_DAILY = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/MAG_Daily-Life-1.png"
MAG_JEWISH = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/MAG_Jewish-Life-1.png"
MAG_HOT = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/MAG_Hot-Topics-1.png"
BG_DRK_BLUE = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/SF-Bakcground-Patterns_Drk-Blue-1-scaled.png"
BG_GREEN = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/SF-Bakcground-Patterns_Green-1-scaled.png"
BG_TEAL = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/SF-Bakcground-Patterns_Teal-1-scaled.png"
BG_LT_BLUE = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/SF-Bakcground-Patterns_Lt-Blue-1-scaled.png"
FEMALE_SVG = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Female.svg"
MALE_SVG = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Male.svg"
DOWNLOAD_SVG = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Download.svg"
FLIP_SVG = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Flip.svg"
BLURRED = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Blurred-Sections-1.png"
IRVINE_SVG = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Irvine.svg"
NORTH_CENTRAL = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/North-Central.svg"
NORTH_COASTAL = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/North-Central-Coastal.svg"
SOUTH_OC = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/South-OC.svg"
WEDGE_DOTTED = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Wedge_Dotted-Line.svg"
ASSET3 = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Asset-3.svg"
ASSET4 = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Asset-4.svg"
ASSET5 = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Asset-5.svg"
ASSET6 = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Asset-6.svg"
ASSET7 = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Asset-7.svg"
ASSET8 = "https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Asset-8.svg"

# ── Colors ──
NAVY = "#1B2A4A"
ORANGE = "#F47920"
ROYAL = "#0F5294"
LIGHT_BLUE = "#5478AD"
TEAL = "#008D98"
OLIVE = "#798362"
GOLD = "#FCB316"
CORAL = "#EA6A20"
PINK = "#E91E8C"
WHITE = "#FFFFFF"
LIGHT_BG = "#F5F5F5"
BODY_TEXT = "#444444"
MUTED = "#777777"

def uid():
    return ''.join(random.choices(string.ascii_lowercase + string.digits, k=7))

def html_widget(code, css_classes=""):
    s = {"html": code}
    if css_classes: s["css_classes"] = css_classes
    return {"id":uid(),"elType":"widget","widgetType":"html","settings":s,"elements":[]}

def heading_widget(title, tag="h1", align="center", color="", size=None, font_family="", font_weight="", font_style="", css_classes=""):
    s = {"title": title, "header_size": tag, "align": align}
    typo = {}
    if font_family: typo["font_family"] = font_family
    if font_weight: typo["font_weight"] = font_weight
    if font_style: typo["font_style"] = font_style
    if size: typo["font_size"] = {"unit":"px","size":size}
    if typo:
        s["title_typography_typography"] = "custom"
        for k,v in typo.items():
            s[f"title_typography_{k}"] = v
    if color: s["title_color"] = color
    if css_classes: s["css_classes"] = css_classes
    return {"id":uid(),"elType":"widget","widgetType":"heading","settings":s,"elements":[]}

def text_widget(content, align="center", css_classes=""):
    s = {"editor": content, "align": align}
    if css_classes: s["css_classes"] = css_classes
    return {"id":uid(),"elType":"widget","widgetType":"text-editor","settings":s,"elements":[]}

def container(elements, bg_color="", padding=None, css_classes="",
              direction="column", width="full", gap=0, css_id=""):
    s = {"content_width":width,"flex_direction":direction,
         "flex_gap":{"unit":"px","size":gap,"column":"","row":"","isLinked":True}}
    if bg_color:
        s["background_background"] = "classic"
        s["background_color"] = bg_color
    if padding: s["padding"] = padding
    if css_classes: s["css_classes"] = css_classes
    if css_id: s["_element_id"] = css_id
    return {"id":uid(),"elType":"container","settings":s,"elements":elements}

pad = lambda t,r,b,l: {"unit":"px","top":str(t),"right":str(r),"bottom":str(b),"left":str(l),"isLinked":False}

homepage = []

# ════════════════════════════════════════════════════════════════
# GLOBAL STYLES + TIMELINE SPINE
# ════════════════════════════════════════════════════════════════
global_css = f'''
<style>
/* ── Google Fonts ── */
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400;1,600&family=Inter:wght@300;400;500;600;700&display=swap');

/* ── Vertical Timeline Spine ── */
.samueli-page {{
  position: relative;
}}
.samueli-page::before {{
  content: '';
  position: absolute;
  top: 0;
  left: 50%;
  transform: translateX(-50%);
  width: 2px;
  height: 100%;
  background: url('{WEDGE_DOTTED}') repeat-y center top;
  background-size: 2px auto;
  opacity: 0.15;
  z-index: 0;
  pointer-events: none;
}}

/* ── Global Resets ── */
.samueli-page * {{ box-sizing: border-box; }}
.samueli-page img {{ max-width: 100%; height: auto; }}

/* ── Sticky Nav ── */
#samueli-sticky-nav {{
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  z-index: 9999;
  background: {WHITE};
  box-shadow: 0 1px 8px rgba(0,0,0,0.06);
}}

/* ── GSAP pin spacer background fix ── */
.pin-spacer {{
  background: {LIGHT_BG} !important;
}}

/* ── Download hero button hover lift ── */
.sf-dl-hero-btn:hover {{
  transform: translateY(-4px) !important;
  box-shadow: 0 8px 24px rgba(0,0,0,0.12) !important;
}}

/* ── Chart containers constrained ── */
.sf-chart-card {{
  background: {WHITE};
  border-radius: 16px;
  padding: 32px;
  box-shadow: 0 2px 16px rgba(0,0,0,0.05);
  max-width: 900px;
  margin: 0 auto;
}}
.sf-chart-card canvas {{
  max-height: 320px !important;
}}
.sf-chart-wrap {{
  position: relative;
  width: 100%;
  height: 320px;
  max-height: 320px;
}}

/* ── Flip Cards ── */
.sf-flip-card {{
  perspective: 1000px;
  min-height: 260px;
  flex: 1 1 260px;
  max-width: 320px;
  cursor: pointer;
}}
.sf-flip-card:hover .sf-flip-inner {{ transform: rotateY(180deg); }}
.sf-flip-inner {{
  position: relative;
  width: 100%;
  height: 100%;
  min-height: 260px;
  transition: transform 0.6s;
  transform-style: preserve-3d;
}}
.sf-flip-front, .sf-flip-back {{
  position: absolute;
  width: 100%;
  height: 100%;
  backface-visibility: hidden;
  border-radius: 16px;
  padding: 32px 24px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  text-align: center;
}}
.sf-flip-back {{
  transform: rotateY(180deg);
  background: {WHITE};
  color: {NAVY};
  font-family: Inter, sans-serif;
  font-size: 14px;
  line-height: 1.7;
  box-shadow: 0 4px 20px rgba(0,0,0,0.1);
}}

/* ── Pill Download Button ── */
.sf-dl-btn {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  background: {ORANGE};
  color: {WHITE};
  font-family: Inter, sans-serif;
  font-size: 15px;
  font-weight: 600;
  padding: 14px 36px;
  border-radius: 50px;
  text-decoration: none;
  box-shadow: 0 4px 16px rgba(244,121,32,0.3);
  transition: background 0.3s, transform 0.2s;
}}
.sf-dl-btn:hover {{ background: {CORAL}; transform: translateY(-1px); }}
.sf-dl-btn img {{ height: 18px; filter: brightness(0) invert(1); }}

/* ── FAQ Accordion ── */
.sf-faq-item {{ border-bottom: 1px solid #e0e0e0; }}
.sf-faq-item.open .sf-faq-answer {{ max-height: 400px !important; }}
.sf-faq-item.open .faq-icon {{ transform: rotate(45deg); }}

/* ── Section Cards ── */
.sf-section-card {{
  border-radius: 16px;
  overflow: hidden;
  box-shadow: 0 4px 20px rgba(0,0,0,0.12);
  transition: transform 0.3s, box-shadow 0.3s;
  cursor: pointer;
  min-height: 110px;
  display: flex;
  align-items: center;
  justify-content: center;
  background-size: cover;
  background-blend-mode: soft-light;
}}
.sf-section-card:hover {{
  transform: translateY(-4px);
  box-shadow: 0 8px 32px rgba(0,0,0,0.18);
}}

/* ── Data Stat Cards ── */
.sf-stat-card {{
  background: {WHITE};
  border-radius: 16px;
  padding: 36px 28px;
  text-align: center;
  box-shadow: 0 2px 12px rgba(0,0,0,0.05);
  flex: 1;
  min-width: 220px;
}}

/* ── Responsive ── */
@media (max-width: 768px) {{
  .sf-chart-wrap {{ height: 260px; max-height: 260px; }}
  .sf-chart-card canvas {{ max-height: 260px !important; }}
  .sf-stats-row {{ flex-direction: column !important; }}
  .sf-cards-row {{ flex-direction: column !important; align-items: center !important; }}
  .sf-employ-grid {{ grid-template-columns: 1fr !important; }}
  .sf-flip-card {{ max-width: 100%; }}
  .sf-mini-reports-grid {{ grid-template-columns: 1fr 1fr !important; }}
}}
@media (max-width: 480px) {{
  .sf-mini-reports-grid {{ grid-template-columns: 1fr !important; }}
}}
</style>
'''

homepage.append(container([html_widget(global_css)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# 1. STICKY NAV — 3px orange bar, logo left, Home|Reports|FAQs center
# ════════════════════════════════════════════════════════════════
nav_html = f'''
<div id="samueli-sticky-nav">
  <!-- Dark blue pattern accent bar -->
  <div style="height:20px;background:url('https://samueli.kinsta.cloud/wp-content/uploads/2026/06/pattern-bar-cropped-scaled.png') center/cover;"></div>
  <!-- Nav container with animated marker -->
  <div style="position:relative;max-width:1200px;margin:0 auto;padding:0 28px;">
    <!-- Orange SVG marker — absolutely positioned, animated -->
    <div id="nav-marker" style="position:absolute;top:-2px;left:0;transition:left 0.35s cubic-bezier(0.4,0,0.2,1);pointer-events:none;z-index:2;">
      <img src="https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Wedge_Dotted-Line.svg" alt="" style="height:22px;display:block;margin:0 auto;" />
    </div>
    <nav id="sf-main-nav" style="display:flex;align-items:center;justify-content:center;gap:0;font-family:Inter,sans-serif;font-size:15px;padding:25px 0 14px;">
      <a href="#hero" class="sf-nav-link sf-nav-active" data-nav="home" style="text-decoration:none;padding:4px 0;transition:color 0.2s,font-weight 0.2s;">Home</a>
      <span style="color:#ccc;margin:0 20px;user-select:none;">|</span>
      <a href="#reports" class="sf-nav-link" data-nav="reports" style="text-decoration:none;padding:4px 0;transition:color 0.2s,font-weight 0.2s;">Reports</a>
      <span style="color:#ccc;margin:0 20px;user-select:none;">|</span>
      <a href="#faqs" class="sf-nav-link" data-nav="faqs" style="text-decoration:none;padding:4px 0;transition:color 0.2s,font-weight 0.2s;">FAQs</a>
    </nav>
  </div>
</div>
<script>
(function() {{
  function positionMarker(link) {{
    var marker = document.getElementById('nav-marker');
    if (!marker || !link) return;
    var nav = link.closest('#sf-main-nav').parentElement;
    var navRect = nav.getBoundingClientRect();
    var linkRect = link.getBoundingClientRect();
    var markerW = marker.offsetWidth;
    var centerX = (linkRect.left - navRect.left) + (linkRect.width / 2) - (markerW / 2);
    marker.style.left = centerX + 'px';
  }}

  function setActive(link) {{
    document.querySelectorAll('.sf-nav-link').forEach(function(a) {{
      a.classList.remove('sf-nav-active');
      a.style.color = '#999';
      a.style.fontWeight = '400';
    }});
    link.classList.add('sf-nav-active');
    link.style.color = '#1B2A4A';
    link.style.fontWeight = '600';
    positionMarker(link);
  }}

  // Click handler
  document.querySelectorAll('.sf-nav-link').forEach(function(a) {{
    a.addEventListener('click', function() {{
      setActive(this);
    }});
  }});

  // Position marker on load & resize
  function initMarker() {{
    var active = document.querySelector('.sf-nav-active');
    if (active) {{
      active.style.color = '#1B2A4A';
      active.style.fontWeight = '600';
      positionMarker(active);
    }}
    document.querySelectorAll('.sf-nav-link:not(.sf-nav-active)').forEach(function(a) {{
      a.style.color = '#999';
      a.style.fontWeight = '400';
    }});
  }}
  window.addEventListener('load', initMarker);
  window.addEventListener('resize', function() {{
    var active = document.querySelector('.sf-nav-active');
    if (active) positionMarker(active);
  }});
  // Run immediately too
  setTimeout(initMarker, 100);
}})();
</script>
'''
homepage.append(container([html_widget(nav_html)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# PAGE WRAPPER — with timeline spine
# ════════════════════════════════════════════════════════════════
# We'll wrap all content sections in a single div with the samueli-page class

page_open = '<div class="samueli-page" style="position:relative;overflow:hidden;">'
page_close = '</div>'

# ════════════════════════════════════════════════════════════════
# 2. HERO — Geometric confetti + title + intro + logo
# ════════════════════════════════════════════════════════════════
hero_html = f'''
<!-- ══════════════════════════════════════════ -->
<!-- 3. 93,500 STORIES + Animated Converging Shapes -->
<!-- ══════════════════════════════════════════ -->
<section id="stories-section" style="position:relative;padding:60px 20px 80px;text-align:center;background:{LIGHT_BG};overflow:hidden;">

  <!-- Container for shapes + text — shapes orbit around the headline -->
  <div id="stories-stage" style="position:relative;width:100%;max-width:900px;min-height:500px;margin:0 auto;">

    <!-- Headline — visible from start, centered -->
    <h2 id="stories-text" style="font-family:Inter,sans-serif;font-size:64px;font-weight:600;line-height:1.1;color:{NAVY};margin:0;position:relative;z-index:2;padding-top:180px;">
      93,500 Stories.
    </h2>

    <!-- "One Community." — fades in after shapes converge -->
    <h2 id="community-text" style="font-family:Inter,sans-serif;font-size:64px;font-weight:600;line-height:1.1;color:{NAVY};margin:8px 0 0;opacity:0;position:relative;z-index:2;">
      One Community.
    </h2>

    <!-- Shapes — absolutely positioned, scattered around headline -->
    <img src="{ASSET3}" id="shape-1" class="logo-shape" alt="" style="position:absolute;height:90px;left:50%;top:50%;transform:translate(-50%,-50%);" />
    <img src="{ASSET4}" id="shape-2" class="logo-shape" alt="" style="position:absolute;height:90px;left:50%;top:50%;transform:translate(-50%,-50%);" />
    <img src="{ASSET5}" id="shape-3" class="logo-shape" alt="" style="position:absolute;height:90px;left:50%;top:50%;transform:translate(-50%,-50%);" />
    <img src="{ASSET6}" id="shape-4" class="logo-shape" alt="" style="position:absolute;height:90px;left:50%;top:50%;transform:translate(-50%,-50%);" />
    <img src="{ASSET7}" id="shape-5" class="logo-shape" alt="" style="position:absolute;height:90px;left:50%;top:50%;transform:translate(-50%,-50%);" />
    <img src="{ASSET8}" id="shape-6" class="logo-shape" alt="" style="position:absolute;height:90px;left:50%;top:50%;transform:translate(-50%,-50%);" />

    <!-- Assembled Blue Logo — hidden at start, crossfades in as shapes converge -->
    <div id="assembled-logo" style="position:absolute;left:50%;bottom:20px;transform:translateX(-50%);opacity:0;z-index:3;">
      <img src="{BLUE_LOGO}" alt="Samueli Foundation" style="height:120px;width:auto;" />
    </div>
  </div>

  <!-- Dotted circles + wedge marker below -->
  <div style="display:flex;flex-direction:column;align-items:center;gap:8px;margin:24px auto 0;">
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
  </div>
  <div style="text-align:center;margin:8px 0 0;">
    <img src="https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Wedge_Dotted-Line.svg" alt="" style="height:28px;" />
  </div>
  <!-- Matching dots below the marker -->
  <div style="display:flex;flex-direction:column;align-items:center;gap:8px;margin:8px auto 0;">
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
  </div>
</section>

<!-- ══════════════════════════════════════════ -->
<!-- 4-5. SECTION CARDS + SCROLL EXPLAINER      -->
<!-- Cards stay pinned, each highlights as you scroll -->
<!-- ══════════════════════════════════════════ -->
<section id="cards-section" style="padding:48px 20px 0;background:{LIGHT_BG};">
  <p style="font-family:Inter,sans-serif;font-size:17px;color:{BODY_TEXT};text-align:center;max-width:520px;margin:0 auto 28px;">
    The study's findings can be organized into four sections.
  </p>
  <!-- Cards row -->
  <div id="section-cards-row" style="display:flex;justify-content:center;gap:20px;flex-wrap:wrap;max-width:1060px;margin:0 auto;">
    <a href="#overview" class="sc-card" data-step="0" style="text-decoration:none;flex:1;min-width:200px;max-width:250px;">
      <div class="sf-section-card" style="background-color:{ROYAL};background-image:url('{BG_DRK_BLUE}');padding:36px 20px;transition:transform 0.4s,box-shadow 0.4s,opacity 0.4s;">
        <h3 style="font-family:'Playfair Display',serif;font-style:italic;font-size:19px;color:white;margin:0;font-weight:600;">Overview</h3>
      </div>
    </a>
    <a href="#daily-life" class="sc-card" data-step="1" style="text-decoration:none;flex:1;min-width:200px;max-width:250px;">
      <div class="sf-section-card" style="background-color:{OLIVE};background-image:url('{BG_GREEN}');padding:36px 20px;transition:transform 0.4s,box-shadow 0.4s,opacity 0.4s;">
        <h3 style="font-family:'Playfair Display',serif;font-style:italic;font-size:19px;color:white;margin:0;font-weight:600;">Daily Life</h3>
      </div>
    </a>
    <a href="#jewish-life" class="sc-card" data-step="2" style="text-decoration:none;flex:1;min-width:200px;max-width:250px;">
      <div class="sf-section-card" style="background-color:{TEAL};background-image:url('{BG_TEAL}');padding:36px 20px;transition:transform 0.4s,box-shadow 0.4s,opacity 0.4s;">
        <h3 style="font-family:'Playfair Display',serif;font-style:italic;font-size:19px;color:white;margin:0;font-weight:600;">Jewish Life</h3>
      </div>
    </a>
    <a href="#hot-topics" class="sc-card" data-step="3" style="text-decoration:none;flex:1;min-width:200px;max-width:250px;">
      <div class="sf-section-card" style="background-color:{NAVY};background-image:url('{BG_DRK_BLUE}');padding:36px 20px;transition:transform 0.4s,box-shadow 0.4s,opacity 0.4s;">
        <h3 style="font-family:'Playfair Display',serif;font-style:italic;font-size:19px;color:white;margin:0;font-weight:600;">Hot Topics</h3>
      </div>
    </a>
  </div>
</section>

<!-- Scroll-triggered explainer panels — each appears one at a time -->
<section style="background:{LIGHT_BG};padding:0 20px;">
  <div style="max-width:600px;margin:0 auto;text-align:center;">
    <div class="scroll-step" data-step="0" style="padding:60px 0;opacity:0;transform:translateY(20px);transition:opacity 0.5s,transform 0.5s;">
      <p style="font-family:Inter,sans-serif;font-size:16px;line-height:1.8;color:{BODY_TEXT};">
        <strong style="color:{NAVY};">Start with the Overview</strong> to understand key demographic information about the local Jewish community.
      </p>
    </div>
    <div class="scroll-step" data-step="1" style="padding:60px 0;opacity:0;transform:translateY(20px);transition:opacity 0.5s,transform 0.5s;">
      <p style="font-family:Inter,sans-serif;font-size:16px;line-height:1.8;color:{BODY_TEXT};">
        <strong style="color:{NAVY};">Explore the other mini reports</strong> to engage more deeply on specific topics.
      </p>
    </div>
    <div class="scroll-step" data-step="2" style="padding:60px 0;opacity:0;transform:translateY(20px);transition:opacity 0.5s,transform 0.5s;">
      <p style="font-family:Inter,sans-serif;font-size:16px;line-height:1.8;color:{BODY_TEXT};">
        <strong style="color:{NAVY};">Read across them</strong> to develop your own perspective on the experiences of Jewish people in Orange County.
      </p>
    </div>
    <div class="scroll-step" data-step="3" style="padding:40px 0 60px;">
      <a href="#reports" class="sf-dl-btn" style="background:{ORANGE};">
        View All Reports
        <svg width="16" height="16" fill="none" stroke="white" stroke-width="2.5" viewBox="0 0 24 24"><path d="M5 12h14m-7-7 7 7-7 7"/></svg>
      </a>
    </div>
  </div>
</section>

<!-- ══════════════════════════════════════════════════════════════ -->
<!-- 6. OVERVIEW — Stats, Gender, Age, Geography, Region, Employ  -->
<!-- ══════════════════════════════════════════════════════════════ -->
<section id="overview" style="padding:80px 20px 40px;background:{LIGHT_BG};text-align:center;">
  <p style="font-family:Inter,sans-serif;font-size:12px;letter-spacing:3px;text-transform:uppercase;color:{ORANGE};font-weight:600;margin-bottom:14px;">01 &nbsp;|&nbsp; Overview</p>
  <h2 style="font-family:'Playfair Display',serif;font-size:40px;color:{NAVY};margin:0 0 14px;line-height:1.2;">
    OC's Jewish Community<br>at a Glance
  </h2>
  <p style="font-family:Inter,sans-serif;font-size:15px;color:{MUTED};max-width:560px;margin:0 auto;line-height:1.7;">
    A demographic overview of the community, including size, age, geography, household composition, and more.
  </p>
</section>

<!-- Key Stats -->
<section style="padding:48px 20px 56px;background:{LIGHT_BG};">
  <div class="sf-stats-row" style="display:flex;justify-content:center;gap:28px;flex-wrap:wrap;max-width:960px;margin:0 auto;">
    <div class="sf-stat-card">
      <p style="font-family:Inter,sans-serif;font-size:12px;color:{MUTED};text-transform:uppercase;letter-spacing:1.5px;margin-bottom:8px;">Jewish Individuals</p>
      <p style="font-family:'Playfair Display',serif;font-size:52px;font-weight:700;color:{NAVY};margin:0 0 8px;">93,500</p>
      <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};line-height:1.5;">The OC Jewish population including<br>all adults and children.</p>
    </div>
    <div class="sf-stat-card">
      <p style="font-family:Inter,sans-serif;font-size:12px;color:{MUTED};text-transform:uppercase;letter-spacing:1.5px;margin-bottom:8px;">Jewish Households</p>
      <p style="font-family:'Playfair Display',serif;font-size:52px;font-weight:700;color:{NAVY};margin:0 0 8px;">57,000</p>
      <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};line-height:1.5;">Households with at least one<br>Jewish adult member.</p>
    </div>
    <div class="sf-stat-card">
      <p style="font-family:Inter,sans-serif;font-size:12px;color:{MUTED};text-transform:uppercase;letter-spacing:1.5px;margin-bottom:8px;">Of All OC Households</p>
      <p style="font-family:'Playfair Display',serif;font-size:52px;font-weight:700;color:{NAVY};margin:0 0 8px;">5%</p>
      <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};line-height:1.5;">Share of Orange County<br>households that are Jewish.</p>
    </div>
  </div>
</section>

<!-- Gender + Age — side by side -->
<section style="padding:48px 20px 56px;background:{LIGHT_BG};">
  <div style="display:flex;gap:32px;flex-wrap:wrap;max-width:1060px;margin:0 auto;align-items:flex-start;">
    <!-- LEFT: Gender -->
    <div style="flex:0 0 280px;">
      <h3 style="font-family:'Playfair Display',serif;font-size:22px;color:{NAVY};margin:0 0 24px;">Gender</h3>
      <div style="display:flex;flex-direction:column;gap:20px;">
        <div style="display:flex;align-items:center;gap:16px;">
          <img src="{MALE_SVG}" alt="Male" style="height:48px;" />
          <div>
            <p style="font-family:'Playfair Display',serif;font-size:32px;font-weight:700;color:{NAVY};margin:0;">45%</p>
            <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};margin:0;">Male</p>
          </div>
        </div>
        <div style="display:flex;align-items:center;gap:16px;">
          <img src="{FEMALE_SVG}" alt="Female" style="height:48px;" />
          <div>
            <p style="font-family:'Playfair Display',serif;font-size:32px;font-weight:700;color:{NAVY};margin:0;">54%</p>
            <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};margin:0;">Female</p>
          </div>
        </div>
        <div style="padding-left:64px;">
          <p style="font-family:'Playfair Display',serif;font-size:24px;font-weight:700;color:{NAVY};margin:0;">1%</p>
          <p style="font-family:Inter,sans-serif;font-size:12px;color:{MUTED};margin:0;">Prefer to self-describe</p>
        </div>
      </div>
    </div>
    <!-- RIGHT: Age Chart -->
    <div style="flex:1;min-width:400px;">
      <div class="sf-chart-card">
        <h3 style="font-family:'Playfair Display',serif;font-size:22px;color:{NAVY};margin:0 0 6px;">Age</h3>
        <p style="font-family:Inter,sans-serif;font-size:14px;color:{MUTED};margin-bottom:20px;line-height:1.6;">
          The OC Jewish community skews older than the general OC and U.S. Jewish populations as a whole.
        </p>
        <div class="sf-chart-wrap">
          <canvas id="ageChart"></canvas>
        </div>
        <div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:14px;font-family:Inter,sans-serif;font-size:11px;color:{MUTED};">
          <span><span style="display:inline-block;width:11px;height:11px;background:{ROYAL};border-radius:2px;margin-right:4px;vertical-align:middle;"></span>OC Jewish</span>
          <span><span style="display:inline-block;width:11px;height:11px;background:#2E8B8B;border-radius:2px;margin-right:4px;vertical-align:middle;"></span>OC Pop<sup>1</sup></span>
          <span><span style="display:inline-block;width:11px;height:11px;background:#9BB8D8;border-radius:2px;margin-right:4px;vertical-align:middle;"></span>US Jewish<sup>2</sup></span>
        </div>
        <p style="font-family:Inter,sans-serif;font-size:10px;color:#aaa;margin-top:4px;"><sup>1</sup> ACS 2023 &nbsp;<sup>2</sup> Pew 2020</p>
      </div>
    </div>
  </div>
</section>

<!-- Geography — Map LEFT, Regions RIGHT -->
<section style="padding:56px 20px;background:{LIGHT_BG};">
  <div style="max-width:1060px;margin:0 auto;">
    <h3 style="font-family:'Playfair Display',serif;font-size:26px;color:{NAVY};margin:0 0 8px;text-align:center;">Geography</h3>
    <p style="font-family:Inter,sans-serif;font-size:15px;color:{MUTED};margin-bottom:32px;text-align:center;">
      Jewish households are present across the county, but not evenly distributed.
    </p>
    <div style="display:flex;gap:36px;align-items:flex-start;flex-wrap:wrap;">
      <!-- LEFT: Full OC Map -->
      <div style="flex:1;min-width:380px;">
        <div style="background:{WHITE};border-radius:16px;padding:24px;box-shadow:0 2px 16px rgba(0,0,0,0.05);">
          <img src="{BLURRED}" alt="OC Map" style="width:100%;border-radius:8px;" />
        </div>
      </div>
      <!-- RIGHT: 4 Region maps in 2x2 grid -->
      <div style="flex:0 0 340px;display:grid;grid-template-columns:1fr 1fr;gap:16px;">
        <div style="text-align:center;background:{WHITE};border-radius:12px;padding:16px;box-shadow:0 1px 8px rgba(0,0,0,0.04);">
          <img src="{NORTH_CENTRAL}" alt="Central/North" style="height:80px;" />
          <p style="font-size:11px;color:{NAVY};font-weight:600;margin-top:6px;font-family:Inter,sans-serif;">Central/North</p>
        </div>
        <div style="text-align:center;background:{WHITE};border-radius:12px;padding:16px;box-shadow:0 1px 8px rgba(0,0,0,0.04);">
          <img src="{NORTH_COASTAL}" alt="N/Central Coastal" style="height:80px;" />
          <p style="font-size:11px;color:{NAVY};font-weight:600;margin-top:6px;font-family:Inter,sans-serif;">N/Central Coastal</p>
        </div>
        <div style="text-align:center;background:{WHITE};border-radius:12px;padding:16px;box-shadow:0 1px 8px rgba(0,0,0,0.04);">
          <img src="{SOUTH_OC}" alt="South OC" style="height:80px;" />
          <p style="font-size:11px;color:{NAVY};font-weight:600;margin-top:6px;font-family:Inter,sans-serif;">South OC</p>
        </div>
        <div style="text-align:center;background:{WHITE};border-radius:12px;padding:16px;box-shadow:0 1px 8px rgba(0,0,0,0.04);">
          <img src="{IRVINE_SVG}" alt="Irvine" style="height:80px;" />
          <p style="font-size:11px;color:{NAVY};font-weight:600;margin-top:6px;font-family:Inter,sans-serif;">Irvine</p>
        </div>
      </div>
    </div>
    <p style="font-family:Inter,sans-serif;font-size:11px;color:#aaa;font-style:italic;text-align:center;margin-top:20px;">
      Note: Geographic analyses in this study are based on ZIP code of residence.
    </p>
  </div>
</section>

<!-- Region by Age Chart -->
<section style="padding:56px 20px;background:{WHITE};">
  <div class="sf-chart-card">
    <h3 style="font-family:'Playfair Display',serif;font-size:26px;color:{NAVY};margin:0 0 6px;">Region by Age</h3>
    <p style="font-family:Inter,sans-serif;font-size:14px;color:{MUTED};margin-bottom:24px;">Orange County Jewish Households</p>
    <div class="sf-chart-wrap">
      <canvas id="regionAgeChart"></canvas>
    </div>
    <div style="display:flex;gap:14px;flex-wrap:wrap;margin-top:16px;font-family:Inter,sans-serif;font-size:11px;color:{MUTED};">
      <span><span style="display:inline-block;width:11px;height:11px;background:{NAVY};border-radius:2px;margin-right:3px;vertical-align:middle;"></span>22-44</span>
      <span><span style="display:inline-block;width:11px;height:11px;background:{ROYAL};border-radius:2px;margin-right:3px;vertical-align:middle;"></span>45-54</span>
      <span><span style="display:inline-block;width:11px;height:11px;background:{LIGHT_BLUE};border-radius:2px;margin-right:3px;vertical-align:middle;"></span>55-64</span>
      <span><span style="display:inline-block;width:11px;height:11px;background:{TEAL};border-radius:2px;margin-right:3px;vertical-align:middle;"></span>65-74</span>
      <span><span style="display:inline-block;width:11px;height:11px;background:#9BB8D8;border-radius:2px;margin-right:3px;vertical-align:middle;"></span>75+</span>
    </div>
  </div>
</section>

<!-- Employment & Education -->
<section style="padding:56px 20px;background:{LIGHT_BG};">
  <div style="max-width:960px;margin:0 auto;">
    <h3 style="font-family:'Playfair Display',serif;font-size:26px;color:{NAVY};margin:0 0 6px;text-align:center;">Employment &amp; Education</h3>
    <p style="font-family:Inter,sans-serif;font-size:14px;color:{MUTED};margin-bottom:36px;text-align:center;line-height:1.6;">
      A closer look at employment and educational attainment reveals a highly educated and actively engaged community.
    </p>
    <div class="sf-employ-grid" style="display:grid;grid-template-columns:1fr 1fr;gap:28px;">
      <div class="sf-chart-card" style="padding:28px;">
        <h4 style="font-family:Inter,sans-serif;font-size:15px;color:{NAVY};margin:0 0 20px;font-weight:600;">Employment Status</h4>
        <div style="position:relative;width:100%;height:280px;max-height:280px;">
          <canvas id="employmentChart"></canvas>
        </div>
      </div>
      <div class="sf-chart-card" style="padding:28px;">
        <h4 style="font-family:Inter,sans-serif;font-size:15px;color:{NAVY};margin:0 0 20px;font-weight:600;">Educational Attainment</h4>
        <div style="position:relative;width:100%;height:280px;max-height:280px;">
          <canvas id="educationChart"></canvas>
        </div>
      </div>
    </div>
  </div>
</section>
'''

# Hero — split into native Elementor widgets for editability
hero_title_line1 = heading_widget(
    "2026 Orange County", tag="h1", align="center",
    color=ORANGE, size=52, font_family="Playfair Display",
    font_weight="400", font_style="italic", css_classes="sf-hero-title-1"
)
hero_title_line2 = heading_widget(
    "Jewish Demography Study", tag="h1", align="center",
    color=NAVY, size=52, font_family="Playfair Display",
    font_weight="700", css_classes="sf-hero-title-2"
)

# The rest of the hero (button, dotted lines, blue card) stays as HTML
hero_rest_html = f'''
  <!-- Download Full Report button — centered, with transparent outer layer -->
  <div style="margin-top:30px;margin-bottom:48px;display:flex;justify-content:center;">
    <div style="background:rgba(255,255,255,0.5);border-radius:60px;padding:7px;transform:scale(0.9);">
      <a href="#reports" class="sf-dl-hero-btn" style="display:inline-flex;align-items:center;gap:14px;text-decoration:none;font-family:Inter,sans-serif;font-size:17px;color:#555;font-weight:500;background:white;padding:10px 32px 10px 10px;border-radius:50px;box-shadow:0 2px 12px rgba(0,0,0,0.06);transition:transform 0.3s ease,box-shadow 0.3s ease;">
        <img src="https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Download.svg" alt="" style="height:44px;width:44px;flex-shrink:0;" />
        Download Full Report
      </a>
    </div>
  </div>

  <!-- Vertical dotted circles above card -->
  <div style="display:flex;flex-direction:column;align-items:center;gap:8px;margin:20px auto 6px;">
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
  </div>

  <!-- Blue card with intro paragraph + overlaid wedge -->
  <div style="max-width:760px;margin:0 auto;position:relative;padding-bottom:14px;">
    <div style="background:url('https://samueli.kinsta.cloud/wp-content/uploads/2026/06/SF-Background-Pattern-Blue.jpg') center/cover;border-radius:28px;padding:60px 56px;">
      <p style="font-family:Inter,sans-serif;font-size:16px;line-height:1.8;color:white;margin:0;text-align:center;">
        For the first time, a demographic study offers insights into the size, characteristics, locations, and current needs of the Orange County Jewish community. Funded by the Samueli Foundation and conducted by the Cohen Center for Modern Jewish Studies at Brandeis University in partnership with NORC at the University of Chicago, the study draws directly on the voices of thousands of community members to build the most complete picture of Jewish life in Orange County ever assembled.
      </p>
    </div>
    <!-- Orange wedge overlaid at bottom edge of card -->
    <div style="position:absolute;bottom:0;left:50%;transform:translateX(-50%);z-index:2;">
      <img src="https://samueli.kinsta.cloud/wp-content/uploads/2026/06/Wedge_Dotted-Line.svg" alt="" style="height:28px;" />
    </div>
  </div>

  <!-- Long vertical dot trail from wedge down to stories section -->
  <div style="display:flex;flex-direction:column;align-items:center;gap:8px;margin:0 auto;padding:6px 0 0;">
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
    <span style="width:7px;height:7px;border-radius:50%;background:{NAVY};display:block;"></span>
  </div>
'''

# Wrap page_open div before hero
homepage.append(container([html_widget(page_open)], width="full", padding=pad(0,0,0,0)))

hero_container = container(
    [hero_title_line1, hero_title_line2, html_widget(hero_rest_html)],
    bg_color=LIGHT_BG, width="full",
    padding=pad(160,20,40,20), css_id="hero"
)
homepage.append(hero_container)

# Stories section + rest of hero_html (animation, cards, etc.)
homepage.append(container([html_widget(hero_html)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# MINI REPORT SECTIONS (Daily Life, Jewish Life, Hot Topics)
# ════════════════════════════════════════════════════════════════

def flip_card_html(question, bg_color, bg_pattern):
    return f'''<div class="sf-flip-card">
  <div class="sf-flip-inner">
    <div class="sf-flip-front" style="background:{bg_color};background-image:url('{bg_pattern}');background-size:cover;background-blend-mode:soft-light;">
      <img src="{FLIP_SVG}" alt="" style="height:18px;margin-bottom:14px;opacity:0.7;" />
      <p style="font-family:'Playfair Display',serif;font-style:italic;font-size:16px;color:white;line-height:1.5;margin:0;">{question}</p>
    </div>
    <div class="sf-flip-back">
      <p style="margin:0;">Flip to explore this topic in the full mini report. Download below to discover the answer.</p>
    </div>
  </div>
</div>'''

def mini_section(num, title, desc, questions, sid, card_color, card_bg, mag_img, section_bg):
    cards = "\n".join([flip_card_html(q, card_color, card_bg) for q in questions])
    return f'''
<section id="{sid}" style="padding:80px 20px;background:{section_bg};">
  <div style="max-width:1100px;margin:0 auto;">
    <!-- Section header centered -->
    <div style="text-align:center;margin-bottom:48px;">
      <p style="font-family:Inter,sans-serif;font-size:12px;letter-spacing:3px;text-transform:uppercase;color:{ORANGE};font-weight:600;margin-bottom:14px;">Section {num}</p>
      <h2 style="font-family:'Playfair Display',serif;font-size:40px;color:{NAVY};margin:0 0 14px;">{title}</h2>
      <p style="font-family:Inter,sans-serif;font-size:15px;color:{MUTED};max-width:580px;margin:0 auto;line-height:1.7;">{desc}</p>
    </div>
    <!-- Two-column: magazine LEFT, flip cards RIGHT -->
    <div style="display:flex;gap:48px;align-items:center;flex-wrap:wrap;margin-bottom:40px;">
      <div style="flex:1;min-width:320px;max-width:480px;">
        <img src="{mag_img}" alt="{title} Report" style="width:100%;border-radius:8px;box-shadow:0 8px 32px rgba(0,0,0,0.12);" />
      </div>
      <div style="flex:1;min-width:320px;display:flex;flex-direction:column;gap:20px;">
        {cards}
      </div>
    </div>
    <!-- Download button centered -->
    <div style="text-align:center;">
      <a href="#" class="sf-dl-btn">
        <img src="{DOWNLOAD_SVG}" alt="" />
        Download Mini Report
      </a>
    </div>
  </div>
</section>
'''

daily_html = mini_section("02", "Daily Life",
    "An exploration of the financial circumstances, health and well-being, and patterns of residence in Orange County.",
    ["Can Jewish people in Orange County actually make ends meet?",
     "How is the composition of the Orange County Jewish community evolving?",
     "What patterns of health and well-being exist in the community?"],
    "daily-life", OLIVE, BG_GREEN, MAG_DAILY, LIGHT_BG)

jewish_html = mini_section("03", "Jewish Life",
    "A dive into personal Jewish identity and connection, ritual practices, and engagement with Jewish institutions and community.",
    ["How do members of our community express their Jewish identities?",
     "What barriers keep people from participating in Jewish life in OC?",
     "Are Jewish children participating in key identity formation experiences?"],
    "jewish-life", TEAL, BG_TEAL, MAG_JEWISH, WHITE)

hot_html = mini_section("04", "Hot Topics",
    "Perspectives on key topics facing the community, including antisemitism, Israel, and politics.",
    ["Where is the community more aligned than we might have thought?",
     "Where are there opportunities to bridge divides?",
     "How can we work together to combat antisemitism?"],
    "hot-topics", NAVY, BG_DRK_BLUE, MAG_HOT, LIGHT_BG)

homepage.append(container([html_widget(daily_html + jewish_html + hot_html)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# REPORTS SECTION
# ════════════════════════════════════════════════════════════════
reports_html = f'''
<section id="reports" style="padding:80px 20px;background:{WHITE};">
  <div style="max-width:960px;margin:0 auto;text-align:center;">
    <h2 style="font-family:'Playfair Display',serif;font-size:40px;color:{NAVY};margin:0 0 14px;">Reports</h2>
    <p style="font-family:Inter,sans-serif;font-size:15px;color:{MUTED};max-width:580px;margin:0 auto 48px;line-height:1.7;">
      Download the full reports and mini reports from the 2026 Orange County Jewish Demography Study.
    </p>

    <!-- Main Reports -->
    <div style="display:grid;grid-template-columns:1fr 1fr;gap:28px;margin-bottom:40px;">
      <div style="background:{WHITE};border:1px solid #e8e8e8;border-radius:16px;padding:40px 28px;text-align:center;box-shadow:0 2px 12px rgba(0,0,0,0.04);">
        <div style="width:72px;height:90px;background:linear-gradient(135deg,{ROYAL},{NAVY});border-radius:10px;display:inline-flex;align-items:center;justify-content:center;margin-bottom:20px;">
          <span style="color:white;font-size:22px;">&#128196;</span>
        </div>
        <h4 style="font-family:'Playfair Display',serif;font-size:19px;color:{NAVY};margin:0 0 8px;">Community Findings Report</h4>
        <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};margin-bottom:20px;line-height:1.6;">The comprehensive community-facing summary of findings.</p>
        <a href="#" style="display:inline-flex;align-items:center;gap:8px;color:{ORANGE};font-family:Inter,sans-serif;font-size:14px;font-weight:600;text-decoration:none;">
          <img src="{DOWNLOAD_SVG}" alt="" style="height:16px;" /> Download PDF
        </a>
      </div>
      <div style="background:{WHITE};border:1px solid #e8e8e8;border-radius:16px;padding:40px 28px;text-align:center;box-shadow:0 2px 12px rgba(0,0,0,0.04);">
        <div style="width:72px;height:90px;background:linear-gradient(135deg,{ROYAL},{NAVY});border-radius:10px;display:inline-flex;align-items:center;justify-content:center;margin-bottom:20px;">
          <span style="color:white;font-size:22px;">&#128196;</span>
        </div>
        <h4 style="font-family:'Playfair Display',serif;font-size:19px;color:{NAVY};margin:0 0 8px;">Research Report</h4>
        <p style="font-family:Inter,sans-serif;font-size:13px;color:{MUTED};margin-bottom:20px;line-height:1.6;">The full academic research report with methodology and detailed findings.</p>
        <a href="#" style="display:inline-flex;align-items:center;gap:8px;color:{ORANGE};font-family:Inter,sans-serif;font-size:14px;font-weight:600;text-decoration:none;">
          <img src="{DOWNLOAD_SVG}" alt="" style="height:16px;" /> Download PDF
        </a>
      </div>
    </div>

    <!-- Mini Reports Grid -->
    <div class="sf-mini-reports-grid" style="display:grid;grid-template-columns:repeat(4,1fr);gap:16px;">
      <div style="background:{ROYAL};background-image:url('{BG_DRK_BLUE}');background-size:cover;background-blend-mode:soft-light;border-radius:14px;padding:32px 16px;text-align:center;">
        <p style="font-family:'Playfair Display',serif;font-style:italic;font-size:16px;color:white;margin:0 0 16px;">Overview</p>
        <a href="#" class="sf-dl-btn" style="font-size:13px;padding:10px 22px;">
          <img src="{DOWNLOAD_SVG}" alt="" style="height:14px;" /> Download
        </a>
      </div>
      <div style="background:{OLIVE};background-image:url('{BG_GREEN}');background-size:cover;background-blend-mode:soft-light;border-radius:14px;padding:32px 16px;text-align:center;">
        <p style="font-family:'Playfair Display',serif;font-style:italic;font-size:16px;color:white;margin:0 0 16px;">Daily Life</p>
        <a href="#" class="sf-dl-btn" style="font-size:13px;padding:10px 22px;">
          <img src="{DOWNLOAD_SVG}" alt="" style="height:14px;" /> Download
        </a>
      </div>
      <div style="background:{TEAL};background-image:url('{BG_TEAL}');background-size:cover;background-blend-mode:soft-light;border-radius:14px;padding:32px 16px;text-align:center;">
        <p style="font-family:'Playfair Display',serif;font-style:italic;font-size:16px;color:white;margin:0 0 16px;">Jewish Life</p>
        <a href="#" class="sf-dl-btn" style="font-size:13px;padding:10px 22px;">
          <img src="{DOWNLOAD_SVG}" alt="" style="height:14px;" /> Download
        </a>
      </div>
      <div style="background:{NAVY};background-image:url('{BG_DRK_BLUE}');background-size:cover;background-blend-mode:soft-light;border-radius:14px;padding:32px 16px;text-align:center;">
        <p style="font-family:'Playfair Display',serif;font-style:italic;font-size:16px;color:white;margin:0 0 16px;">Hot Topics</p>
        <a href="#" class="sf-dl-btn" style="font-size:13px;padding:10px 22px;">
          <img src="{DOWNLOAD_SVG}" alt="" style="height:14px;" /> Download
        </a>
      </div>
    </div>
  </div>
</section>
'''

homepage.append(container([html_widget(reports_html)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# FAQs
# ════════════════════════════════════════════════════════════════
faq_data = [
    ("What is the 2026 Orange County Jewish Demography Study?",
     "The 2026 OC Jewish Demography Study is the first comprehensive demographic study of the Orange County Jewish community. Funded by the Samueli Foundation and conducted by the Cohen Center for Modern Jewish Studies at Brandeis University in partnership with NORC at the University of Chicago, it provides insights into the size, characteristics, and needs of the local Jewish population."),
    ("How was the data collected?",
     "Data was collected through a multi-method approach including an online survey of Jewish households in Orange County, supplemented by community engagement and outreach to ensure broad participation across all segments of the Jewish community."),
    ("How many people participated in the study?",
     "Thousands of community members contributed their voices to this study, making it the most comprehensive picture of Jewish life in Orange County ever assembled."),
    ("Who funded the study?",
     "The study was funded by the Samueli Foundation, reflecting their commitment to understanding and supporting the Orange County Jewish community."),
    ("How can I use the findings?",
     "The findings are available for community organizations, planners, educators, and individuals to better understand the Jewish community in Orange County. Download the reports and mini reports to explore specific topics."),
    ("Where can I learn more?",
     "Visit the Reports section above to download the full Community Findings Report, the Research Report, and individual mini reports on Overview, Daily Life, Jewish Life, and Hot Topics."),
]

faq_items_html = ""
for q, a in faq_data:
    faq_items_html += f'''
    <div class="sf-faq-item">
      <button onclick="this.parentElement.classList.toggle('open')" style="width:100%;text-align:left;padding:20px 0;background:none;border:none;cursor:pointer;display:flex;justify-content:space-between;align-items:center;gap:16px;">
        <span style="font-family:'Playfair Display',serif;font-size:16px;color:{NAVY};font-weight:600;text-align:left;">{q}</span>
        <span class="faq-icon" style="font-size:22px;color:{ORANGE};transition:transform 0.3s;flex-shrink:0;">+</span>
      </button>
      <div class="sf-faq-answer" style="max-height:0;overflow:hidden;transition:max-height 0.4s ease;">
        <p style="font-family:Inter,sans-serif;font-size:14px;color:{BODY_TEXT};line-height:1.7;padding:0 0 20px;">{a}</p>
      </div>
    </div>'''

faqs_html = f'''
<section id="faqs" style="padding:80px 20px;background:{LIGHT_BG};">
  <div style="max-width:760px;margin:0 auto;">
    <h2 style="font-family:'Playfair Display',serif;font-size:40px;color:{NAVY};margin:0 0 40px;text-align:center;">Frequently Asked Questions</h2>
    {faq_items_html}
  </div>
</section>
'''

homepage.append(container([html_widget(faqs_html)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# FOOTER — Three logos + nav + copyright
# ════════════════════════════════════════════════════════════════
footer_html = f'''
<footer style="background:{NAVY};padding:56px 20px;">
  <!-- Logo row -->
  <div style="display:flex;justify-content:center;align-items:center;gap:48px;flex-wrap:wrap;margin-bottom:36px;padding-bottom:28px;border-bottom:1px solid rgba(255,255,255,0.12);">
    <img src="{COHEN_LOGO}" alt="Cohen Center" style="height:48px;width:auto;opacity:0.85;" />
    <img src="{BLUE_LOGO}" alt="Samueli Foundation" style="height:40px;width:auto;filter:brightness(0) invert(1);opacity:0.85;" />
    <div style="font-family:Inter,sans-serif;font-size:13px;color:rgba(255,255,255,0.6);text-align:center;line-height:1.4;">
      <strong style="font-size:15px;">NORC</strong><br><span style="font-size:11px;">at the University of Chicago</span>
    </div>
  </div>
  <!-- Nav -->
  <div style="text-align:center;margin-bottom:14px;">
    <a href="#hero" style="color:rgba(255,255,255,0.65);text-decoration:none;font-family:Inter,sans-serif;font-size:13px;">Home</a>
    <span style="color:rgba(255,255,255,0.25);margin:0 12px;">|</span>
    <a href="#reports" style="color:rgba(255,255,255,0.65);text-decoration:none;font-family:Inter,sans-serif;font-size:13px;">Reports</a>
    <span style="color:rgba(255,255,255,0.25);margin:0 12px;">|</span>
    <a href="#faqs" style="color:rgba(255,255,255,0.65);text-decoration:none;font-family:Inter,sans-serif;font-size:13px;">FAQs</a>
  </div>
  <p style="text-align:center;font-family:Inter,sans-serif;font-size:11px;color:rgba(255,255,255,0.35);margin:0;">&copy;2026 Samueli Foundation</p>
</footer>
{page_close}
'''

homepage.append(container([html_widget(footer_html)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# CHART.JS INIT SCRIPT (separate widget so it loads last)
# ════════════════════════════════════════════════════════════════
charts_js = f'''
<script>
(function initSamueliCharts() {{
  function go() {{
    if (typeof Chart === 'undefined') {{
      // Load Chart.js if not present
      var s = document.createElement('script');
      s.src = 'https://cdn.jsdelivr.net/npm/chart.js@4/dist/chart.umd.min.js';
      s.onload = renderAll;
      document.head.appendChild(s);
    }} else {{
      renderAll();
    }}
  }}

  function renderAll() {{
    // Age Chart
    var a = document.getElementById('ageChart');
    if (a && !a._chartDone) {{
      a._chartDone = true;
      new Chart(a, {{
        type:'bar',
        data:{{
          labels:['18-34 Yrs','35-49 Yrs','50-64 Yrs','65-74 Yrs','75+ Yrs'],
          datasets:[
            {{label:'OC Jewish',data:[21,18,27,17,17],backgroundColor:'{ROYAL}',borderRadius:4,barPercentage:0.7}},
            {{label:'OC Pop',data:[28,29,23,25,20],backgroundColor:'#2E8B8B',borderRadius:4,barPercentage:0.7}},
            {{label:'US Jewish',data:[25,17,12,13,9],backgroundColor:'#9BB8D8',borderRadius:4,barPercentage:0.7}}
          ]
        }},
        options:{{responsive:true,maintainAspectRatio:false,plugins:{{legend:{{display:false}}}},
          scales:{{y:{{beginAtZero:true,max:35,ticks:{{callback:function(v){{return v+'%'}},font:{{size:11}}}},grid:{{color:'#eee'}}}},x:{{ticks:{{font:{{size:12}}}},grid:{{display:false}}}}}}
        }}
      }});
    }}

    // Region by Age
    var r = document.getElementById('regionAgeChart');
    if (r && !r._chartDone) {{
      r._chartDone = true;
      new Chart(r, {{
        type:'bar',
        data:{{
          labels:['Central/North','N/Central Coastal','South OC','Irvine'],
          datasets:[
            {{label:'22-44',data:[28,22,35,38],backgroundColor:'{NAVY}',borderRadius:3}},
            {{label:'45-54',data:[18,16,20,22],backgroundColor:'{ROYAL}',borderRadius:3}},
            {{label:'55-64',data:[22,24,18,20],backgroundColor:'{LIGHT_BLUE}',borderRadius:3}},
            {{label:'65-74',data:[18,20,15,12],backgroundColor:'{TEAL}',borderRadius:3}},
            {{label:'75+',data:[14,18,12,8],backgroundColor:'#9BB8D8',borderRadius:3}}
          ]
        }},
        options:{{responsive:true,maintainAspectRatio:false,plugins:{{legend:{{display:false}}}},
          scales:{{x:{{stacked:true,ticks:{{font:{{size:11}}}},grid:{{display:false}}}},y:{{stacked:true,beginAtZero:true,max:100,ticks:{{callback:function(v){{return v+'%'}},font:{{size:11}}}},grid:{{color:'#eee'}}}}}}
        }}
      }});
    }}

    // Employment Donut
    var e = document.getElementById('employmentChart');
    if (e && !e._chartDone) {{
      e._chartDone = true;
      new Chart(e, {{
        type:'doughnut',
        data:{{
          labels:['Working (62%)','Retired (30%)','Not Working (5%)','Student (3%)'],
          datasets:[{{data:[62,30,5,3],backgroundColor:['{NAVY}','{ORANGE}','{LIGHT_BLUE}','#9BB8D8'],borderWidth:0,cutout:'58%'}}]
        }},
        options:{{responsive:true,maintainAspectRatio:false,plugins:{{legend:{{position:'bottom',labels:{{font:{{size:11}},padding:14,usePointStyle:true,pointStyle:'circle'}}}}}}}}
      }});
    }}

    // Education Bars
    var ed = document.getElementById('educationChart');
    if (ed && !ed._chartDone) {{
      ed._chartDone = true;
      new Chart(ed, {{
        type:'bar',
        data:{{
          labels:['Graduate/Prof','Bachelor\\'s','Associate','HS Diploma','In HS','Other'],
          datasets:[
            {{label:'OC Jewish HH',data:[48,32,4,8,3,5],backgroundColor:'{NAVY}',borderRadius:3,barPercentage:0.55}},
            {{label:'All OC HH',data:[22,28,8,24,8,10],backgroundColor:'{LIGHT_BLUE}',borderRadius:3,barPercentage:0.55}}
          ]
        }},
        options:{{indexAxis:'y',responsive:true,maintainAspectRatio:false,plugins:{{legend:{{position:'bottom',labels:{{font:{{size:10}},padding:10,usePointStyle:true,pointStyle:'circle'}}}}}},
          scales:{{x:{{beginAtZero:true,max:60,ticks:{{callback:function(v){{return v+'%'}},font:{{size:10}}}},grid:{{color:'#eee'}}}},y:{{ticks:{{font:{{size:10}}}},grid:{{display:false}}}}}}
        }}
      }});
    }}
  }}

  // ── LOGO ASSEMBLY ANIMATION ──
  function initLogoAnimation() {{
    if (typeof gsap === 'undefined' || typeof ScrollTrigger === 'undefined') return;
    gsap.registerPlugin(ScrollTrigger);

    var stage = document.getElementById('stories-stage');
    if (!stage || stage._animDone) return;
    stage._animDone = true;

    var shapes = stage.querySelectorAll('.logo-shape');

    // Starting: scattered around the headline (relative to center 50%/50%)
    var startOffsets = [
      {{ x: -280, y: -160 }},   // top-left
      {{ x: 280, y: -140 }},    // top-right
      {{ x: -320, y: 140 }},    // bottom-left
      {{ x: 300, y: 160 }},     // bottom-right
      {{ x: -340, y: 0 }},      // mid-left
      {{ x: 320, y: 10 }}       // mid-right
    ];

    // Final: clean, evenly-spaced circle below headline
    // Position relative to the stage center but shifted down
    var r = 52;
    var finalOffsets = [];
    for (var i = 0; i < 6; i++) {{
      var angle = (i * 60 - 90) * Math.PI / 180;
      finalOffsets.push({{ x: Math.cos(angle) * r, y: 220 + Math.sin(angle) * r }});
    }}

    // Set initial scattered positions
    shapes.forEach(function(s, i) {{
      gsap.set(s, {{
        x: startOffsets[i].x,
        y: startOffsets[i].y,
        opacity: 0.85,
        scale: 1
      }});
    }});

    // Main timeline — triggered when headline is centered in viewport
    var tl = gsap.timeline({{
      scrollTrigger: {{
        trigger: '#stories-text',
        start: 'center center',   // begins when headline hits viewport center
        end: '+=600',             // animation plays over 600px of scroll
        scrub: 1.5,
        pin: '#stories-section',  // pin the section during animation
        pinSpacing: true
      }}
    }});

    // Phase 1: Shapes converge toward center (0 → 0.5)
    shapes.forEach(function(s, i) {{
      tl.to(s, {{
        x: 0,
        y: 200,
        opacity: 0.7,
        scale: 0.4,
        duration: 0.5,
        ease: 'power2.inOut'
      }}, 0);
    }});

    // Phase 2: Shapes fade out + Blue Logo fades in (crossfade at 0.4 → 0.7)
    shapes.forEach(function(s) {{
      tl.to(s, {{
        opacity: 0,
        scale: 0.2,
        duration: 0.25
      }}, 0.45);
    }});

    tl.to('#assembled-logo', {{
      opacity: 1,
      duration: 0.25,
      ease: 'power2.out'
    }}, 0.5);

    // Phase 3: "One Community." fades in (0.6 → 0.85)
    tl.to('#community-text', {{
      opacity: 1,
      duration: 0.25,
      ease: 'power2.out'
    }}, 0.6);

    // ── SECTION CARDS SCROLL HIGHLIGHT ──
    var steps = document.querySelectorAll('.scroll-step');
    var cards = document.querySelectorAll('.sc-card');

    steps.forEach(function(step) {{
      var idx = parseInt(step.dataset.step);
      ScrollTrigger.create({{
        trigger: step,
        start: 'top 70%',
        end: 'bottom 30%',
        onEnter: function() {{
          // Reveal this text
          step.style.opacity = '1';
          step.style.transform = 'translateY(0)';
          // Highlight the matching card
          cards.forEach(function(c, i) {{
            var card = c.querySelector('.sf-section-card');
            if (i === idx) {{
              card.style.transform = 'scale(1.08) translateY(-6px)';
              card.style.boxShadow = '0 12px 40px rgba(0,0,0,0.25)';
              card.style.opacity = '1';
            }} else {{
              card.style.transform = 'scale(0.95)';
              card.style.boxShadow = '0 2px 12px rgba(0,0,0,0.08)';
              card.style.opacity = '0.5';
            }}
          }});
        }},
        onLeaveBack: function() {{
          step.style.opacity = '0';
          step.style.transform = 'translateY(20px)';
          // Reset all cards if scrolling back above first step
          if (idx === 0) {{
            cards.forEach(function(c) {{
              var card = c.querySelector('.sf-section-card');
              card.style.transform = '';
              card.style.boxShadow = '';
              card.style.opacity = '';
            }});
          }}
        }}
      }});
    }});
  }}

  if (document.readyState === 'loading') {{
    document.addEventListener('DOMContentLoaded', function() {{ go(); initLogoAnimation(); }});
  }} else {{
    go();
    initLogoAnimation();
  }}
}})();
</script>
'''

homepage.append(container([html_widget(charts_js)], width="full", padding=pad(0,0,0,0)))

# ════════════════════════════════════════════════════════════════
# INJECT
# ════════════════════════════════════════════════════════════════
elementor_data = json.dumps(homepage)

print("Injecting Elementor data...")
r = requests.post(
    f"{BASE}/?rest_route=/wp/v2/pages/{HOME_ID}",
    auth=AUTH,
    json={
        "meta": {
            "_elementor_data": elementor_data,
            "_elementor_edit_mode": "builder",
            "_elementor_template_type": "wp-page",
            "_elementor_version": "4.1.1",
            "_elementor_page_settings": {"template": "elementor_canvas"}
        },
        "content": "",
        "template": "elementor_canvas"
    }
)
print(f"Status: {r.status_code}")
if r.status_code == 200:
    print("✅ Homepage rebuilt — v3 with timeline, confetti, constrained charts, pill buttons!")
else:
    print(f"Error: {r.text[:800]}")

# Set template
r2 = requests.post(f"{BASE}/?rest_route=/wp/v2/pages/{HOME_ID}", auth=AUTH, json={"template": "elementor_canvas"})
print(f"Template: {r2.status_code}")

print(f"\nView: {BASE}/")
print(f"Edit: {BASE}/wp-admin/post.php?post={HOME_ID}&action=elementor")
