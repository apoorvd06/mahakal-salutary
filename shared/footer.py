import streamlit as st
from config import BUSINESS_NAME, SUBTITLE

def render_footer():
    st.markdown(
        f'<div class="footer">© 2026 {BUSINESS_NAME.title()} {SUBTITLE.title()}. All rights reserved.</div>',
        unsafe_allow_html=True,
    )
