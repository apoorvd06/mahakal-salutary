import streamlit as st
from shared.styles import load_styles
from shared.header import render_header
from shared.footer import render_footer
from shared.contact import render_contact_panel, whatsapp_link

st.set_page_config(page_title="Real Estate | Mahakal Salutary", page_icon="✦", layout="wide")
load_styles()
render_header()

st.markdown('<div class="eyebrow">Domain 02 · Nagpur, Maharashtra</div>', unsafe_allow_html=True)
st.markdown('<div class="hero-title">Real Estate</div>', unsafe_allow_html=True)
st.markdown(
    '<div class="hero-copy">Explore assistance for property rent, sale and purchase in Nagpur. '
    'Property listings and owner-submission features will be developed in this section.</div>',
    unsafe_allow_html=True,
)

st.markdown("### Property services")
col1, col2, col3 = st.columns(3)
for col, title, desc in [
    (col1, "Properties for Sale", "Browse properties available for purchase."),
    (col2, "Properties for Rent", "Explore rental property opportunities."),
    (col3, "List Your Property", "Property owners can enquire about listing a property."),
]:
    with col:
        st.markdown(
            f'<div class="domain-card"><div class="card-title">{title}</div>'
            f'<div class="card-description">{desc}</div></div>',
            unsafe_allow_html=True,
        )

st.markdown("#### Property enquiry")
message = "Hello, I have a real-estate enquiry regarding rent, sale or purchase in Nagpur."
st.link_button("Enquire on WhatsApp", whatsapp_link(message), use_container_width=True)

render_contact_panel()
render_footer()
