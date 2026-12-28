#!/usr/bin/env python3
"""Generate jaleed-resume.pdf aligned with night-bench portfolio copy."""

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import ListFlowable, ListItem, Paragraph, SimpleDocTemplate, Spacer

OUT = Path(__file__).resolve().parent.parent / "jaleed-resume.pdf"


def build() -> None:
    doc = SimpleDocTemplate(
        str(OUT),
        pagesize=letter,
        leftMargin=0.72 * inch,
        rightMargin=0.72 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch,
        title="Jaleed Ahmad — Résumé",
        author="Jaleed Ahmad",
    )
    styles = getSampleStyleSheet()
    name = ParagraphStyle(
        "Name",
        parent=styles["Heading1"],
        fontName="Helvetica-Bold",
        fontSize=22,
        textColor=colors.HexColor("#1a1208"),
        spaceAfter=4,
    )
    subtitle = ParagraphStyle(
        "Subtitle",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=11,
        textColor=colors.HexColor("#4a4034"),
        spaceAfter=6,
    )
    contact = ParagraphStyle(
        "Contact",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=9,
        textColor=colors.HexColor("#4a4034"),
        spaceAfter=14,
    )
    section = ParagraphStyle(
        "Section",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=11,
        textColor=colors.HexColor("#8a5a18"),
        spaceBefore=10,
        spaceAfter=6,
        borderPadding=0,
    )
    body = ParagraphStyle(
        "Body",
        parent=styles["Normal"],
        fontName="Helvetica",
        fontSize=10,
        leading=13,
        textColor=colors.HexColor("#222018"),
        spaceAfter=6,
    )
    role = ParagraphStyle(
        "Role",
        parent=body,
        fontName="Helvetica-Bold",
        spaceAfter=2,
    )
    meta = ParagraphStyle(
        "Meta",
        parent=body,
        fontSize=9,
        textColor=colors.HexColor("#5c5348"),
        spaceAfter=4,
    )
    bullet = ParagraphStyle(
        "Bullet",
        parent=body,
        leftIndent=12,
        bulletIndent=0,
        spaceAfter=3,
    )

    story = [
        Paragraph("Jaleed Ahmad", name),
        Paragraph("AI/ML Engineer · Electrical Engineering", subtitle),
        Paragraph(
            "Faisalabad, Pakistan · +92 321 1600345 · "
            "<link href='mailto:jaleedahmad12@gmail.com'>jaleedahmad12@gmail.com</link> · "
            "<link href='https://linkedin.com/in/jaleed-ahmad'>LinkedIn</link> · "
            "<link href='https://github.com/JaleedAhmad'>GitHub</link> · "
            "<link href='https://jaleedahmad.github.io/'>Portfolio</link>",
            contact,
        ),
        Paragraph("Summary", section),
        Paragraph(
            "I build systems that have to survive real tools, real data, and a deploy path with no second take. "
            "Work spans agent security tooling, vision checks, sensor-backed apps, and Linux/Docker deploy paths.",
            body,
        ),
        Paragraph("Experience", section),
        Paragraph("Junior Automation Engineer · FlowVeo · Faisalabad", role),
        Paragraph("July 2026 – Present", meta),
        Paragraph(
            "API-connected workflows with Make.com, webhooks, Airtable, routing, and payload cleanup.",
            body,
        ),
        Paragraph("Trainee AI/ML &amp; DevOps Engineer · T8 Launchpad (NASTP Delta) · Lahore", role),
        Paragraph("February 2026 – Present", meta),
        Paragraph(
            "RAG pipelines, Linux and Docker environments, AWS ECS Fargate, GitHub Actions, and Jenkins.",
            body,
        ),
        Paragraph("NLP Intern · Elevvo · Remote", role),
        Paragraph("September 2025 – October 2025", meta),
        Paragraph(
            "Six NLP projects across classification, retrieval-style QA, topic modelling, and summarisation.",
            body,
        ),
        Paragraph("IoT Intern · Kun Techs · Faisalabad", role),
        Paragraph("July 2024 – October 2025", meta),
        Paragraph("ESP32 sensor integration, Wi-Fi telemetry, and monitoring interfaces.", body),
        Paragraph("Selected case files", section),
        Paragraph("<b>AgentBreak</b> — Finding: untrusted inbox text can reach send paths in a sample email agent.", body),
        Paragraph("<b>Sentinel</b> — Finding: recorded tool-chain <i>read_file → send_email</i>, judge severity 4.", body),
        Paragraph(
            "<b>Neural Forensics</b> — Finding: completed scan marks neural-generated imagery with forensic hits on frame.",
            body,
        ),
        Paragraph(
            "<b>AI Study Notes Agent</b> — Finding: loaded document → answers, export, and podcast in one session.",
            body,
        ),
        Paragraph("Skills", section),
        ListFlowable(
            [
                ListItem(Paragraph("Vision &amp; learning: Python, PyTorch, OpenCV, TensorFlow, segmentation", bullet)),
                ListItem(Paragraph("Agents &amp; retrieval: LangChain, LangGraph, Gemini, RAG, ChromaDB, MCP", bullet)),
                ListItem(Paragraph("Machines &amp; deploys: Linux, Docker, GitHub Actions, AWS ECS, Cloud Run", bullet)),
                ListItem(Paragraph("Sensors &amp; software: Raspberry Pi, ESP32, FastAPI, Flask, Streamlit, React", bullet)),
            ],
            bulletType="bullet",
            start="",
        ),
        Spacer(1, 6),
        Paragraph("Education", section),
        Paragraph("BS Electrical Engineering, Namal University, Mianwali", body),
        Paragraph("Final-year project: ASL recognition with MPU6050 sensors and deep learning.", body),
        Paragraph("Credentials", section),
        Paragraph(
            "Oracle Cloud Infrastructure AI Foundations Associate (2025); "
            "Google Cloud — Engineer AI Agents with ADK; Develop GenAI Apps with Gemini and Streamlit (2026). "
            "<link href='https://www.credly.com/users/jaleed-ahmad/skills'>Full list on Credly</link>.",
            body,
        ),
    ]
    doc.build(story)


if __name__ == "__main__":
    build()
    print(f"Wrote {OUT}")