import streamlit as st

def get_css() -> str:
    return """
    <!-- FontAwesome for Icons -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', system-ui, -apple-system, sans-serif;
    }
    
    /* Brand Colors */
    :root {
        --primary-bg: #0B0F19; /* Deep navy / near-black */
        --accent-blue: #0066FF; /* Electric blue */
        --accent-cyan: #00E5FF; /* Cyan / teal */
        --highlight-violet: #8B5CF6; /* Soft violet */
        --text-main: #F3F4F6;
        --text-muted: #9CA3AF;
        --card-bg: #111827;
        --border-color: rgba(255, 255, 255, 0.1);
        --brand-gradient: linear-gradient(135deg, var(--accent-blue) 0%, var(--accent-cyan) 100%);
    }

    /* Hide Streamlit Clutter */
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stDeployButton {display: none;}
    
    /* Modern UI styling */
    .brand-logo-container {
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 24px;
    }
    
    .brand-text {
        font-weight: 800;
        font-size: 1.5rem;
        letter-spacing: -0.5px;
        color: white;
        line-height: 1.2;
    }
    
    .brand-text span {
        background: var(--brand-gradient);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    
    .sidebar-subtitle {
        font-size: 0.85rem;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 1px;
        font-weight: 600;
        margin-top: -5px;
    }

    .hero-container {
        text-align: center;
        padding: 40px 20px 30px;
        margin-bottom: 30px;
    }

    .hero-title {
        font-size: 3rem;
        font-weight: 800;
        letter-spacing: -1px;
        margin-bottom: 12px;
        color: white;
    }

    .hero-subtitle {
        font-size: 1.25rem;
        color: var(--text-muted);
        font-weight: 400;
        max-width: 600px;
        margin: 0 auto;
    }

    .hero-badge {
        display: inline-block;
        background: rgba(0, 102, 255, 0.1);
        border: 1px solid rgba(0, 102, 255, 0.3);
        color: var(--accent-cyan);
        padding: 6px 14px;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 600;
        letter-spacing: 1px;
        text-transform: uppercase;
        margin-top: 20px;
    }

    .modern-card {
        background-color: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 24px;
        height: 100%;
    }

    .metric-card {
        background-color: var(--card-bg);
        border: 1px solid var(--border-color);
        border-radius: 12px;
        padding: 20px;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        transition: transform 0.2s, box-shadow 0.2s;
    }

    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 15px rgba(0, 0, 0, 0.2);
        border-color: rgba(0, 229, 255, 0.3);
    }

    .metric-val {
        font-size: 2rem;
        font-weight: 700;
        margin: 8px 0;
    }

    .metric-lbl {
        font-size: 0.85rem;
        color: var(--text-muted);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .hero-score-container {
        display: flex;
        align-items: center;
        justify-content: center;
        gap: 30px;
        background: rgba(11, 15, 25, 0.8);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 16px;
        padding: 30px;
        margin-bottom: 24px;
        position: relative;
        overflow: hidden;
    }

    .hero-score-container::before {
        content: '';
        position: absolute;
        top: 0; left: 0; right: 0; height: 4px;
        background: var(--brand-gradient);
    }
    
    .hero-score-details {
        text-align: left;
    }

    .hero-score-lbl {
        font-size: 1.1rem;
        color: var(--text-muted);
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 1.5px;
    }

    .hero-score-sub {
        font-size: 1.1rem;
        color: #E5E7EB;
        font-weight: 500;
        margin-top: 8px;
    }
    
    /* Circular Progress */
    .circular-chart {
        display: block;
        margin: 0;
        max-width: 120px;
        max-height: 120px;
    }
    
    .circle-bg {
        fill: none;
        stroke: rgba(255,255,255,0.1);
        stroke-width: 3.8;
    }
    
    .circle {
        fill: none;
        stroke-width: 2.8;
        stroke-linecap: round;
        animation: progress 1s ease-out forwards;
    }
    
    @keyframes progress {
        0% {
            stroke-dasharray: 0 100;
        }
    }
    
    .percentage {
        fill: white;
        font-family: 'Inter', sans-serif;
        font-weight: 800;
        font-size: 0.5em;
        text-anchor: middle;
    }

    .skill-badge {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 6px 14px;
        margin: 4px;
        border-radius: 20px;
        font-size: 0.85rem;
        font-weight: 500;
    }

    .skill-match {
        background: rgba(16, 185, 129, 0.1);
        color: #34D399;
        border: 1px solid rgba(16, 185, 129, 0.2);
    }

    .skill-missing {
        background: rgba(239, 68, 68, 0.1);
        color: #F87171;
        border: 1px solid rgba(239, 68, 68, 0.2);
    }

    .skill-extra {
        background: rgba(139, 92, 246, 0.1);
        color: #A78BFA;
        border: 1px solid rgba(139, 92, 246, 0.2);
    }

    .rec-card {
        background-color: var(--card-bg);
        border-left: 4px solid var(--accent-blue);
        border-radius: 8px;
        padding: 16px 20px;
        margin-bottom: 12px;
        border-top: 1px solid var(--border-color);
        border-right: 1px solid var(--border-color);
        border-bottom: 1px solid var(--border-color);
    }

    .rec-title {
        font-weight: 600;
        font-size: 1.05rem;
        color: var(--text-main);
        margin-bottom: 6px;
    }

    .rec-type {
        font-size: 0.7rem;
        background: rgba(255, 255, 255, 0.1);
        padding: 2px 8px;
        border-radius: 12px;
        margin-left: 8px;
        color: var(--text-muted);
        text-transform: uppercase;
    }
    
    .empty-state {
        text-align: center;
        padding: 60px 20px;
        background: var(--card-bg);
        border: 1px dashed var(--border-color);
        border-radius: 16px;
        margin-top: 30px;
    }
    
    .empty-state-icon {
        font-size: 3rem;
        color: var(--accent-blue);
        margin-bottom: 20px;
        opacity: 0.8;
    }
    
    .empty-state-title {
        font-size: 1.5rem;
        font-weight: 700;
        color: var(--text-main);
        margin-bottom: 12px;
    }
    
    .empty-state-desc {
        color: var(--text-muted);
        max-width: 400px;
        margin: 0 auto 24px;
        line-height: 1.6;
    }

    /* Customize Streamlit Buttons */
    div.stButton > button[kind="primary"] {
        background: var(--brand-gradient);
        color: white;
        border: none;
        padding: 0.75rem 1.5rem;
        border-radius: 8px;
        font-weight: 600;
        font-size: 1rem;
        transition: opacity 0.2s;
    }
    
    div.stButton > button[kind="primary"]:hover {
        opacity: 0.9;
        border: none;
    }
    
    /* Footer */
    .app-footer {
        text-align: center;
        margin-top: 60px;
        padding-top: 20px;
        border-top: 1px solid var(--border-color);
        color: var(--text-muted);
        font-size: 0.8rem;
    }
    </style>
    """

