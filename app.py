import streamlit as st
from urllib.parse import quote
from pathlib import Path

# Configure the application once, in the entrypoint.
st.set_page_config(
    page_title="Mahakal Salutary Consultancy Hub",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="collapsed",
)

def render_home():
    BUSINESS_NAME = "MAHAKAL SALUTARY"
    SUBTITLE = "CONSULTANCY HUB"
    PHONE_DISPLAY = "+91 77769 26925 / +91 77769 13335"
    PHONE_DIGITS = "917776926925"
    PHONE_DIGITS_2 = "917776913335"
    ADDRESS = "31 A, Gurudatta Colony, Narendra Nagar, Nagpur, Maharashtra"
    CONTACT_PERSON = "Monika Barange"
    LOGO_PATH = Path(__file__).parent / "logo.jpeg"

    domains = [
        {
            "number": "01",
            "title": "Skill Development",
            "tag": "PAN INDIA",
            "description": (
                "Build practical skills and take the next step in your professional journey. "
                "Our skill-development offering is intended for learners and working individuals."
            ),
            "cta": "Enquire about skill development",
            "message": "Hello, I would like to know more about Skill Development programmes.",
        },
        {
            "number": "02",
            "title": "Real Estate",
            "tag": "NAGPUR, MAHARASHTRA",
            "description": (
                "Explore assistance for property rent, sale and purchase in Nagpur. "
                "Property-related enquiries are welcome from all age groups."
            ),
            "audience": "Rent · Sale · Purchase",
            "cta": "Enquire about a property",
            "message": "Hello, I have a real-estate enquiry regarding rent, sale or purchase in Nagpur.",
        },
        {
            "number": "03",
            "title": "Admission Counselling",
            "tag": "COLLEGE & COURSE GUIDANCE",
            "description": (
                "Get guidance while exploring colleges and courses. The service is intended "
                "for students considering their higher-education options."
            ),
            "cta": "Enquire about admissions",
            "message": "Hello, I would like information about college and course admission guidance.",
        },
    ]

    # The entire site uses the two colours taken from the logo: royal blue and gold.
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

        :root {
            --brand-blue: #10158B;
            --brand-gold: #C6A15B;
            --paper: #FAF9F6;
            --white: #FFFFFF;
            --ink: #252B45;
            --muted: #666B7D;
            --line: #E8E3D8;
            --gold-tint: #F5F0E5;
        }

        .stApp {
            background: var(--paper);
            color: var(--ink);
            font-family: 'DM Sans', sans-serif;
        }

        .block-container {
            max-width: 1180px;
            padding-top: 1.5rem;
            padding-bottom: 2rem;
        }

        #MainMenu, footer, header {visibility: hidden;}

        .brand {
            display: flex;
            align-items: center;
            justify-content: center;
            gap: clamp(1rem, 3vw, 2.2rem);
            padding: 1.2rem 1.4rem;
            margin-bottom: 2.1rem;
            background: var(--white);
            border: 1px solid var(--line);
            border-top: 4px solid var(--brand-blue);
            border-bottom: 2px solid var(--brand-gold);
            border-radius: 14px;
            box-shadow: 0 10px 28px rgba(16, 21, 139, .07);
        }

        .brand-logo {
            width: clamp(88px, 12vw, 142px);
            height: clamp(88px, 12vw, 142px);
            object-fit: contain;
            flex: 0 0 auto;
            border-radius: 50%;
        }

        .brand-copy {text-align: left;}

        .brand-name {
            font-family: 'Playfair Display', serif;
            color: var(--brand-blue);
            font-size: clamp(1.65rem, 4.3vw, 3.2rem);
            letter-spacing: .025em;
            line-height: 1.12;
            font-weight: 700;
            margin: 0;
        }

        .brand-sub {
            color: var(--brand-gold);
            letter-spacing: .32em;
            font-size: clamp(.72rem, 1.5vw, .92rem);
            margin-top: .45rem;
            font-weight: 700;
        }

        .brand-rule {
            color: var(--brand-gold);
            font-size: 1rem;
            margin: .45rem 0 .35rem;
        }

        .brand-services {
            color: var(--brand-blue);
            font-size: .9rem;
            font-weight: 600;
        }

        .eyebrow {
            color: var(--brand-gold);
            font-weight: 700;
            letter-spacing: .18em;
            text-transform: uppercase;
            font-size: .72rem;
            text-align: center;
            margin-bottom: .55rem;
        }

        .hero-title {
            font-family: 'Playfair Display', serif;
            color: var(--brand-blue);
            text-align: center;
            font-size: clamp(2rem, 4vw, 3rem);
            line-height: 1.15;
            margin: 0 auto .7rem;
            max-width: 800px;
        }

        .hero-copy {
            color: var(--muted);
            text-align: center;
            max-width: 690px;
            margin: 0 auto 1.8rem;
            font-size: 1.02rem;
            line-height: 1.7;
        }

        .section-label {
            color: var(--brand-blue);
            font-family: 'Playfair Display', serif;
            font-size: 1.55rem;
            font-weight: 600;
            margin: 1.4rem 0 .35rem;
        }

        .section-note {
            color: var(--muted);
            margin-bottom: 1.1rem;
            font-size: .93rem;
        }

        .domain-card {
            height: 100%;
            min-height: 300px;
            padding: 1.55rem 1.45rem 1.35rem;
            background: var(--white);
            border: 1px solid var(--line);
            border-top: 3px solid var(--brand-gold);
            border-radius: 13px;
            box-shadow: 0 9px 26px rgba(16, 21, 139, .055);
            transition: transform .2s ease, box-shadow .2s ease;
        }

        .domain-card:hover {
            transform: translateY(-4px);
            box-shadow: 0 15px 32px rgba(16, 21, 139, .11);
            border-color: var(--brand-gold);
        }

        .card-number {
            color: var(--brand-gold);
            font-size: .78rem;
            letter-spacing: .15em;
            font-weight: 700;
        }

        .card-tag {
            display: inline-block;
            margin: .8rem 0 .55rem;
            padding: .28rem .58rem;
            border-radius: 30px;
            background: var(--gold-tint);
            color: var(--brand-blue);
            font-size: .65rem;
            font-weight: 700;
            letter-spacing: .09em;
        }

        .card-title {
            font-family: 'Playfair Display', serif;
            color: var(--brand-blue);
            font-size: 1.48rem;
            line-height: 1.2;
            margin: .1rem 0 .7rem;
        }

        .card-description {
            color: var(--muted);
            font-size: .91rem;
            line-height: 1.65;
            min-height: 88px;
        }

        .card-audience {
            color: var(--brand-blue);
            font-size: .82rem;
            font-weight: 700;
            border-top: 1px solid var(--line);
            padding-top: .8rem;
            margin-top: .8rem;
        }

        .contact-panel {
            background: var(--brand-blue);
            color: var(--white);
            padding: 1.55rem 1.7rem;
            border-bottom: 4px solid var(--brand-gold);
            border-radius: 14px;
            margin-top: 2.3rem;
        }

        .contact-heading {
            color: var(--white);
            font-family: 'Playfair Display', serif;
            font-size: 1.55rem;
            margin-bottom: .35rem;
        }

        .contact-copy {
            color: var(--white);
            opacity: .88;
            font-size: .9rem;
            line-height: 1.6;
        }

        .contact-item {
            color: var(--white);
            font-size: .9rem;
            line-height: 1.8;
        }

        .enquiry-button {
            display: block;
            width: 100%;
            box-sizing: border-box;
            text-align: center;
            margin-top: .75rem;
            border-radius: 8px;
            border: 1px solid var(--brand-gold);
            background: var(--white);
            color: var(--brand-blue) !important;
            font-weight: 700;
            padding: .68rem .7rem;
            text-decoration: none !important;
            transition: all .2s ease;
            font-size: .9rem;
        }

        .enquiry-button:hover {
            background: var(--brand-gold);
            color: var(--brand-blue) !important;
            border-color: var(--brand-gold);
        }

        .footer {
            border-top: 1px solid var(--line);
            margin-top: 2rem;
            padding: 1.2rem .2rem .3rem;
            color: var(--muted);
            font-size: .78rem;
            text-align: center;
        }

        @media (max-width: 700px) {
            .block-container {padding-top: .8rem;}
            .brand {
                flex-direction: column;
                text-align: center;
                padding: 1rem .7rem;
                gap: .7rem;
            }
            .brand-copy {text-align: center;}
            .brand-sub {letter-spacing: .2em;}
            .brand-services {font-size: .78rem; line-height: 1.6;}
            .domain-card {min-height: unset;}
            .card-description {min-height: unset;}
        }
        /* Skill Development button styling */
        div[data-testid="stPageLink"] a {
            background-color: #10158B !important;
            color: #FFFFFF !important;
            border: 1px solid #C6A15B !important;
            border-radius: 8px !important;
            font-weight: 600 !important;
        }

        div[data-testid="stPageLink"] a:hover {
            background-color: #C6A15B !important;
            color: #10158B !important;
            border-color: #10158B !important;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    # Brand header with the supplied logo.
    logo_html = ""
    if LOGO_PATH.exists():
        import base64
        logo_b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("utf-8")
        logo_html = (
            f'<img class="brand-logo" src="data:image/jpeg;base64,{logo_b64}" '
            f'alt="{BUSINESS_NAME} logo">'
        )
    else:
        st.warning("Logo not found. Place the supplied image in this folder and name it logo.jpeg.")

    st.markdown(
        f"""
        <div class="brand">
            {logo_html}
            <div class="brand-copy">
                <div class="brand-name">{BUSINESS_NAME}</div>
                <div class="brand-sub">{SUBTITLE}</div>
                <div class="brand-rule">✦ &nbsp; ॐ &nbsp; ✦</div>
                <div class="brand-services">
                    Skill Development &nbsp;|&nbsp; Real Estate &nbsp;|&nbsp; Admission Counselling
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        '<div class="eyebrow">A single point of contact for three services</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="hero-title">Guidance for your next step.</div>',
        unsafe_allow_html=True,
    )
    st.markdown(
        '<div class="hero-copy">Mahakal Salutary Consultancy Hub brings together skill development, '
        'real-estate assistance and college admission guidance. Choose a service below to get in touch.</div>',
        unsafe_allow_html=True,
    )

    st.markdown('<div class="section-label">Explore our services</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-note">Select the area you need help with. Our team will connect with you directly.</div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(3, gap="large")
    for col, item in zip(cols, domains):
        with col:
            audience_html = (
                f'<div class="card-audience">{item["audience"]}</div>'
                if item.get("audience")
                else ""
            )

            st.markdown(
                f"""
                <div class="domain-card">
                    <div class="card-number">{item['number']} &nbsp; / &nbsp; SERVICE</div>
                    <div class="card-tag">{item['tag']}</div>
                    <div class="card-title">{item['title']}</div>
                    <div class="card-description">{item['description']}</div>
                    {audience_html}
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Show one action button for each service card.
            if item["title"] == "Skill Development":
                st.page_link(
                    skill_page,
                    label=item["cta"],
                    use_container_width=True,
                )
            else:
                wa_url = (
                    f"https://wa.me/{PHONE_DIGITS}"
                    f"?text={quote(item['message'])}"
                )
                st.link_button(
                    item["cta"],
                    wa_url,
                    use_container_width=True,
                )

    st.markdown(
        f"""
        <div class="contact-panel">
            <div class="contact-heading">Let's connect</div>
            <div class="contact-copy">Have a question or want to discuss your requirement? Reach out to us.</div>
            <div class="contact-item" style="margin-top:.75rem;">
                <strong>Contact person:</strong> {CONTACT_PERSON}<br>
                <strong>Phone / WhatsApp:</strong> {PHONE_DISPLAY}<br>
                <strong>Address:</strong> {ADDRESS}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    left, right = st.columns([1, 1])
    with left:
        st.markdown(f"**Contact: {CONTACT_PERSON}**")
        st.markdown("**Call / WhatsApp**")
        st.markdown(f"[{PHONE_DISPLAY}](tel:+{PHONE_DIGITS})")
    with right:
        st.markdown("**Find us**")
        map_query = quote(ADDRESS)
        st.markdown(
            f"[Open address in Google Maps](https://www.google.com/maps/search/?api=1&query={map_query})"
        )

    st.markdown(
        f'<div class="footer">© 2026 {BUSINESS_NAME.title()} {SUBTITLE.title()}. All rights reserved.<br>'
        'Skill Development · Real Estate · Admission Counselling</div>',
        unsafe_allow_html=True,
    )

# Explicitly register every page. This avoids Streamlit failing to resolve
# page_link paths through automatic pages/ discovery on deployment.
home_page = st.Page(render_home, title="Home", icon="🏠", default=True)
skill_page = st.Page(
    "pages/1_Skill_Development.py",
    title="Skill Development",
    icon="📚",
)
real_estate_page = st.Page(
    "pages/2_Real_Estate.py",
    title="Real Estate",
    icon="🏠",
)
admission_page = st.Page(
    "pages/3_Admission_Counselling.py",
    title="Admission Counselling",
    icon="🎓",
)

navigation = st.navigation(
    [home_page, skill_page, real_estate_page, admission_page]
)
navigation.run()
