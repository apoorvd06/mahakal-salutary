import base64
import streamlit as st
from config import BUSINESS_NAME, SUBTITLE, LOGO_PATH

def render_header():
    logo_html = ""
    if LOGO_PATH.exists():
        logo_b64 = base64.b64encode(LOGO_PATH.read_bytes()).decode("utf-8")
        logo_html = (
            f'<img class="brand-logo" src="data:image/jpeg;base64,{logo_b64}" '
            f'alt="{BUSINESS_NAME} logo">'
        )
    else:
        st.info("Add the logo image at assets/logo.jpeg to display your brand logo.")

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
