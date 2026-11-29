from urllib.parse import quote
import streamlit as st
from config import (
    CONTACT_PERSON, PHONE_DISPLAY, PHONE_DIGITS, PHONE_DIGITS_2, ADDRESS
)

def whatsapp_link(message, phone=PHONE_DIGITS):
    return f"https://wa.me/{phone}?text={quote(message)}"

def render_contact_panel():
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

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"**Contact: {CONTACT_PERSON}**")
        st.markdown("**Call / WhatsApp**")
        st.markdown(f"[{PHONE_DISPLAY}](tel:+{PHONE_DIGITS})")
    with col2:
        from urllib.parse import quote
        map_query = quote(ADDRESS)
        st.markdown("**Find us**")
        st.markdown(
            f"[Open address in Google Maps](https://www.google.com/maps/search/?api=1&query={map_query})"
        )
