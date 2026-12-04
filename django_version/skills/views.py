import csv
from pathlib import Path
from urllib.parse import quote

from django.conf import settings
from django.shortcuts import render


def skill_development(request):
    csv_path = Path(settings.BASE_DIR) / "data" / "courses.csv"

    courses = []

    with open(csv_path, "r", encoding="utf-8-sig", newline="") as file:
        reader = csv.DictReader(file)
        courses = list(reader)

    search_query = request.GET.get("search", "").strip().lower()
    selected_domain = request.GET.get("domain", "").strip()
    selected_language = request.GET.get("language", "").strip()

    if search_query:
        courses = [
            course for course in courses
            if search_query in course["course_name"].lower()
        ]

    if selected_domain:
        courses = [
            course for course in courses
            if course["domain"] == selected_domain
        ]

    if selected_language:
        courses = [
            course for course in courses
            if selected_language.lower() in course["languages"].lower()
        ]

    courses.sort(
        key=lambda course: course["featured"].strip().lower() == "yes",
        reverse=True
    )

    domains = sorted({
        course["domain"] for course in courses if course["domain"]
    })

    all_courses = list(csv.DictReader(
        open(csv_path, "r", encoding="utf-8-sig", newline="")
    ))

    languages = sorted({
        language.strip()
        for course in all_courses
        for language in course["languages"].split(",")
        if language.strip()
    })

    for course in courses:
        message = f"I am interested in the course: {course['course_name']}"
        course["whatsapp_url"] = (
            "https://wa.me/917776926925?text=" + quote(message)
        )

    context = {
        "courses": courses,
        "domains": domains,
        "languages": languages,
        "selected_domain": selected_domain,
        "selected_language": selected_language,
        "search_query": search_query,
        "course_count": len(courses),
    }

    return render(request, "skills/skill_development.html", context)