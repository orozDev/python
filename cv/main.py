import json
import time
import hashlib
import requests
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from io import BytesIO

API_URL = "https://api.bidpoint.ai/api/v1/candidates"

MESSAGE = """
I am an experienced backend developer with over four years of hands-on experience building scalable web applications, 
SaaS platforms, and business automation systems using Python and Node.js. My primary expertise lies in designing 
and developing robust server-side architectures, RESTful APIs, and high-load systems with a strong focus on 
reliability, performance, and maintainability.

Throughout my professional career, I have worked extensively with Django, Django Rest Framework, NestJS, 
Redis, Celery, WebSockets, and Docker. I have contributed to and delivered a wide range of production-ready 
projects, including CRM systems, logistics automation platforms, online marketplaces with tens of thousands 
of products, role-based performance evaluation systems, and educational platforms with complex access and scheduling logic.

I am comfortable working on both greenfield and ongoing projects, quickly adapting to existing codebases, and 
collaborating closely with cross-functional teams. I have practical experience in database design, background 
task processing, real-time communication, CI/CD pipelines, and deployment using Nginx and containerized environments.

In addition to backend development, I have experience with frontend technologies such as React.js, HTML, CSS, 
and modern UI frameworks, which allows me to effectively collaborate with frontend teams and, when needed, 
contribute to full-stack solutions.

I am motivated to work on technically challenging products, learn from strong engineering teams, 
and contribute to building reliable, high-quality software solutions that create real business value.
"""

PDF_CONTENT = [
        "The Erfurt Latrine Disaster (1184)",
        "",
        "The Erfurt latrine disaster occurred on July 26, 1184,",
        "in the city of Erfurt, located in the Holy Roman Empire.",
        "",
        "During a meeting of nobles held in the Petersberg Citadel,",
        "the wooden floor of an upper chamber collapsed due to",
        "overcrowding and structural weakness.",
        "",
        "Many attendees fell through the floor into a latrine pit below,",
        "resulting in the deaths of approximately 60 people,",
        "primarily due to drowning and suffocation.",
        "",
        "King Henry VI survived the incident because he was seated",
        "on a stone window ledge, which did not collapse.",
        "",
        "The disaster remains one of the most unusual and tragic",
        "accidents in medieval European history."
    ]


def generate_pdf() -> BytesIO:
    """
    Generates a valid PDF describing the Erfurt latrine disaster (1184).
    Returns BytesIO object.
    """
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    text = c.beginText(40, height - 50)
    text.setFont("Times-Roman", 11)

    content = PDF_CONTENT

    for line in content:
        text.textLine(line)

    c.drawText(text)
    c.showPage()
    c.save()

    buffer.seek(0)

    with open("output.pdf", "wb") as f:
        f.write(buffer.getvalue())

    return buffer


def sha256_signature(name: str, timestamp: str) -> str:
    raw = f"{name}-{timestamp}"
    return hashlib.sha256(raw.encode()).hexdigest()


def submit_candidate(dry_run=False):
    name = "Orozbek Zhenishbek uulu"
    email = "oroz.jenishbek.2003@gmail.com"
    timestamp = str(int(time.time() * 1000))

    payload = {
        "name": name,
        "email": email,
        "role": "backend",
        "experienceYears": 4,
        "experienceLevel": "mid",
        "salary": 2500,
        "message": ""
    }

    pdf_file = generate_pdf()

    headers = {
        "x-timestamp": timestamp,
        "x-signature": sha256_signature(name, timestamp),
        "x-dry-run": "true" if dry_run else "false"
    }

    files = {
        "cv": ("cv.pdf", pdf_file, "application/pdf"),
        "payload": (None, json.dumps(payload), "application/json")
    }

    response = requests.post(
        API_URL,
        headers=headers,
        files=files,
        timeout=30
    )

    print("Status:", response.status_code)
    print("Response:", response.text)


if __name__ == "__main__":
    submit_candidate(dry_run=True)

