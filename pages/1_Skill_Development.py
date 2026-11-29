import streamlit as st
from config import BUSINESS_NAME
from shared.styles import load_styles
from shared.header import render_header
from shared.footer import render_footer
from shared.contact import render_contact_panel, whatsapp_link

st.set_page_config(page_title="Skill Development | Mahakal Salutary", page_icon="✦", layout="wide")
load_styles()
render_header()

st.markdown('<div class="eyebrow">Domain 01</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Skill Development</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-copy">Build practical skills and take the next step in your professional journey. '
    'This section will contain programme details, training options and learner enquiries.</div>',
    unsafe_allow_html=True,
)

st.markdown("### Explore skill development")
st.info("Programme listings and detailed course information will be added here.")
st.markdown("#### Send an enquiry")
message = "Hello, I would like to know more about Skill Development programmes."
st.link_button("Enquire on WhatsApp", whatsapp_link(message), use_container_width=True)

render_contact_panel()
render_footer()
