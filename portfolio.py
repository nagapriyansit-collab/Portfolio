import html
import streamlit as st

# ==============================================================================
# Single-source-of-truth configuration & URLs (easy to edit)
# ==============================================================================
BI_SYSTEM_LIVE_URL = (
    "https://vercel.com/kadaiflow/bi-chatbot-project/EFRHTaAXLwj4vuUwWBB6mUKdY4W1"
)

PROFILE = {
    "name": "Nagapriya N",
    "role": "Software & AI/ML Developer · B.E. Computer Science",
    "headline": "Building reliable Python software, AI-powered BI tools, and data-driven systems.",
    "summary": (
        "Final-year B.E. Computer Science student (CGPA 8.22) focused on Python, "
        "automated data pipelines, interactive business intelligence, and IoT systems. "
        "I turn messy data into clear, production-ready software."
    ),
    "email": "nagapriya.nstd@gmail.com",
    "github": "https://github.com/nagapriya-n",
    "linkedin": "https://www.linkedin.com/in/nagapriya-n",
    "huggingface": "https://huggingface.co/nagapriya-n",
}

SKILLS = {
    "Languages": ["Python", "Java", "SQL", "HTML/CSS"],
    "Frameworks & APIs": ["Streamlit", "Flask", "JDBC", "Servlets / JSP", "REST APIs"],
    "AI / LLM Tools": ["Data Cleaning Pipelines", "IQR Outlier Detection", "Prompt Engineering", "BI Automation"],
    "Databases & Deployment": ["MySQL", "Git & GitHub", "Vercel", "AWS DevOps Basics"],
}

PROJECTS = [
    {
        "title": "AI-Powered Business Intelligence System",
        "featured": True,
        "meta": "2026 · Featured Project",
        "summary": (
            "End-to-end BI chatbot and automated data cleaning system that detects quality issues, "
            "removes duplicates, handles missing values, applies IQR outlier filtering, and generates "
            "actionable insights across CSV, Excel, and JSON datasets."
        ),
        "tech": ["Python", "Streamlit", "Pandas", "NumPy", "AI/BI"],
        "live_url": BI_SYSTEM_LIVE_URL,
        "source_url": PROFILE["github"],
    },
    {
        "title": "Interactive BI Analytics Dashboard",
        "featured": False,
        "meta": "2026 · Completed",
        "summary": (
            "Centralized business intelligence dashboard that tracks key performance metrics, "
            "visualizes multi-dimensional trends, and delivers clean executive reporting."
        ),
        "tech": ["Python", "Streamlit", "Data Visualization"],
        "live_url": BI_SYSTEM_LIVE_URL,
        "source_url": PROFILE["github"],
    },
    {
        "title": "Enviropulse — Smart IoT Early Warning System",
        "featured": False,
        "meta": "2025 – Present · MSME IDEA Hackathon 5.0",
        "summary": (
            "IoT-based environmental monitoring and early warning system built with Arduino and "
            "sensor arrays to detect anomalies and trigger timely alerts."
        ),
        "tech": ["Arduino", "IoT Sensors", "Embedded Systems"],
        "live_url": None,
        "source_url": PROFILE["github"],
    },
]