def get_logo_svg() -> str:
    """Returns an inline SVG for the MatchMind AI logo."""
    # A modern minimal icon combining a document/resume shape, a small AI/brain/node concept, and a matching/check concept
    return """
    <svg width="40" height="40" viewBox="0 0 40 40" fill="none" xmlns="http://www.w3.org/2000/svg">
        <rect x="6" y="4" width="24" height="32" rx="3" stroke="url(#paint0_linear)" stroke-width="2"/>
        <path d="M12 12H24" stroke="url(#paint0_linear)" stroke-width="2" stroke-linecap="round"/>
        <path d="M12 18H20" stroke="url(#paint0_linear)" stroke-width="2" stroke-linecap="round"/>
        
        <!-- Neural Node / Network concept -->
        <circle cx="28" cy="26" r="3" fill="#00E5FF"/>
        <circle cx="20" cy="32" r="2" fill="#0066FF"/>
        <circle cx="34" cy="32" r="2" fill="#8B5CF6"/>
        <path d="M28 26L20 32" stroke="#00E5FF" stroke-width="1.5"/>
        <path d="M28 26L34 32" stroke="#00E5FF" stroke-width="1.5"/>
        
        <!-- Check mark overlay -->
        <path d="M25 25L27.5 27.5L32 21" stroke="#00E5FF" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
        
        <defs>
            <linearGradient id="paint0_linear" x1="6" y1="4" x2="30" y2="36" gradientUnits="userSpaceOnUse">
                <stop stop-color="#0066FF"/>
                <stop offset="1" stop-color="#00E5FF"/>
            </linearGradient>
        </defs>
    </svg>
    """

