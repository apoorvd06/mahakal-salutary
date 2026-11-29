import streamlit as st
from shared.styles import load_styles
from shared.header import render_header
from shared.footer import render_footer
from shared.contact import render_contact_panel, whatsapp_link

st.set_page_config(page_title="Admission Counselling | Mahakal Salutary", page_icon="✦", layout="wide")
load_styles()
render_header()

st.markdown('<div class="eyebrow">Domain 03</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Admission Counselling</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-copy">Get guidance while exploring colleges and courses. '
    'This section will provide college information, course details and counselling enquiries.</div>',
    unsafe_allow_html=True,
)

st.markdown("### Admission guidance")
st.info("College directory, course information and counselling registration will be added here.")
st.markdown("#### Request counselling information")
message = "Hello, I would like information about college and course admission guidance."
st.link_button("Enquire on WhatsApp", whatsapp_link(message), use_container_width=True)

render_contact_panel()
render_footer()
