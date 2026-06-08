#!/usr/bin/env python3
"""
Build the Samueli Foundation homepage content via WP REST API.
Injects structured HTML that works with Elementor's Custom HTML widgets.
"""
import requests
import json

BASE = "https://samueli.kinsta.cloud"
AUTH = ("brandastic", "O6gM FkBm 0gEd 7azQ 8aQH 7QgM")
HOME_ID = 11
REPORTS_ID = 12
FAQ_ID = 13

def wp_update_page(page_id, content, template="elementor_canvas"):
    """Update a page's content and template."""
    r = requests.post(
        f"{BASE}/?rest_route=/wp/v2/pages/{page_id}",
        auth=AUTH,
        json={
            "content": content,
            "template": template
        }
    )
    return r.status_code, r.json().get('id', 'error') if 'json' in r.headers.get('Content-Type','') else r.text[:200]

# ============================================================
# HOMEPAGE HTML - Full scrolling single-page layout
# ============================================================

homepage_html = """
<!-- Samueli Foundation - 2026 OC Jewish Demography Study -->
<!-- Global Styles + Fonts -->
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400;1,700&family=Inter:wght@300;400;500;600;700&display=swap');

:root {
  --navy: #1B2A4A;
  --orange: #F37021;
  --royal-blue: #2E5DAA;
  --teal: #1A7A7A;
  --olive: #4A7A6A;
  --coral: #E8735A;
  --light-bg: #F8F9FA;
  --text-dark: #333333;
  --text-gray: #666666;
  --white: #FFFFFF;
}

* { box-sizing: border-box; margin: 0; padding: 0; }

body {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  color: var(--text-dark);
  background: var(--white);
  overflow-x: hidden;
}

.samueli-page {
  width: 100%;
  max-width: 100%;
}

/* Top accent bar */
.top-bar {
  width: 100%;
  height: 5px;
  background: linear-gradient(90deg, var(--navy) 0%, var(--royal-blue) 100%);
  position: fixed;
  top: 0;
  left: 0;
  z-index: 9999;
}

/* Navigation */
.samueli-nav {
  position: sticky;
  top: 5px;
  z-index: 999;
  background: rgba(255,255,255,0.97);
  backdrop-filter: blur(10px);
  padding: 16px 0;
  text-align: center;
  border-bottom: 1px solid #eee;
}

.samueli-nav .nav-inner {
  max-width: 1200px;
  margin: 0 auto;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 40px;
}

.samueli-nav .nav-links {
  display: flex;
  gap: 32px;
  list-style: none;
}

.samueli-nav .nav-links a {
  color: var(--text-gray);
  text-decoration: none;
  font-size: 14px;
  font-weight: 500;
  letter-spacing: 0.5px;
  transition: color 0.3s;
}

.samueli-nav .nav-links a:hover,
.samueli-nav .nav-links a.active {
  color: var(--navy);
  font-weight: 600;
}

.btn-download {
  display: inline-block;
  background: var(--orange);
  color: var(--white) !important;
  padding: 12px 24px;
  border-radius: 6px;
  font-weight: 600;
  font-size: 13px;
  text-decoration: none;
  letter-spacing: 0.5px;
  transition: background 0.3s, transform 0.2s;
}

.btn-download:hover {
  background: #e0611a;
  transform: translateY(-1px);
}

/* Section shared styles */
.section {
  padding: 80px 40px;
  max-width: 1200px;
  margin: 0 auto;
}

.section-full {
  padding: 80px 0;
  width: 100%;
}

/* Star of David pattern */
.star-pattern {
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60' viewBox='0 0 60 60'%3E%3Cpolygon points='30,5 37,20 52,20 40,30 44,45 30,36 16,45 20,30 8,20 23,20' fill='none' stroke='rgba(255,255,255,0.08)' stroke-width='1'/%3E%3C/svg%3E");
  background-repeat: repeat;
}

/* ===== HERO SECTION ===== */
.hero {
  text-align: center;
  padding: 100px 40px 60px;
  max-width: 900px;
  margin: 0 auto;
}

.hero .orange-diamond {
  width: 12px;
  height: 12px;
  background: var(--orange);
  transform: rotate(45deg);
  margin: 0 auto 30px;
}

.hero h1 {
  font-family: 'Playfair Display', Georgia, serif;
  font-weight: 700;
  line-height: 1.2;
  margin-bottom: 30px;
}

.hero h1 .line1 {
  display: block;
  color: var(--royal-blue);
  font-size: clamp(28px, 4vw, 48px);
}

.hero h1 .line2 {
  display: block;
  color: var(--navy);
  font-size: clamp(28px, 4vw, 48px);
}

.hero .intro-text {
  font-size: 16px;
  line-height: 1.8;
  color: var(--text-gray);
  max-width: 700px;
  margin: 0 auto;
}

/* ===== STORIES SECTION ===== */
.stories-section {
  text-align: center;
  padding: 80px 40px;
  background: var(--light-bg);
}

.stories-section .big-number {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(48px, 6vw, 72px);
  font-weight: 700;
  color: var(--navy);
  line-height: 1.1;
}

.stories-section .star-icon {
  color: var(--orange);
  font-size: 32px;
  margin: 20px 0;
}

.stories-section .subtitle {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(36px, 4vw, 56px);
  font-weight: 700;
  color: var(--navy);
}

/* ===== FOUR SECTIONS CARDS ===== */
.sections-intro {
  text-align: center;
  padding: 80px 40px 40px;
  max-width: 900px;
  margin: 0 auto;
}

.sections-intro p {
  font-size: 18px;
  color: var(--text-gray);
  margin-bottom: 40px;
}

.four-cards {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  max-width: 900px;
  margin: 0 auto 40px;
  padding: 0 40px;
}

.section-card {
  padding: 28px 20px;
  border-radius: 12px;
  text-align: center;
  color: var(--white);
  cursor: pointer;
  transition: transform 0.3s, box-shadow 0.3s;
  position: relative;
  overflow: hidden;
}

.section-card::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='40' height='40' viewBox='0 0 40 40'%3E%3Cpolygon points='20,3 25,13 35,13 27,20 29,30 20,24 11,30 13,20 5,13 15,13' fill='none' stroke='rgba(255,255,255,0.1)' stroke-width='0.5'/%3E%3C/svg%3E");
  background-repeat: repeat;
  pointer-events: none;
}

.section-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 8px 24px rgba(0,0,0,0.15);
}

.section-card h3 {
  font-family: 'Playfair Display', Georgia, serif;
  font-style: italic;
  font-size: 18px;
  font-weight: 700;
  position: relative;
  z-index: 1;
}

.section-card .card-icon {
  font-size: 24px;
  margin-top: 12px;
  color: var(--orange);
  position: relative;
  z-index: 1;
}

.card-overview { background: var(--royal-blue); }
.card-daily { background: var(--olive); }
.card-jewish { background: var(--teal); }
.card-hot { background: var(--navy); }

/* Section explainer text */
.section-explainer {
  text-align: center;
  padding: 0 40px 60px;
  max-width: 700px;
  margin: 0 auto;
}

.section-explainer p {
  font-size: 16px;
  line-height: 1.8;
  color: var(--text-gray);
  margin-bottom: 20px;
}

.btn-reports {
  display: inline-block;
  background: var(--orange);
  color: var(--white) !important;
  padding: 14px 32px;
  border-radius: 6px;
  font-weight: 600;
  font-size: 14px;
  text-decoration: none;
  margin-top: 20px;
  transition: background 0.3s;
}

.btn-reports:hover {
  background: #e0611a;
}

/* ===== OVERVIEW SECTION ===== */
.overview-header {
  text-align: center;
  padding: 80px 40px 40px;
  background: var(--light-bg);
}

.overview-header .section-num {
  font-size: 13px;
  color: var(--orange);
  letter-spacing: 3px;
  text-transform: uppercase;
  font-weight: 600;
  margin-bottom: 8px;
}

.overview-header h2 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(28px, 3.5vw, 40px);
  color: var(--navy);
  margin-bottom: 12px;
}

.overview-header .overview-sub {
  font-size: 15px;
  color: var(--text-gray);
  max-width: 600px;
  margin: 0 auto;
}

/* Key stats */
.key-stats {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 40px;
  max-width: 900px;
  margin: 0 auto;
  padding: 60px 40px;
  background: var(--light-bg);
  text-align: center;
}

.stat-block .stat-number {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(36px, 4vw, 52px);
  font-weight: 700;
  color: var(--navy);
  line-height: 1.1;
}

.stat-block .stat-label {
  font-size: 14px;
  color: var(--text-gray);
  margin-top: 8px;
  line-height: 1.5;
}

/* Gender */
.gender-row {
  display: flex;
  justify-content: center;
  gap: 40px;
  padding: 20px 40px 60px;
  background: var(--light-bg);
}

.gender-item {
  text-align: center;
  font-size: 15px;
  color: var(--text-gray);
}

.gender-item strong {
  color: var(--navy);
  font-size: 18px;
}

/* Charts container */
.chart-section {
  max-width: 900px;
  margin: 0 auto;
  padding: 60px 40px;
}

.chart-section h3 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 24px;
  color: var(--navy);
  margin-bottom: 8px;
}

.chart-section .chart-note {
  font-size: 14px;
  color: var(--text-gray);
  margin-bottom: 24px;
  line-height: 1.6;
}

.chart-container {
  width: 100%;
  max-width: 800px;
  margin: 0 auto 40px;
  background: var(--white);
  border-radius: 12px;
  padding: 24px;
  box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

.chart-footnote {
  font-size: 12px;
  color: #999;
  font-style: italic;
  margin-top: 8px;
}

/* Map placeholder */
.map-section {
  max-width: 1000px;
  margin: 0 auto;
  padding: 60px 40px;
  text-align: center;
}

.map-section h3 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 24px;
  color: var(--navy);
  margin-bottom: 8px;
}

.map-section .map-sub {
  font-size: 14px;
  color: var(--text-gray);
  margin-bottom: 24px;
}

.map-placeholder {
  width: 100%;
  height: 500px;
  background: #EEF3F7;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #7A95A8;
  font-size: 16px;
  border: 2px dashed #ccc;
}

/* ===== MINI REPORT SECTIONS (Daily Life, Jewish Life, Hot Topics) ===== */
.mini-section {
  padding: 80px 40px;
  max-width: 1100px;
  margin: 0 auto;
}

.mini-section.alt-bg {
  background: var(--light-bg);
}

.mini-section .section-num {
  font-size: 13px;
  color: var(--orange);
  letter-spacing: 3px;
  text-transform: uppercase;
  font-weight: 600;
  margin-bottom: 8px;
  text-align: center;
}

.mini-section h2 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: clamp(28px, 3.5vw, 40px);
  color: var(--navy);
  text-align: center;
  margin-bottom: 12px;
}

.mini-section .section-desc {
  font-size: 15px;
  color: var(--text-gray);
  text-align: center;
  max-width: 600px;
  margin: 0 auto 40px;
  line-height: 1.7;
}

/* Flip cards */
.flip-cards {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 24px;
  margin-bottom: 40px;
}

.flip-card {
  perspective: 1000px;
  height: 220px;
  cursor: pointer;
}

.flip-card-inner {
  position: relative;
  width: 100%;
  height: 100%;
  transition: transform 0.6s;
  transform-style: preserve-3d;
}

.flip-card:hover .flip-card-inner {
  transform: rotateY(180deg);
}

.flip-card-front, .flip-card-back {
  position: absolute;
  width: 100%;
  height: 100%;
  -webkit-backface-visibility: hidden;
  backface-visibility: hidden;
  border-radius: 16px;
  padding: 28px;
  display: flex;
  align-items: center;
  justify-content: center;
  text-align: center;
}

.flip-card-front {
  color: var(--white);
  font-family: 'Playfair Display', Georgia, serif;
  font-style: italic;
  font-size: 17px;
  line-height: 1.5;
  font-weight: 600;
}

.flip-card-front.bg-olive { background: var(--olive); }
.flip-card-front.bg-teal { background: var(--teal); }
.flip-card-front.bg-navy { background: var(--navy); }
.flip-card-front.bg-coral { background: var(--coral); }

.flip-card-back {
  background: var(--white);
  transform: rotateY(180deg);
  color: var(--text-dark);
  font-size: 14px;
  line-height: 1.7;
  box-shadow: 0 4px 16px rgba(0,0,0,0.1);
  border: 1px solid #eee;
}

/* Book mockup placeholder */
.book-mockup {
  text-align: center;
  margin-top: 40px;
}

.book-placeholder {
  width: 300px;
  height: 400px;
  background: #EEF3F7;
  border-radius: 12px;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  color: #7A95A8;
  font-size: 14px;
  border: 2px dashed #ccc;
  margin-bottom: 20px;
}

/* ===== LEARN MORE ===== */
.learn-more {
  text-align: center;
  padding: 80px 40px;
  background: var(--light-bg);
}

.learn-more h2 {
  font-family: 'Playfair Display', Georgia, serif;
  font-size: 32px;
  color: var(--navy);
  margin-bottom: 16px;
}

.learn-more p {
  font-size: 16px;
  color: var(--text-gray);
  margin-bottom: 24px;
}

/* ===== FOOTER ===== */
.samueli-footer {
  background: var(--navy);
  color: #8AABC0;
  padding: 60px 40px;
  text-align: center;
  position: relative;
  overflow: hidden;
}

.samueli-footer::before {
  content: '';
  position: absolute;
  inset: 0;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='60' height='60' viewBox='0 0 60 60'%3E%3Cpolygon points='30,5 37,20 52,20 40,30 44,45 30,36 16,45 20,30 8,20 23,20' fill='none' stroke='rgba(255,255,255,0.05)' stroke-width='1'/%3E%3C/svg%3E");
  background-repeat: repeat;
  pointer-events: none;
}

.footer-logos {
  display: flex;
  justify-content: center;
  gap: 40px;
  margin-bottom: 32px;
  position: relative;
  z-index: 1;
}

.footer-logo-placeholder {
  width: 140px;
  height: 50px;
  background: rgba(255,255,255,0.1);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #8AABC0;
  font-size: 12px;
}

.footer-nav {
  display: flex;
  justify-content: center;
  gap: 24px;
  margin-bottom: 24px;
  position: relative;
  z-index: 1;
}

.footer-nav a {
  color: #8AABC0;
  text-decoration: none;
  font-size: 14px;
  transition: color 0.3s;
}

.footer-nav a:hover {
  color: var(--white);
}

.footer-copyright {
  font-size: 13px;
  color: #6A8BA0;
  position: relative;
  z-index: 1;
}

/* ===== RESPONSIVE ===== */
@media (max-width: 768px) {
  .four-cards {
    grid-template-columns: repeat(2, 1fr);
  }
  .key-stats {
    grid-template-columns: 1fr;
    gap: 24px;
  }
  .flip-cards {
    grid-template-columns: 1fr;
  }
  .gender-row {
    flex-direction: column;
    gap: 12px;
  }
  .samueli-nav .nav-inner {
    flex-direction: column;
    gap: 12px;
  }
  .footer-logos {
    flex-direction: column;
    align-items: center;
    gap: 16px;
  }
}
</style>

<!-- Chart.js, GSAP, and scroll animations loaded via samueli-templates plugin -->

<div class="samueli-page">

<!-- Top Bar -->
<div class="top-bar"></div>

<!-- Navigation -->
<nav class="samueli-nav">
  <div class="nav-inner">
    <div style="font-family:'Playfair Display',serif; font-size:14px; color:var(--navy); font-weight:600;">
      2026 OC Jewish Demography Study
    </div>
    <ul class="nav-links">
      <li><a href="/" class="active">Home</a></li>
      <li><a href="/reports/">Reports</a></li>
      <li><a href="/faqs/">FAQs</a></li>
    </ul>
    <a href="#" class="btn-download">Download Full Report</a>
  </div>
</nav>

<!-- HERO -->
<section class="hero" data-animate="fade-up">
  <div class="orange-diamond"></div>
  <h1>
    <span class="line1">2026 Orange County</span>
    <span class="line2">Jewish Demography Study</span>
  </h1>
  <p class="intro-text">
    For the first time, a demographic study offers insights into the size, characteristics, locations, and current needs of the Orange County Jewish community. Funded by the Samueli Foundation and conducted by the Cohen Center for Modern Jewish Studies at Brandeis University in partnership with NORC at the University of Chicago, the study draws directly on the voices of thousands of community members to build the most complete picture of Jewish life in Orange County ever assembled.
  </p>
</section>

<!-- 93,500 STORIES -->
<section class="stories-section" data-animate="fade-up">
  <div class="big-number">93,500 Stories.</div>
  <div class="star-icon">✡</div>
  <div class="subtitle">One Community.</div>
</section>

<!-- FOUR SECTIONS -->
<section class="sections-intro" data-animate="fade-up">
  <p>The study's findings can be organized into four sections.</p>
</section>

<div class="four-cards" data-animate="slide-in">
  <div class="section-card card-overview">
    <h3>Overview</h3>
    <div class="card-icon">⬇</div>
  </div>
  <div class="section-card card-daily">
    <h3>Daily Life</h3>
    <div class="card-icon">⬇</div>
  </div>
  <div class="section-card card-jewish">
    <h3>Jewish Life</h3>
    <div class="card-icon">⬇</div>
  </div>
  <div class="section-card card-hot">
    <h3>Hot Topics</h3>
    <div class="card-icon">⬇</div>
  </div>
</div>

<div class="section-explainer" data-animate="fade-up">
  <p><strong>Start with the Overview</strong> to understand key demographic information about the local Jewish community.</p>
  <p><strong>Explore the other mini reports</strong> to engage more deeply on specific topics.</p>
  <p><strong>Read across them</strong> to develop your own perspective on the experiences of Jewish people in Orange County.</p>
  <a href="/reports/" class="btn-reports">View All Reports</a>
</div>

<!-- ===== SECTION 01: OVERVIEW ===== -->
<div class="overview-header" data-animate="fade-up">
  <div class="section-num">01 | Overview</div>
  <h2>OC's Jewish Community at a Glance</h2>
  <p class="overview-sub">A demographic overview of the community, including size, age, geography, household composition, and more.</p>
</div>

<!-- Key Stats -->
<div class="key-stats" data-animate="count-up">
  <div class="stat-block">
    <div class="stat-number" data-count="93500">93,500</div>
    <div class="stat-label">Jewish Individuals<br><small>The OC Jewish population including all adults and children</small></div>
  </div>
  <div class="stat-block">
    <div class="stat-number" data-count="57000">57,000</div>
    <div class="stat-label">Jewish Households</div>
  </div>
  <div class="stat-block">
    <div class="stat-number" data-count="5">5%</div>
    <div class="stat-label">Of All OC Households</div>
  </div>
</div>

<!-- Gender -->
<div class="gender-row" data-animate="fade-up">
  <div class="gender-item"><strong>54%</strong> Female</div>
  <div class="gender-item"><strong>45%</strong> Male</div>
  <div class="gender-item"><strong>1%</strong> Prefer to self-describe</div>
</div>

<!-- Age Chart -->
<div class="chart-section" data-animate="fade-up">
  <h3>Age</h3>
  <p class="chart-note">The OC Jewish community skews older than the general OC and U.S. Jewish populations as a whole.</p>
  <div class="chart-container">
    <canvas id="ageChart" height="300"></canvas>
  </div>
  <p class="chart-footnote">1 ACS 2023 &nbsp; 2 Pew 2020</p>
</div>

<!-- Geography Map -->
<div class="map-section" data-animate="fade-up">
  <h3>Geography</h3>
  <p class="map-sub">Jewish households are present across the county, but not evenly distributed.</p>
  <div class="map-placeholder">
    [ Orange County ZIP Code Map — Awaiting SVG/Image Asset ]
  </div>
  <p class="chart-footnote">Note: Geographic analyses in this study are based on ZIP code of residence.</p>
</div>

<!-- Region by Age Chart -->
<div class="chart-section" data-animate="fade-up">
  <h3>Region by Age</h3>
  <p class="chart-note">Orange County Jewish Households</p>
  <div class="chart-container">
    <canvas id="regionAgeChart" height="300"></canvas>
  </div>
</div>

<!-- Employment & Education -->
<div class="chart-section" data-animate="fade-up">
  <h3>Employment &amp; Education</h3>
  <p class="chart-note">A closer look at employment and educational attainment reveals a highly educated and actively engaged community.</p>
  <div style="display:grid; grid-template-columns: 1fr 1fr; gap: 40px;">
    <div class="chart-container">
      <h4 style="font-size:16px; color:var(--navy); margin-bottom:16px;">Employment Status</h4>
      <canvas id="employmentChart" height="250"></canvas>
    </div>
    <div class="chart-container">
      <h4 style="font-size:16px; color:var(--navy); margin-bottom:16px;">Educational Attainment</h4>
      <canvas id="educationChart" height="250"></canvas>
    </div>
  </div>
</div>

<!-- ===== SECTION 02: DAILY LIFE ===== -->
<div class="mini-section alt-bg" data-animate="fade-up">
  <div class="section-num">02 | Daily Life</div>
  <h2>Daily Life</h2>
  <p class="section-desc">An exploration of the financial circumstances, health and well-being, and patterns of residence in Orange County.</p>
  
  <div class="flip-cards">
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-olive star-pattern">Can Jewish people in Orange County actually make ends meet?</div>
        <div class="flip-card-back">Approximately 60% of OC Jewish households make less than $200K/year. View the full report to learn about how this is impacting the Jewish community.</div>
      </div>
    </div>
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-olive star-pattern">How is the composition of the Orange County Jewish community evolving?</div>
        <div class="flip-card-back">The community is changing in ways that reflect broader national trends while maintaining unique local characteristics.</div>
      </div>
    </div>
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-olive star-pattern">What patterns of health and well-being exist in the community?</div>
        <div class="flip-card-back">The study reveals important insights about community health, access to care, and overall well-being.</div>
      </div>
    </div>
  </div>

  <div class="book-mockup">
    <div class="book-placeholder">[ Daily Life Mini Report Book Mockup ]</div>
    <br>
    <a href="#" class="btn-download">Download Mini Report</a>
  </div>
</div>

<!-- ===== SECTION 03: JEWISH LIFE ===== -->
<div class="mini-section" data-animate="fade-up">
  <div class="section-num">03 | Jewish Life</div>
  <h2>Jewish Life</h2>
  <p class="section-desc">A dive into personal Jewish identity and connection, ritual practices, and engagement with Jewish institutions and community.</p>
  
  <div class="flip-cards">
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-teal star-pattern">How do members of our community express their Jewish identities?</div>
        <div class="flip-card-back">Identity expression varies widely, from religious observance to cultural connection, revealing a diverse and multifaceted community.</div>
      </div>
    </div>
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-teal star-pattern">What barriers keep people from participating in Jewish life in OC?</div>
        <div class="flip-card-back">Cost, accessibility, and relevance are among the key barriers identified by community members.</div>
      </div>
    </div>
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-teal star-pattern">Are Jewish children participating in key identity formation experiences?</div>
        <div class="flip-card-back">The study examines participation in Jewish education, camps, youth groups, and other formative experiences.</div>
      </div>
    </div>
  </div>

  <div class="book-mockup">
    <div class="book-placeholder">[ Jewish Life Mini Report Book Mockup ]</div>
    <br>
    <a href="#" class="btn-download">Download Mini Report</a>
  </div>
</div>

<!-- ===== SECTION 04: HOT TOPICS ===== -->
<div class="mini-section alt-bg" data-animate="fade-up">
  <div class="section-num">04 | Hot Topics</div>
  <h2>Hot Topics</h2>
  <p class="section-desc">Perspectives on key topics facing the community, including antisemitism, Israel, and politics.</p>
  
  <div class="flip-cards">
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-navy star-pattern">Where is the community more aligned than we might have thought?</div>
        <div class="flip-card-back">Despite perceived divisions, the study reveals surprising areas of consensus within the community.</div>
      </div>
    </div>
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-navy star-pattern">Where are there opportunities to bridge divides?</div>
        <div class="flip-card-back">Key areas for dialogue and connection emerge from the data, pointing toward paths for unity.</div>
      </div>
    </div>
    <div class="flip-card">
      <div class="flip-card-inner">
        <div class="flip-card-front bg-navy star-pattern">How can we work together to combat antisemitism?</div>
        <div class="flip-card-back">Community members share their experiences and perspectives on addressing antisemitism in Orange County.</div>
      </div>
    </div>
  </div>

  <div class="book-mockup">
    <div class="book-placeholder">[ Hot Topics Mini Report Book Mockup ]</div>
    <br>
    <a href="#" class="btn-download">Download Mini Report</a>
  </div>
</div>

<!-- LEARN MORE -->
<section class="learn-more" data-animate="fade-up">
  <h2>Learn More</h2>
  <p>Visit the reports page to see all available studies of the 2026 Orange County Jewish Demography Study</p>
  <a href="/reports/" class="btn-reports">View All Reports</a>
</section>

<!-- FOOTER -->
<footer class="samueli-footer">
  <div class="footer-logos">
    <div class="footer-logo-placeholder">Brandeis</div>
    <div class="footer-logo-placeholder">Samueli Foundation</div>
    <div class="footer-logo-placeholder">NORC</div>
  </div>
  <div class="footer-nav">
    <a href="/">Home</a>
    <a href="/reports/">Reports</a>
    <a href="/faqs/">FAQs</a>
  </div>
  <div class="footer-copyright">&copy; 2026 Samueli Foundation</div>
</footer>

</div><!-- .samueli-page -->

<!-- Charts and animations initialized via samueli-templates plugin wp_footer -->
<!--

  // Color constants
  const NAVY = '#1B2A4A';
  const BLUE = '#2E5DAA';
  const LIGHT_BLUE = '#6BA4DC';
  const TEAL = '#1A7A7A';
  const ORANGE = '#F37021';
  const GRAY = '#CCCCCC';

  // Chart defaults
  Chart.defaults.font.family = "'Inter', sans-serif";
  Chart.defaults.font.size = 12;
  Chart.defaults.color = '#666';

  // ---- AGE DISTRIBUTION CHART ----
  new Chart(document.getElementById('ageChart'), {
    type: 'bar',
    data: {
      labels: ['18-34 Yrs', '35-49 Yrs', '50-64 Yrs', '65-74 Yrs', '75+ Yrs'],
      datasets: [
        {
          label: 'Jewish OC Population',
          data: [15, 18, 22, 25, 20],
          backgroundColor: BLUE,
          borderRadius: 4,
        },
        {
          label: 'OC Population¹',
          data: [28, 22, 20, 16, 14],
          backgroundColor: LIGHT_BLUE,
          borderRadius: 4,
        },
        {
          label: 'U.S. Jewish Population²',
          data: [22, 20, 21, 20, 17],
          backgroundColor: TEAL,
          borderRadius: 4,
        }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'bottom', labels: { usePointStyle: true, padding: 20 } }
      },
      scales: {
        y: { beginAtZero: true, grid: { color: '#F0F0F0' }, ticks: { callback: v => v + '%' } },
        x: { grid: { display: false } }
      }
    }
  });

  // ---- REGION BY AGE CHART ----
  new Chart(document.getElementById('regionAgeChart'), {
    type: 'bar',
    data: {
      labels: ['Central/North', 'North/Central Coastal', 'South OC', 'Irvine'],
      datasets: [
        { label: '22-44 Yrs', data: [25, 20, 22, 30], backgroundColor: '#2E5DAA', borderRadius: 4 },
        { label: '45-54 Yrs', data: [20, 22, 18, 25], backgroundColor: '#4A89DC', borderRadius: 4 },
        { label: '55-64 Yrs', data: [20, 18, 22, 18], backgroundColor: '#6BA4DC', borderRadius: 4 },
        { label: '65-74 Yrs', data: [18, 22, 20, 15], backgroundColor: '#8BBDE0', borderRadius: 4 },
        { label: '75+ Yrs', data: [17, 18, 18, 12], backgroundColor: '#AED4EA', borderRadius: 4 }
      ]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'bottom', labels: { usePointStyle: true, padding: 20 } }
      },
      scales: {
        y: { beginAtZero: true, stacked: true, grid: { color: '#F0F0F0' }, ticks: { callback: v => v + '%' } },
        x: { stacked: true, grid: { display: false } }
      }
    }
  });

  // ---- EMPLOYMENT CHART (Donut) ----
  new Chart(document.getElementById('employmentChart'), {
    type: 'doughnut',
    data: {
      labels: ['Working (62%)', 'Retired (30%)', 'Other (8%)'],
      datasets: [{
        data: [62, 30, 8],
        backgroundColor: [BLUE, ORANGE, GRAY],
        borderWidth: 0,
        cutout: '65%'
      }]
    },
    options: {
      responsive: true,
      plugins: {
        legend: { position: 'bottom', labels: { usePointStyle: true, padding: 16 } }
      }
    }
  });

  // ---- EDUCATION CHART ----
  new Chart(document.getElementById('educationChart'), {
    type: 'bar',
    data: {
      labels: ['High School', 'Associate/Technical', "Bachelor's", 'Graduate/Professional', 'Other'],
      datasets: [{
        label: 'Educational Attainment',
        data: [8, 5, 35, 42, 10],
        backgroundColor: [LIGHT_BLUE, LIGHT_BLUE, BLUE, NAVY, GRAY],
        borderRadius: 4,
      }]
    },
    options: {
      indexAxis: 'y',
      responsive: true,
      plugins: {
        legend: { display: false }
      },
      scales: {
        x: { beginAtZero: true, grid: { color: '#F0F0F0' }, ticks: { callback: v => v + '%' } },
        y: { grid: { display: false } }
      }
    }
  });

  // ===== GSAP SCROLL ANIMATIONS =====
  gsap.registerPlugin(ScrollTrigger);

  // Fade up animations
  gsap.utils.toArray('[data-animate="fade-up"]').forEach(el => {
    gsap.from(el, {
      opacity: 0, y: 40, duration: 0.8, ease: 'power2.out',
      scrollTrigger: { trigger: el, start: 'top 85%', toggleActions: 'play none none none' }
    });
  });

  // Four cards slide in one by one
  gsap.utils.toArray('.section-card').forEach((card, i) => {
    gsap.from(card, {
      opacity: 0, x: -60, duration: 0.5, delay: i * 0.15, ease: 'power2.out',
      scrollTrigger: { trigger: '.four-cards', start: 'top 80%', toggleActions: 'play none none none' }
    });
  });

  // Stat number count-up
  gsap.utils.toArray('.stat-number').forEach(el => {
    const target = parseInt(el.dataset.count);
    if (!target) return;
    gsap.from(el, {
      textContent: 0, duration: 2, ease: 'power1.inOut', snap: { textContent: 1 },
      scrollTrigger: { trigger: el, start: 'top 85%' },
      onUpdate: function() {
        const val = Math.ceil(parseFloat(el.textContent));
        if (target >= 1000) {
          el.textContent = val.toLocaleString();
        } else {
          el.textContent = val + '%';
        }
      }
    });
  });

  // Chart canvas animations
  gsap.utils.toArray('.chart-container').forEach(el => {
    gsap.from(el, {
      opacity: 0, scale: 0.95, duration: 0.8, ease: 'power2.out',
-->
"""

# Push homepage content
code, resp = wp_update_page(HOME_ID, homepage_html)
print(f"Homepage update: {code} - {resp}")

print("\n✅ Homepage built and published!")
print(f"View: {BASE}/")
