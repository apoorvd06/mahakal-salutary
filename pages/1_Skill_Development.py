import streamlit as st
import pandas as pd
from pathlib import Path
from urllib.parse import quote

from shared.styles import load_styles
from shared.header import render_header
from shared.footer import render_footer
from shared.contact import render_contact_panel
from config import PHONE_DIGITS

# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Skill Development | Mahakal Salutary",
    page_icon="✦",
    layout="wide"
)

load_styles()
render_header()

# --------------------------------------------------
# LOAD COURSE DATA
# --------------------------------------------------

COURSE_FILE = (
    Path(__file__).resolve().parent.parent
    / "data"
    / "courses.csv"
)

if not COURSE_FILE.exists():
    st.error("Course database not found. Please add data/courses.csv.")
    st.stop()

df = pd.read_csv(COURSE_FILE)

df["languages"] = df["languages"].fillna("")
df["featured"] = df["featured"].fillna("No")

# --------------------------------------------------
# PAGE INTRODUCTION
# --------------------------------------------------

st.markdown(
    '<div class="eyebrow">LEARN · DEVELOP · GROW</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-title">Skill Development</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-copy">'
    'Explore courses across different domains and languages. '
    'Find the right learning opportunity and contact us for course details.'
    '</div>',
    unsafe_allow_html=True
)

# --------------------------------------------------
# WHATSAPP LINK
# --------------------------------------------------

def course_whatsapp_link(course_name):

    message = (
        f"Hello Monika, I am interested in the course: "
        f"{course_name}. Please share the details."
    )

    return f"https://wa.me/{PHONE_DIGITS}?text={quote(message)}"


# --------------------------------------------------
# COURSE CARD
# --------------------------------------------------

def display_course(course):

    st.markdown(
        f"""
        <div style="
            background:#FFFFFF;
            border:1px solid #E8E3D8;
            border-top:3px solid #C6A15B;
            border-radius:12px;
            padding:20px;
            min-height:190px;
            margin-bottom:8px;
        ">

            <div style="
                color:#C6A15B;
                font-size:12px;
                font-weight:700;
                letter-spacing:1px;
            ">
                {course['domain'].upper()}
            </div>

            <h3 style="
                color:#10158B;
                font-size:19px;
                margin-top:12px;
                margin-bottom:12px;
            ">
                {course['course_name']}
            </h3>

            <p style="color:#666B7D;font-size:14px;">
                Duration: {course['duration']}
            </p>

            <p style="
                color:#10158B;
                font-size:13px;
                font-weight:600;
            ">
                Language: {course['languages']}
            </p>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.link_button(
        "Contact Owner ↗",
        course_whatsapp_link(course["course_name"]),
        use_container_width=True
    )


# --------------------------------------------------
# FEATURED COURSES
# --------------------------------------------------

featured_courses = df[
    df["featured"].astype(str).str.strip().str.lower() == "yes"
]

if not featured_courses.empty:

    st.markdown(
        '<div class="section-label">Featured Courses</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="section-note">'
        'Explore some of our highlighted learning opportunities.'
        '</div>',
        unsafe_allow_html=True
    )

    featured_cols = st.columns(3, gap="large")

    for index, (_, course) in enumerate(
        featured_courses.iterrows()
    ):

        with featured_cols[index % 3]:
            display_course(course)

    st.markdown("---")


# --------------------------------------------------
# DOMAIN FILTER
# --------------------------------------------------

st.markdown(
    '<div class="section-label">Explore by Domain</div>',
    unsafe_allow_html=True
)

domains = [
    "All Domains",
    "AI",
    "Career",
    "Business",
    "Development",
    "Design",
    "Media",
    "Marketing",
    "Finance",
    "Others"
]

selected_domain = st.radio(
    "Select a domain",
    domains,
    horizontal=True,
    label_visibility="collapsed"
)


# --------------------------------------------------
# LANGUAGE FILTER
# --------------------------------------------------

st.markdown(
    '<div class="section-label">Filter by Language</div>',
    unsafe_allow_html=True
)

all_languages = sorted({
    language.strip()
    for languages in df["languages"]
    for language in languages.split(",")
    if language.strip()
})

selected_languages = st.multiselect(
    "Select preferred language",
    all_languages,
    placeholder="Choose one or more languages"
)


# --------------------------------------------------
# APPLY FILTERS
# --------------------------------------------------

filtered_df = df.copy()

if selected_domain != "All Domains":

    filtered_df = filtered_df[
        filtered_df["domain"] == selected_domain
    ]

if selected_languages:

    filtered_df = filtered_df[
        filtered_df["languages"].apply(
            lambda languages: any(
                language.strip() in selected_languages
                for language in languages.split(",")
            )
        )
    ]


# --------------------------------------------------
# DISPLAY AVAILABLE COURSES
# --------------------------------------------------

st.markdown(
    '<div class="section-label">Available Courses</div>',
    unsafe_allow_html=True
)

st.markdown(
    f'<div class="section-note">'
    f'{len(filtered_df)} courses available'
    f'</div>',
    unsafe_allow_html=True
)

if filtered_df.empty:

    st.info(
        "No courses found for the selected filters. "
        "Try changing your domain or language."
    )

else:

    course_cols = st.columns(3, gap="large")

    for index, (_, course) in enumerate(
        filtered_df.iterrows()
    ):

        with course_cols[index % 3]:

            display_course(course)


# --------------------------------------------------
# CONTACT SECTION
# --------------------------------------------------

st.markdown("---")

st.markdown(
    '<div class="hero-title" style="font-size:25px;">'
    'Need Help Choosing a Course?'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="hero-copy">'
    'Contact our team for course information and availability.'
    '</div>',
    unsafe_allow_html=True
)

render_contact_panel()

render_footer()