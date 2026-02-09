import streamlit as st

st.set_page_config(
    page_title="Mohamed Iyed Tahri | Portfolio",
    page_icon="🧩",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Global styles for a clean, mobile-friendly look
st.markdown(
    """
    <style>
    :root {
        --brand: #0b3d91;
        --accent: #f4b400;
        --text: #111827;
        --muted: #6b7280;
        --bg: #f9fafb;
        --card: #ffffff;
        --border: #e5e7eb;
    }

    .main {
        background: radial-gradient(circle at top left, #eef2ff 0%, #f9fafb 45%, #f3f4f6 100%);
        color: var(--text);
    }

    .hero {
        padding: 1.4rem 1.6rem;
        background: linear-gradient(135deg, #ffffff 0%, #f1f5ff 100%);
        border: 1px solid var(--border);
        border-radius: 16px;
        box-shadow: 0 10px 30px rgba(15, 23, 42, 0.08);
    }

    .hero h1 {
        font-size: 2.1rem;
        margin: 0 0 0.3rem 0;
        color: var(--brand);
    }

    .hero p {
        margin: 0.2rem 0 0.6rem 0;
        color: var(--muted);
        font-size: 1rem;
    }

    .badge {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        background: rgba(11, 61, 145, 0.08);
        color: var(--brand);
        border-radius: 999px;
        font-size: 0.8rem;
        margin-right: 0.4rem;
    }

    .section-title {
        margin: 2rem 0 0.6rem 0;
        font-size: 1.4rem;
        color: var(--text);
    }

    .card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 14px;
        padding: 1rem 1.2rem;
        margin-bottom: 0.8rem;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.05);
    }

    .card h3 {
        margin: 0 0 0.4rem 0;
        font-size: 1.05rem;
        color: var(--brand);
    }

    .card p {
        margin: 0;
        color: var(--muted);
        line-height: 1.5;
    }

    .footer {
        margin-top: 2.2rem;
        padding: 1rem 0 0.2rem 0;
        color: var(--muted);
        font-size: 0.85rem;
        text-align: center;
    }

    @media (max-width: 600px) {
        .hero h1 {
            font-size: 1.7rem;
        }

        .hero {
            padding: 1.1rem 1.2rem;
        }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="hero">
        <span class="badge">Portfolio</span>
        <span class="badge">Privacy Policy</span>
        <h1>Mohamed Iyed Tahri</h1>
        <p>Data analyst and automation builder focused on practical, high-impact tools.</p>
        <p>Based in Tunisia • Open to collaboration</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div class='section-title'>About Me</div>", unsafe_allow_html=True)
st.markdown(
    """
    <div class="card">
        <p>
            I build data-driven solutions and automation workflows that help teams move faster
            and make smarter decisions. I enjoy combining analytics, LLMs, and product thinking
            to deliver clear, useful outcomes.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown("<div class='section-title'>Projects</div>", unsafe_allow_html=True)
projects = [
    (
        "Data Analysis on X",
        "Exploratory and insight-driven analysis to understand trends, engagement, and growth drivers.",
    ),
    (
        "LLM + RAG Automation Tool",
        "An automation toolkit that augments workflows with retrieval-augmented generation for fast answers.",
    ),
    (
        "Portfolio Streamlit App",
        "This Streamlit portfolio and privacy policy page, built for clarity and trust.",
    ),
]

for title, description in projects:
    st.markdown(
        f"""
        <div class="card">
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.markdown("<div class='section-title'>Privacy Policy</div>", unsafe_allow_html=True)
st.markdown(
    """
    <div class="card">
        <p>
            This app may read LinkedIn data that you explicitly authorize for personal use.
            Any data accessed is stored locally for my own use and is not shared with third parties.
            No data is sold or transferred. If you have questions, please contact me directly.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="footer">© 2026 Mohamed Iyed Tahri · Portfolio & Privacy Policy</div>
    """,
    unsafe_allow_html=True,
)