# ==============================================================================
# Page configuration
# ==============================================================================
st.set_page_config(
    page_title="Nagapriya N — Software & AI/ML Developer Portfolio",
    page_icon="💻",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ==============================================================================
# Custom CSS: Typography, Sticky Header, Responsive Grid, Accessibility
# ==============================================================================
st.markdown(
    """
    <meta name="description" content="Portfolio of Nagapriya N — Software & AI/ML Developer building Python data pipelines, AI-powered Business Intelligence systems, and IoT solutions.">
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
    <style>
      :root {
        --bg: #0b0f19;
        --surface: #111827;
        --surface-2: #161f33;
        --border: rgba(148, 163, 184, 0.18);
        --text: #f8fafc;
        --muted: #94a3b8;
        --accent: #38bdf8;
        --accent-strong: #0284c7;
        --accent-soft: rgba(56, 189, 248, 0.12);
        --radius: 14px;
      }

      html {
        scroll-behavior: smooth;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      }

      /* Hide default Streamlit chrome for a clean portfolio presentation */
      #MainMenu, header[data-testid="stHeader"], footer {
        visibility: hidden;
        height: 0;
      }

      .stApp {
        background: radial-gradient(1200px 600px at 15% -10%, rgba(56, 189, 248, 0.10), transparent 60%),
                    radial-gradient(900px 500px at 85% 0%, rgba(99, 102, 241, 0.08), transparent 55%),
                    var(--bg);
        color: var(--text);
        overflow-x: hidden;
      }

      .block-container {
        padding-top: 0 !important;
        padding-bottom: 3rem !important;
        max-width: 1120px !important;
      }

      /* Focus ring for keyboard accessibility */
      a:focus-visible, button:focus-visible {
        outline: 2px solid var(--accent) !important;
        outline-offset: 3px !important;
        border-radius: 6px;
      }

      /* Sticky Top Navigation */
      .top-nav {
        position: sticky;
        top: 0;
        z-index: 999;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        background: rgba(11, 15, 25, 0.82);
        border-bottom: 1px solid var(--border);
        padding: 0.85rem 1.25rem;
        margin: 0 -1rem 2rem -1rem;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 1rem;
        flex-wrap: wrap;
      }

      .nav-brand {
        font-weight: 700;
        font-size: 1.05rem;
        color: var(--text);
        text-decoration: none;
        letter-spacing: -0.02em;
      }

      .nav-links {
        display: flex;
        align-items: center;
        gap: 1.25rem;
        flex-wrap: wrap;
      }

      .nav-links a {
        color: var(--muted);
        text-decoration: none;
        font-size: 0.9rem;
        font-weight: 500;
        transition: color 0.18s ease;
      }

      .nav-links a:hover {
        color: var(--text);
      }

      .nav-actions {
        display: flex;
        align-items: center;
        gap: 0.65rem;
      }

      .icon-btn {
        display: inline-flex;
        align-items: center;
        justify-content: center;
        width: 36px;
        height: 36px;
        border-radius: 9px;
        border: 1px solid var(--border);
        background: var(--surface);
        color: var(--muted);
        text-decoration: none;
        transition: border-color 0.18s ease, color 0.18s ease, transform 0.18s ease;
      }

      .icon-btn:hover {
        color: var(--text);
        border-color: var(--accent);
        transform: translateY(-1px);
      }

      .nav-cta {
        display: inline-flex;
        align-items: center;
        padding: 0.45rem 0.9rem;
        border-radius: 9px;
        background: var(--accent);
        color: #06121e !important;
        font-weight: 600;
        font-size: 0.88rem;
        text-decoration: none;
        transition: background 0.18s ease, transform 0.18s ease;
      }

      .nav-cta:hover {
        background: #7dd3fc;
        transform: translateY(-1px);
      }

      /* Hero Section */
      .hero {
        padding: 2.5rem 0 2rem 0;
        border-bottom: 1px solid var(--border);
        margin-bottom: 2.5rem;
      }

      .hero-kicker {
        display: inline-block;
        padding: 0.3rem 0.75rem;
        border-radius: 999px;
        background: var(--accent-soft);
        color: var(--accent);
        font-size: 0.82rem;
        font-weight: 600;
        margin-bottom: 1rem;
        border: 1px solid rgba(56, 189, 248, 0.25);
      }

      .hero h1 {
        font-size: clamp(2rem, 4.5vw, 3.15rem);
        font-weight: 800;
        line-height: 1.12;
        letter-spacing: -0.03em;
        margin: 0 0 1rem 0;
        color: var(--text);
      }

      .hero p {
        font-size: 1.08rem;
        line-height: 1.65;
        color: var(--muted);
        max-width: 68ch;
        margin: 0 0 1.65rem 0;
      }

      .hero-cta-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.85rem;
      }

      .btn-primary {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.7rem 1.25rem;
        border-radius: 10px;
        background: var(--accent);
        color: #06121e !important;
        font-weight: 600;
        font-size: 0.95rem;
        text-decoration: none;
        transition: background 0.18s ease, transform 0.18s ease;
      }

      .btn-primary:hover {
        background: #7dd3fc;
        transform: translateY(-1px);
      }

      .btn-secondary {
        display: inline-flex;
        align-items: center;
        gap: 0.45rem;
        padding: 0.7rem 1.25rem;
        border-radius: 10px;
        background: var(--surface);
        border: 1px solid var(--border);
        color: var(--text) !important;
        font-weight: 600;
        font-size: 0.95rem;
        text-decoration: none;
        transition: border-color 0.18s ease, transform 0.18s ease;
      }

      .btn-secondary:hover {
        border-color: var(--accent);
        transform: translateY(-1px);
      }

      /* Section Headings */
      .section {
        padding: 1.5rem 0 2.25rem 0;
        border-bottom: 1px solid var(--border);
      }

      .section-label {
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.1em;
        color: var(--accent);
        font-weight: 700;
        margin-bottom: 0.35rem;
      }

      .section-title {
        font-size: 1.65rem;
        font-weight: 700;
        letter-spacing: -0.02em;
        color: var(--text);
        margin: 0 0 1.25rem 0;
      }

      /* Cards & Grids */
      .grid-2 {
        display: grid;
        grid-template-columns: repeat(2, minmax(0, 1fr));
        gap: 1.15rem;
      }

      .grid-3 {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 1.15rem;
      }

      .card {
        background: var(--surface);
        border: 1px solid var(--border);
        border-radius: var(--radius);
        padding: 1.35rem;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        transition: border-color 0.2s ease, transform 0.2s ease;
      }

      .card:hover {
        border-color: rgba(56, 189, 248, 0.45);
        transform: translateY(-2px);
      }

      .card-featured {
        border-color: rgba(56, 189, 248, 0.5);
        background: linear-gradient(180deg, rgba(56, 189, 248, 0.08) 0%, var(--surface) 45%);
      }

      .card-meta {
        font-size: 0.8rem;
        color: var(--accent);
        font-weight: 600;
        margin-bottom: 0.4rem;
      }

      .card h3 {
        font-size: 1.15rem;
        font-weight: 700;
        color: var(--text);
        margin: 0 0 0.6rem 0;
      }

      .card p {
        font-size: 0.94rem;
        line-height: 1.6;
        color: var(--muted);
        margin: 0 0 1rem 0;
      }

      .pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.45rem;
        margin-bottom: 1.1rem;
      }

      .pill {
        display: inline-block;
        padding: 0.25rem 0.62rem;
        border-radius: 999px;
        background: var(--surface-2);
        border: 1px solid var(--border);
        color: #cbd5e1;
        font-size: 0.78rem;
        font-weight: 500;
      }

      .card-actions {
        display: flex;
        flex-wrap: wrap;
        gap: 0.6rem;
        margin-top: auto;
      }

      .btn-sm-primary {
        display: inline-flex;
        align-items: center;
        padding: 0.45rem 0.85rem;
        border-radius: 8px;
        background: var(--accent);
        color: #06121e !important;
        font-size: 0.84rem;
        font-weight: 600;
        text-decoration: none;
      }

      .btn-sm-primary:hover {
        background: #7dd3fc;
      }

      .btn-sm-ghost {
        display: inline-flex;
        align-items: center;
        padding: 0.45rem 0.85rem;
        border-radius: 8px;
        border: 1px solid var(--border);
        background: transparent;
        color: var(--text) !important;
        font-size: 0.84rem;
        font-weight: 500;
        text-decoration: none;
      }

      .btn-sm-ghost:hover {
        border-color: var(--accent);
      }

      .list-clean {
        margin: 0;
        padding-left: 1.15rem;
        color: var(--muted);
        line-height: 1.7;
        font-size: 0.95rem;
      }

      .list-clean li {
        margin-bottom: 0.4rem;
      }

      .site-footer {
        padding: 2rem 0 1rem 0;
        text-align: center;
        color: var(--muted);
        font-size: 0.9rem;
      }

      /* Responsive Breakpoints: Tablet (<= 900px) & Mobile (<= 640px) */
      @media (max-width: 900px) {
        .grid-3 {
          grid-template-columns: repeat(2, minmax(0, 1fr));
        }
      }

      @media (max-width: 640px) {
        .grid-2, .grid-3 {
          grid-template-columns: 1fr;
        }
        .nav-links {
          display: none;
        }
        .hero {
          padding: 1.5rem 0 1.5rem 0;
        }
      }
    </style>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Sticky Header & Navigation
# ==============================================================================
st.markdown(
    f"""
    <header class="top-nav" role="banner">
      <a class="nav-brand" href="#top">{html.escape(PROFILE["name"])}</a>
      <nav class="nav-links" aria-label="Primary navigation">
        <a href="#about">About</a>
        <a href="#skills">Skills</a>
        <a href="#projects">Projects</a>
        <a href="#experience">Experience</a>
        <a href="#contact">Contact</a>
      </nav>
      <div class="nav-actions">
        <a class="icon-btn" href="{html.escape(PROFILE["github"])}" target="_blank" rel="noopener noreferrer" aria-label="GitHub Profile" title="GitHub">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.65.5.5 5.65.5 12c0 5.08 3.29 9.39 7.86 10.91.58.11.79-.25.79-.56 0-.28-.01-1.02-.02-2-3.2.7-3.88-1.54-3.88-1.54-.52-1.33-1.28-1.69-1.28-1.69-1.05-.72.08-.7.08-.7 1.16.08 1.77 1.19 1.77 1.19 1.03 1.76 2.7 1.25 3.36.96.1-.75.4-1.25.73-1.54-2.55-.29-5.24-1.28-5.24-5.68 0-1.25.45-2.28 1.19-3.08-.12-.29-.52-1.46.11-3.05 0 0 .97-.31 3.17 1.18a11.04 11.04 0 0 1 5.78 0c2.2-1.49 3.17-1.18 3.17-1.18.63 1.59.23 2.76.11 3.05.74.8 1.19 1.83 1.19 3.08 0 4.41-2.69 5.39-5.25 5.67.41.35.78 1.05.78 2.12 0 1.53-.01 2.76-.01 3.14 0 .31.21.68.8.56A11.51 11.51 0 0 0 23.5 12C23.5 5.65 18.35.5 12 .5z"/></svg>
        </a>
        <a class="icon-btn" href="{html.escape(PROFILE["linkedin"])}" target="_blank" rel="noopener noreferrer" aria-label="LinkedIn Profile" title="LinkedIn">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.98 3.5C4.98 4.88 3.87 6 2.5 6S0 4.88 0 3.5 1.12 1 2.5 1s2.48 1.12 2.48 2.5zM.5 8h4V23h-4V8zm7.5 0h3.8v2.05h.05c.53-1 1.82-2.05 3.75-2.05 4.01 0 4.75 2.64 4.75 6.07V23h-4v-7.9c0-1.88-.03-4.3-2.62-4.3-2.62 0-3.02 2.05-3.02 4.16V23h-4V8z"/></svg>
        </a>
        <a class="icon-btn" href="{html.escape(PROFILE["huggingface"])}" target="_blank" rel="noopener noreferrer" aria-label="Hugging Face Profile" title="Hugging Face">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-3.5 8a1.25 1.25 0 1 1 0 2.5 1.25 1.25 0 0 1 0-2.5zm7 0a1.25 1.25 0 1 1 0 2.5 1.25 1.25 0 0 1 0-2.5zM12 18c-2.28 0-4.22-1.35-5-3.25h10c-.78 1.9-2.72 3.25-5 3.25z"/></svg>
        </a>
        <a class="nav-cta" href="#contact">Contact</a>
      </div>
    </header>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Hero Section
# ==============================================================================
st.markdown(
    f"""
    <main id="top">
      <section class="hero" aria-label="Introduction">
        <span class="hero-kicker">{html.escape(PROFILE["role"])}</span>
        <h1>{html.escape(PROFILE["headline"])}</h1>
        <p>{html.escape(PROFILE["summary"])}</p>
        <div class="hero-cta-row">
          <a class="btn-primary" href="#projects">View Projects →</a>
          <a class="btn-secondary" href="#contact">Contact / Resume</a>
        </div>
      </section>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# About Section
# ==============================================================================
st.markdown(
    """
      <section id="about" class="section" aria-labelledby="about-heading">
        <div class="section-label">Background</div>
        <h2 id="about-heading" class="section-title">About</h2>
        <div class="card">
          <p style="margin-bottom: 0.75rem;">
            I'm a final-year B.E. Computer Science and Engineering student at Sethu Institute of Technology
            with a CGPA of 8.22. My foundation is in data structures, algorithms, and object-oriented programming,
            and I'm seeking a software or AI/ML engineering role where I can build scalable, reliable systems.
          </p>
          <p style="margin-bottom: 0;">
            My recent work spans automated data cleaning pipelines, AI-powered Business Intelligence dashboards,
            and an IoT-based environmental early warning system.
          </p>
        </div>
      </section>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Skills Section (Grouped Badges)
# ==============================================================================
skill_cards_html = ""
for group, items in SKILLS.items():
    badges = "".join(f'<span class="pill">{html.escape(item)}</span>' for item in items)
    skill_cards_html += f"""
      <div class="card">
        <h3>{html.escape(group)}</h3>
        <div class="pill-row" style="margin-bottom: 0;">{badges}</div>
      </div>
    """

st.markdown(
    f"""
      <section id="skills" class="section" aria-labelledby="skills-heading">
        <div class="section-label">Technical Toolkit</div>
        <h2 id="skills-heading" class="section-title">Skills</h2>
        <div class="grid-2">
          {skill_cards_html}
        </div>
      </section>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Projects Section
# ==============================================================================
project_cards_html = ""
for proj in PROJECTS:
    card_cls = "card card-featured" if proj["featured"] else "card"
    pills = "".join(f'<span class="pill">{html.escape(t)}</span>' for t in proj["tech"])
    live_btn = (
        f'<a class="btn-sm-primary" href="{html.escape(proj["live_url"])}" '
        f'target="_blank" rel="noopener noreferrer">Live Demo ↗</a>'
        if proj["live_url"]
        else ""
    )
    src_btn = (
        f'<a class="btn-sm-ghost" href="{html.escape(proj["source_url"])}" '
        f'target="_blank" rel="noopener noreferrer">Source Code</a>'
        if proj["source_url"]
        else ""
    )
    project_cards_html += f"""
      <article class="{card_cls}">
        <div>
          <div class="card-meta">{html.escape(proj["meta"])}</div>
          <h3>{html.escape(proj["title"])}</h3>
          <p>{html.escape(proj["summary"])}</p>
        </div>
        <div>
          <div class="pill-row">{pills}</div>
          <div class="card-actions">{live_btn}{src_btn}</div>
        </div>
      </article>
    """

st.markdown(
    f"""
      <section id="projects" class="section" aria-labelledby="projects-heading">
        <div class="section-label">Selected Work</div>
        <h2 id="projects-heading" class="section-title">Projects</h2>
        <div class="grid-3">
          {project_cards_html}
        </div>
      </section>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Experience & Education Section
# ==============================================================================
st.markdown(
    """
      <section id="experience" class="section" aria-labelledby="exp-heading">
        <div class="section-label">Journey</div>
        <h2 id="exp-heading" class="section-title">Experience &amp; Education</h2>
        <div class="grid-2">
          <div class="card">
            <div class="card-meta">Experience</div>
            <h3>Full Stack Java Web Development Internship</h3>
            <p><strong>Novi Tech</strong> · 30 days — Built hands-on web modules using Java, JDBC, Servlets, JSP, and MySQL.</p>
            <h3 style="margin-top: 0.5rem;">Full Stack Web Development Course (Java)</h3>
            <p style="margin-bottom: 0;"><strong>Scope Tech Solutions</strong> · 1 week — Offline intensive with practical industry exposure.</p>
          </div>
          <div class="card" id="education">
            <div class="card-meta">Education</div>
            <h3>B.E. Computer Science and Engineering</h3>
            <p><strong>Sethu Institute of Technology</strong> · 2023 – 2027 · CGPA 8.22</p>
            <h3 style="margin-top: 0.5rem;">Higher Secondary Certificate (HSC)</h3>
            <p style="margin-bottom: 0;"><strong>Sundram Matriculation Higher Secondary School</strong> · 2022 – 2023 · 77%</p>
          </div>
        </div>
      </section>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Certifications, Achievements & Leadership
# ==============================================================================
st.markdown(
    """
      <section class="section" aria-labelledby="credentials-heading">
        <div class="section-label">Credentials &amp; Impact</div>
        <h2 id="credentials-heading" class="section-title">Certifications, Achievements &amp; Leadership</h2>
        <div class="grid-2">
          <div class="card">
            <h3>Certifications &amp; Achievements</h3>
            <ul class="list-clean">
              <li>AWS — Getting Started with DevOps in AWS</li>
              <li>Python Programming — Infosys Springboard</li>
              <li>Google AI Essentials &amp; CRM Basics — Google</li>
              <li>Data Science Certificate — TCSiON</li>
              <li>Submitted Enviropulse to MSME IDEA Hackathon 5.0</li>
              <li>NPTEL Elite + Silver in Human-Computer Interaction</li>
            </ul>
          </div>
          <div class="card">
            <h3>Leadership &amp; Co-curricular</h3>
            <ul class="list-clean">
              <li><strong>NSS:</strong> Editing Committee Member &amp; Class Coordinator for community service programs.</li>
              <li><strong>Rotaract Club:</strong> Hosted the Vigilance Program promoting civic awareness.</li>
              <li><strong>ERUPTA (CSE Committee):</strong> Event and symposium planning volunteer.</li>
              <li>Workshops on <em>Technology in Talent Acquisition</em> and <em>Advanced Web Apps using Python Flask</em>.</li>
            </ul>
          </div>
        </div>
      </section>
    """,
    unsafe_allow_html=True,
)

# ==============================================================================
# Contact / Footer
# ==============================================================================
st.markdown(
    f"""
      <section id="contact" class="section" style="border-bottom: none;" aria-labelledby="contact-heading">
        <div class="section-label">Get In Touch</div>
        <h2 id="contact-heading" class="section-title">Let's Connect</h2>
        <div class="card">
          <p>Open to Python, Software Engineering, and AI/ML roles. Feel free to reach out directly.</p>
          <div class="card-actions">
            <a class="btn-primary" href="mailto:{html.escape(PROFILE["email"])}">Email: {html.escape(PROFILE["email"])}</a>
            <a class="btn-secondary" href="{html.escape(PROFILE["github"])}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
            <a class="btn-secondary" href="{html.escape(PROFILE["linkedin"])}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>
            <a class="btn-secondary" href="{html.escape(PROFILE["huggingface"])}" target="_blank" rel="noopener noreferrer">Hugging Face ↗</a>
          </div>
        </div>
      </section>
    </main>
    <footer class="site-footer" role="contentinfo">
      © 2026 {html.escape(PROFILE["name"])} · Built with Python &amp; Streamlit
    </footer>
    """,
    unsafe_allow_html=True,
)
