import streamlit as st
from config import (
    BRAND_BLUE, BRAND_GOLD, PAPER, WHITE, INK, MUTED, LINE, GOLD_TINT
)

def load_styles():
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

        :root {{
            --brand-blue: {BRAND_BLUE};
            --brand-gold: {BRAND_GOLD};
            --paper: {PAPER};
            --white: {WHITE};
            --ink: {INK};
            --muted: {MUTED};
            --line: {LINE};
            --gold-tint: {GOLD_TINT};
        }}

        .stApp {{
            background: var(--paper);
            color: var(--ink);
            font-family: 'DM Sans', sans-serif;
        }}
        .block-container {{max-width: 1180px; padding-top: 1.35rem; padding-bottom: 2rem;}}
        #MainMenu, footer, header {{visibility: hidden;}}

        .brand {{
            display:flex; align-items:center; justify-content:center;
            gap:clamp(1rem, 3vw, 2.2rem); padding:1.2rem 1.4rem;
            margin-bottom:2rem; background:var(--white);
            border:1px solid var(--line); border-top:4px solid var(--brand-blue);
            border-bottom:2px solid var(--brand-gold); border-radius:14px;
            box-shadow:0 10px 28px rgba(16,21,139,.07);
        }}
        .brand-logo {{width:clamp(88px,12vw,142px); height:clamp(88px,12vw,142px);
            object-fit:contain; flex:0 0 auto; border-radius:50%;}}
        .brand-copy {{text-align:left;}}
        .brand-name {{font-family:'Playfair Display',serif; color:var(--brand-blue);
            font-size:clamp(1.65rem,4.3vw,3.2rem); letter-spacing:.025em;
            line-height:1.12; font-weight:700; margin:0;}}
        .brand-sub {{color:var(--brand-gold); letter-spacing:.32em;
            font-size:clamp(.72rem,1.5vw,.92rem); margin-top:.45rem; font-weight:700;}}
        .brand-rule {{color:var(--brand-gold); font-size:1rem; margin:.45rem 0 .35rem;}}
        .brand-services {{color:var(--brand-blue); font-size:.9rem; font-weight:600;}}
        .eyebrow {{color:var(--brand-gold); font-weight:700; letter-spacing:.18em;
            text-transform:uppercase; font-size:.72rem; text-align:center; margin-bottom:.55rem;}}
        .hero-title {{font-family:'Playfair Display',serif; color:var(--brand-blue);
            text-align:center; font-size:clamp(2rem,4vw,3rem); line-height:1.15; margin:0 auto .7rem;}}
        .hero-copy {{color:var(--muted); text-align:center; max-width:720px;
            margin:0 auto 1.8rem; font-size:1rem; line-height:1.7;}}
        .section-label {{color:var(--brand-blue); font-family:'Playfair Display',serif;
            font-size:1.55rem; font-weight:600; margin:1.4rem 0 .35rem;}}
        .section-note {{color:var(--muted); margin-bottom:1.1rem; font-size:.93rem;}}
        .domain-card {{height:100%; min-height:275px; padding:1.5rem 1.4rem;
            background:var(--white); border:1px solid var(--line);
            border-top:3px solid var(--brand-gold); border-radius:13px;
            box-shadow:0 9px 26px rgba(16,21,139,.055);}}
        .card-number {{color:var(--brand-gold); font-size:.78rem; letter-spacing:.15em; font-weight:700;}}
        .card-tag {{display:inline-block; margin:.8rem 0 .55rem; padding:.28rem .58rem;
            border-radius:30px; background:var(--gold-tint); color:var(--brand-blue);
            font-size:.65rem; font-weight:700; letter-spacing:.09em;}}
        .card-title {{font-family:'Playfair Display',serif; color:var(--brand-blue);
            font-size:1.42rem; line-height:1.2; margin:.1rem 0 .7rem;}}
        .card-description {{color:var(--muted); font-size:.91rem; line-height:1.65;}}
        .card-audience {{color:var(--brand-blue); font-size:.82rem; font-weight:700;
            border-top:1px solid var(--line); padding-top:.8rem; margin-top:.8rem;}}
        .contact-panel {{background:var(--brand-blue); color:var(--white);
            padding:1.55rem 1.7rem; border-bottom:4px solid var(--brand-gold);
            border-radius:14px; margin-top:2rem;}}
        .contact-heading {{color:var(--white); font-family:'Playfair Display',serif;
            font-size:1.55rem; margin-bottom:.35rem;}}
        .contact-copy {{color:var(--white); opacity:.9; font-size:.9rem; line-height:1.6;}}
        .contact-item {{color:var(--white); font-size:.9rem; line-height:1.8;}}
        .enquiry-button {{display:block; width:100%; box-sizing:border-box; text-align:center;
            margin-top:.75rem; border-radius:8px; border:1px solid var(--brand-gold);
            background:var(--white); color:var(--brand-blue)!important; font-weight:700;
            padding:.68rem .7rem; text-decoration:none!important; font-size:.9rem;}}
        .enquiry-button:hover {{background:var(--brand-gold); color:var(--brand-blue)!important;}}
        .footer {{border-top:1px solid var(--line); margin-top:2rem; padding:1.2rem .2rem .3rem;
            color:var(--muted); font-size:.78rem; text-align:center;}}
        @media(max-width:700px) {{
            .brand {{flex-direction:column; text-align:center; padding:1rem .7rem; gap:.7rem;}}
            .brand-copy {{text-align:center;}}
            .brand-sub {{letter-spacing:.2em;}}
            .brand-services {{font-size:.78rem; line-height:1.6;}}
            .domain-card {{min-height:unset;}}
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