def render_logo():
    """Renders the logo and brand name."""
    st.markdown(f"""
        <div class="brand-logo-container">
            {get_logo_svg()}
            <div>
                <div class="brand-text">MATCHMIND <span>AI</span></div>
                <div class="sidebar-subtitle">Resume Intelligence</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_brand_header():
    """Renders the main product hero/header."""
    st.markdown("""
        <div class="hero-container">
            <div class="hero-title">MATCHMIND AI</div>
            <div class="hero-subtitle">Resume Intelligence. Better Job Matches.</div>
            <div style="margin-top: 10px; color: #9CA3AF; font-size: 0.95rem;">
                Analyze your resume against any job description using NLP-powered matching, skill intelligence and explainable recommendations.
            </div>
            <div class="hero-badge">AI-POWERED RESUME ANALYSIS</div>
        </div>
    """, unsafe_allow_html=True)

def render_metric_card(label, value, color, description=""):
    """Renders a single metric card."""
    st.markdown(f"""
        <div class="metric-card">
            <div class="metric-lbl">{label}</div>
            <div class="metric-val" style="color: {color};">{value}</div>
            <div style="font-size: 0.78rem; color: #64748B;">{description}</div>
        </div>
    """, unsafe_allow_html=True)

def render_hero_score(score, label="MATCH SCORE", subtext=""):
    """Renders the prominent match score hero card with a circular progress ring."""
    # Stroke dasharray values for circular progress
    dash_val = f"{score}, 100"
    
    # Choose color based on score
    if score >= 75.0:
        color = "#10B981" # Emerald
    elif score >= 55.0:
        color = "#3B82F6" # Blue
    elif score >= 35.0:
        color = "#F59E0B" # Amber
    else:
        color = "#EF4444" # Red

    st.markdown(f"""
        <div class="hero-score-container">
            <svg viewBox="0 0 36 36" class="circular-chart">
                <path class="circle-bg"
                    d="M18 2.0845
                    a 15.9155 15.9155 0 0 1 0 31.831
                    a 15.9155 15.9155 0 0 1 0 -31.831"
                />
                <path class="circle"
                    stroke="{color}"
                    stroke-dasharray="{dash_val}"
                    d="M18 2.0845
                    a 15.9155 15.9155 0 0 1 0 31.831
                    a 15.9155 15.9155 0 0 1 0 -31.831"
                />
                <text x="18" y="20.35" class="percentage">{score}%</text>
            </svg>
            <div class="hero-score-details">
                <div class="hero-score-lbl">{label}</div>
                <div class="hero-score-sub">{subtext}</div>
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_skill_badge(skill, type="match"):
    """Returns HTML for a skill badge."""
    icon = ""
    if type == "match":
        icon = """<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><polyline points="20 6 9 17 4 12"></polyline></svg>"""
    elif type == "missing":
        icon = """<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>"""
    elif type == "extra":
        icon = """<svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>"""
    
    return f'<span class="skill-badge skill-{type}">{icon} {skill}</span>'

def render_section_header(title):
    """Renders a section header with standard styling."""
    st.markdown(f"""
        <div style="margin: 30px 0 15px 0; padding-bottom: 10px; border-bottom: 1px solid rgba(255,255,255,0.1);">
            <h3 style="margin: 0; color: white; font-weight: 600; font-size: 1.3rem;">{title}</h3>
        </div>
    """, unsafe_allow_html=True)

def render_empty_state():
    """Renders the polished empty state."""
    st.markdown("""
        <div class="empty-state">
            <div class="empty-state-icon">
                <svg width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">
                    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                    <polyline points="14 2 14 8 20 8"></polyline>
                    <line x1="16" y1="13" x2="8" y2="13"></line>
                    <line x1="16" y1="17" x2="8" y2="17"></line>
                    <polyline points="10 9 9 9 8 9"></polyline>
                </svg>
            </div>
            <div class="empty-state-title">Ready to analyze your resume?</div>
            <div class="empty-state-desc">
                Upload your resume and paste a target job description to generate your personalized match insights.
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_recommendation_card(title, detail, rec_type="TIP"):
    """Renders a single actionable recommendation."""
    st.markdown(f"""
        <div class="rec-card">
            <div class="rec-title">
                {title} <span class="rec-type">{rec_type}</span>
            </div>
            <div style="font-size: 0.95rem; color: var(--text-muted); line-height: 1.5;">
                {detail}
            </div>
        </div>
    """, unsafe_allow_html=True)

def render_footer():
    """Renders the subtle footer."""
    st.markdown("""
        <div class="app-footer">
            <div style="font-weight: 600; margin-bottom: 4px; color: #F3F4F6;">MATCHMIND AI</div>
            <div style="margin-bottom: 8px;">Resume Intelligence. Better Job Matches.</div>
            <div>Built with Python • Scikit-learn • NLP • Streamlit</div>
        </div>
    """, unsafe_allow_html=True)
