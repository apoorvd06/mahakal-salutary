import streamlit as st
import pandas as pd
from pathlib import Path
from urllib.parse import quote

from shared.styles import load_styles
from shared.header import render_header
from shared.footer import render_footer
from shared.contact import render_contact_panel
from config import PHONE_DIGITS

st.set_page_config(
    page_title="Skill Development | Mahakal Salutary",
    page_icon="✦",
    layout="wide",
)

load_styles()
render_header()

# ---------- Load course catalogue ----------
COURSE_FILE = Path(__file__).resolve().parent.parent / "data" / "courses.csv"

if not COURSE_FILE.exists():
    st.error("Course catalogue not found. Please check that data/courses.csv is in the project.")
    st.stop()

df = pd.read_csv(COURSE_FILE)

required_columns = {"course_name", "domain", "duration", "languages", "featured"}
missing_columns = required_columns - set(df.columns)
if missing_columns:
    st.error(f"courses.csv is missing these columns: {', '.join(sorted(missing_columns))}")
    st.stop()

for column in ["course_name", "domain", "duration", "languages", "featured"]:
    df[column] = df[column].fillna("").astype(str).str.strip()

df = df[df["course_name"] != ""].copy()

# ---------- WhatsApp contact ----------
def course_whatsapp_link(course_name):
    message = (
        f"Hello Monika, I am interested in the course: {course_name}. "
        "Please share the course details."
    )
    return f"https://wa.me/{PHONE_DIGITS}?text={quote(message)}"


# ---------- Course card ----------
def display_course(course):
    # Use Streamlit components for the card instead of an indented HTML
    # string. This prevents Markdown from displaying the HTML as a code block.
    with st.container(border=True):
        st.caption(course["domain"].upper())
        st.markdown(
            f"#### {course['course_name']}"
        )
        st.write(f"**Duration:** {course['duration']}")
        st.write(f"**Language:** {course['languages']}")
        st.link_button(
            "Contact Owner ↗",
            course_whatsapp_link(course["course_name"]),
            use_container_width=True,
        )


# ---------- Page introduction ----------
st.markdown(
    '<div class="eyebrow">LEARN · DEVELOP · GROW</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="hero-title">Skill Development</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="hero-copy">'
    'Explore courses across different domains and languages. '
    'Find a course that interests you and contact us for more information.'
    '</div>',
    unsafe_allow_html=True,
)

# ---------- Featured courses ----------
featured_mask = df["featured"].str.casefold().isin(["yes", "true", "1"])
featured_courses = df[featured_mask]

if not featured_courses.empty:
    st.markdown('<div class="section-label">Featured Courses</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-note">A selection of highlighted courses.</div>',
        unsafe_allow_html=True,
    )
    featured_cols = st.columns(3, gap="medium")
    for index, (_, course) in enumerate(featured_courses.iterrows()):
        with featured_cols[index % 3]:
            display_course(course)
    st.divider()

# ---------- Domain filter ----------
st.markdown('<div class="section-label">Explore by Domain</div>', unsafe_allow_html=True)
st.markdown(
    """
    <style>
    div[data-testid="stRadio"] > div[role="radiogroup"] {
        display: flex;
        flex-wrap: wrap;
        gap: 8px;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] label {
        background: #FFFFFF;
        border: 1px solid #D8D4CC;
        border-radius: 999px;
        padding: 7px 15px;
        margin: 0;
        min-height: 36px;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] label:has(input:checked) {
        background: #10158B;
        border-color: #10158B;
        color: #FFFFFF;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] label:has(input:checked) * {
        color: #FFFFFF !important;
    }
    div[data-testid="stRadio"] > div[role="radiogroup"] input {
        display: none;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

domain_options = ["All Domains"] + sorted(df["domain"].dropna().unique().tolist())
selected_domain = st.radio(
    "Choose a domain",
    options=domain_options,
    index=0,
    horizontal=True,
    label_visibility="collapsed",
)

# ---------- Language filter ----------
st.markdown('<div class="section-label">Filter by Language</div>', unsafe_allow_html=True)

all_languages = sorted({
    language.strip()
    for language_list in df["languages"]
    for language in language_list.split(",")
    if language.strip()
})

selected_languages = st.multiselect(
    "Choose one or more languages",
    options=all_languages,
    placeholder="All languages",
    label_visibility="collapsed",
)

# ---------- Apply filters ----------
filtered_df = df.copy()

if selected_domain != "All Domains":
    filtered_df = filtered_df[filtered_df["domain"] == selected_domain]

if selected_languages:
    selected_set = set(selected_languages)
    filtered_df = filtered_df[
        filtered_df["languages"].apply(
            lambda value: bool(
                selected_set.intersection(
                    {language.strip() for language in value.split(",") if language.strip()}
                )
            )
        )
    ]

# ---------- Course results ----------
st.markdown('<div class="section-label">Available Courses</div>', unsafe_allow_html=True)
st.markdown(
    f'<div class="section-note">{len(filtered_df)} courses available</div>',
    unsafe_allow_html=True,
)

if filtered_df.empty:
    st.info("No courses match these filters. Try another domain or language.")
else:
    course_columns = st.columns(3, gap="medium")
    for index, (_, course) in enumerate(filtered_df.iterrows()):
        with course_columns[index % 3]:
            display_course(course)

# ---------- Contact and footer ----------
st.divider()
st.markdown(
    '<div class="hero-title" style="font-size:25px;">Need Help Choosing a Course?</div>',
    unsafe_allow_html=True,
)
st.markdown(
    '<div class="hero-copy">Contact our team for course information and availability.</div>',
    unsafe_allow_html=True,
)

render_contact_panel()
render_footer()
