from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas
from reportlab.platypus import Paragraph
from reportlab.lib.utils import ImageReader
from reportlab.lib.enums import TA_LEFT, TA_JUSTIFY
from PIL import Image, ImageOps
import os
from pathlib import Path


OUT_DIR = str(Path(__file__).resolve().parent)
OUTPUT = os.path.join(OUT_DIR, os.environ.get("CV_OUTPUT", "cv-javier-peigneux.pdf"))
PHOTO = os.path.join(OUT_DIR, os.environ.get("CV_PHOTO", "linkedin-photo.jpg"))

PAGE_W, PAGE_H = A4
SIDEBAR_W = 63 * mm
MARGIN = 8 * mm
GREEN = colors.HexColor("#B7E33E")
DARK = colors.HexColor("#1D2124")
TEXT = colors.HexColor("#24282B")
MUTED = colors.HexColor("#60676B")
LIGHT = colors.HexColor("#F4F6F4")

FONT_DIR = os.environ.get("CV_FONT_DIR", os.path.join(OUT_DIR, "assets", "fonts"))
pdfmetrics.registerFont(TTFont("Lato", os.path.join(FONT_DIR, "Lato-Regular.ttf")))
pdfmetrics.registerFont(TTFont("Lato-Bold", os.path.join(FONT_DIR, "Lato-Bold.ttf")))
pdfmetrics.registerFont(TTFont("Lato-Black", os.path.join(FONT_DIR, "Lato-Black.ttf")))
pdfmetrics.registerFontFamily("Lato", normal="Lato", bold="Lato-Bold", italic="Lato", boldItalic="Lato-Bold")


def paragraph(c, text, x, y_top, width, style):
    p = Paragraph(text, style)
    _, h = p.wrap(width, PAGE_H)
    p.drawOn(c, x, y_top - h)
    return y_top - h


def line(c, x, y, width, color=TEXT, thickness=0.8):
    c.setStrokeColor(color)
    c.setLineWidth(thickness)
    c.line(x, y, x + width, y)


def heading(c, text, x, y, width):
    c.setFillColor(TEXT)
    c.setFont("Lato-Bold", 10)
    c.drawString(x, y, text.upper())
    line(c, x, y - 5, width, TEXT, 0.8)
    return y - 14


def sidebar_section(c, title, x, y, width):
    c.setFillColor(colors.white)
    c.setFont("Lato-Bold", 11)
    c.drawString(x, y, title)
    c.setStrokeColor(GREEN)
    c.setLineWidth(1.5)
    c.line(x, y - 6, x + 40, y - 6)
    return y - 21


def linkedin_icon(c, x, y, size=8):
    c.setFillColor(GREEN)
    c.roundRect(x, y, size, size, 1.2, fill=1, stroke=0)
    c.setFillColor(DARK)
    c.setFont("Lato-Bold", size * 0.72)
    c.drawCentredString(x + size / 2, y + size * 0.12, "in")


def mail_icon(c, x, y, size=8):
    c.setStrokeColor(GREEN)
    c.setLineWidth(1)
    c.roundRect(x, y, size, size * 0.75, 1.2, fill=0, stroke=1)
    c.line(x + 1, y + size * 0.67, x + size / 2, y + size * 0.25)
    c.line(x + size / 2, y + size * 0.25, x + size - 1, y + size * 0.67)


def location_icon(c, x, y, size=8):
    c.setStrokeColor(GREEN)
    c.setLineWidth(1)
    c.circle(x + size / 2, y + size * 0.62, size * 0.22, fill=0, stroke=1)
    path = c.beginPath()
    path.moveTo(x + size * 0.28, y + size * 0.48)
    path.lineTo(x + size / 2, y)
    path.lineTo(x + size * 0.72, y + size * 0.48)
    c.drawPath(path, fill=0, stroke=1)


def draw_sidebar(c, page_number):
    c.setFillColor(DARK)
    c.rect(0, 0, SIDEBAR_W, PAGE_H, fill=1, stroke=0)
    x = 8 * mm
    width = SIDEBAR_W - 16 * mm

    c.setFillColor(colors.white)
    c.setFont("Lato-Black", 22)
    c.drawString(x, PAGE_H - 18 * mm, "Javier")
    c.drawString(x, PAGE_H - 26 * mm, "Peigneux")
    c.setFont("Lato-Bold", 10)
    c.setFillColor(colors.HexColor("#D7DADB"))
    c.drawString(x, PAGE_H - 34 * mm, "Senior iOS Engineer")

    photo_size = 41.6 * mm
    photo_center_y = PAGE_H - 61 * mm
    photo_x = (SIDEBAR_W - photo_size) / 2
    photo_y = photo_center_y - photo_size / 2
    if os.path.exists(PHOTO):
        with Image.open(PHOTO) as source_image:
            image = source_image.convert("RGB")
            crop_side = int(min(image.size) / 1.15)
            left = (image.width - crop_side) // 2
            cropped_image = image.crop((left, 0, left + crop_side, crop_side))
            square_image = ImageOps.fit(cropped_image, (800, 800), centering=(0.5, 0.0))
            photo_reader = ImageReader(square_image)
        c.saveState()
        circle = c.beginPath()
        circle.circle(photo_x + photo_size / 2, photo_y + photo_size / 2, photo_size / 2)
        c.clipPath(circle, stroke=0, fill=0)
        c.drawImage(photo_reader, photo_x, photo_y, photo_size, photo_size, preserveAspectRatio=False, mask="auto")
        c.restoreState()

    y = PAGE_H - 91 * mm
    c.setFillColor(colors.white)
    linkedin_icon(c, x, y - 1)
    c.setFillColor(colors.white)
    c.setFont("Lato-Bold", 7.8)
    c.drawString(x + 12, y, "LinkedIn")
    c.setFillColor(GREEN)
    c.linkURL("https://www.linkedin.com/in/javier-peigneux-d-egmont/", (x, y - 2, x + width, y + 8), relative=0)
    y -= 15
    c.setFillColor(colors.white)
    c.setFont("Lato", 7.8)
    mail_icon(c, x, y - 1)
    c.drawString(x + 12, y, "javierpeigneux@gmail.com")
    c.linkURL("mailto:javierpeigneux@gmail.com", (x, y - 2, x + width, y + 8), relative=0)
    y -= 13
    location_icon(c, x, y - 1)
    c.drawString(x + 12, y, "Valencia, Spain")
    c.setFont("Lato", 7.5)
    c.drawString(x + 12, y - 13, "Open to remote opportunities")

def draw_sidebar_details(c):
    x = 8 * mm
    width = SIDEBAR_W - 16 * mm
    y = PAGE_H - 115 * mm
    y = sidebar_section(c, "Technical expertise", x, y, width)
    skills = [
        ("iOS Development", "Swift · SwiftUI · UIKit · Combine · Objective-C"),
        ("Architecture", "MVC · MVVM · ViewState · Dependency Injection · SPM modularization"),
        ("APIs & Data", "GraphQL · Apollo · REST"),
        ("Quality", "Swift Testing · XCTest · UI/E2E · accessibility · localization"),
        ("Tools & Backend", "Xcode · Git · CI/CD · Django · Python"),
        ("AI-assisted Engineering", "Codex · Claude Code<br/>Reusable agent skills for implementation and testing"),
    ]
    for label, value in skills:
        y -= 5
        c.setFillColor(GREEN)
        c.setFont("Lato-Bold", 8)
        c.drawString(x, y, label)
        y -= 12
        y = paragraph(c, value, x, y + 2, width, ParagraphStyle("skill", fontName="Lato", fontSize=8, leading=10, textColor=colors.white)) - 7

    y -= 14
    y = sidebar_section(c, "Education", x, y, width)
    education = [
        ("Universitat Politècnica de València", "Technical Engineering in Computer Management<br/>2007 - 2011"),
        ("Politechnika Krakowska", "Computer Science final project<br/>2011 - 2012"),
    ]
    for school, detail in education:
        c.setFillColor(GREEN)
        c.setFont("Lato-Bold", 6.9)
        y = paragraph(c, school, x, y, width, ParagraphStyle("school", fontName="Lato-Bold", fontSize=8, leading=10, textColor=GREEN)) - 3
        y = paragraph(c, detail, x, y, width, ParagraphStyle("edu", fontName="Lato", fontSize=7.8, leading=10, textColor=colors.white)) - 8

    y -= 12
    y = sidebar_section(c, "Languages", x, y, width)
    for language, level in [("Spanish", "Native"), ("English", "Full professional"), ("Valencian", "Bilingual")]:
        c.setFillColor(colors.white)
        c.setFont("Lato-Bold", 8)
        c.drawString(x, y, language)
        c.setFont("Lato", 7.8)
        c.setFillColor(colors.HexColor("#D7DADB"))
        c.drawRightString(x + width, y, level)
        y -= 17
    if y < 10 * mm:
        raise ValueError("Sidebar exceeds one-page layout")

def make_pdf():
    c = canvas.Canvas(OUTPUT, pagesize=A4)
    c.setTitle("Javier Peigneux d'Egmont Benito - CV")
    c.setAuthor("Javier Peigneux d'Egmont Benito")
    content_x = SIDEBAR_W + 8 * mm
    content_w = PAGE_W - content_x - 8 * mm

    body = ParagraphStyle("body", fontName="Lato", fontSize=10, leading=13.5, textColor=TEXT, alignment=TA_JUSTIFY)
    role = ParagraphStyle("role", fontName="Lato-Bold", fontSize=11, leading=13, textColor=TEXT)
    team_role = ParagraphStyle("team_role", fontName="Lato-Bold", fontSize=8.5, leading=10.5, textColor=TEXT)
    date = ParagraphStyle("date", fontName="Lato", fontSize=8, leading=10, textColor=MUTED)
    bullet = ParagraphStyle("bullet", fontName="Lato", fontSize=9.3, leading=12.5, textColor=TEXT, leftIndent=8, firstLineIndent=-5, alignment=TA_JUSTIFY)

    def new_page(number):
        nonlocal y
        if number > 1:
            c.showPage()
        draw_sidebar(c, number)
        y = PAGE_H - 16 * mm

    def ensure(height):
        nonlocal y, page_number
        if y - height < 14 * mm:
            raise ValueError("Content exceeds one-page layout; shorten copy or adjust spacing")

    def add_section(title):
        nonlocal y
        ensure(26)
        y = heading(c, title, content_x, y, content_w)

    def add_role(title, dates, bullets, compact=False, team=False):
        nonlocal y
        y -= 4 if team else 8
        indent = 8 if team else 0
        if team:
            y = paragraph(c, title, content_x + indent, y, content_w - indent, team_role) - 2
            y = paragraph(c, dates, content_x + indent, y, content_w - indent, date) - 3
        else:
            y = paragraph(c, title, content_x, y, content_w, role) - 2
            y = paragraph(c, dates, content_x, y, content_w, date) - 4
        for item in bullets:
            h_before = y
            y = paragraph(c, f"• {item}", content_x + indent + 2, y, content_w - indent - 2, bullet) - 3
            if h_before - y > 45:
                ensure(5)

    page_number = 1
    new_page(page_number)
    y = paragraph(c, "Swift · SwiftUI · UIKit · Objective-C<br/>Modular Architecture · CI/CD · AI-Assisted Development", content_x, y + 7, content_w, ParagraphStyle("focus", fontName="Lato-Bold", fontSize=11, leading=16, textColor=TEXT)) - 22
    add_section("Profile")
    y = paragraph(c, 'Senior iOS engineer with 14 years of experience. International clients have turned to me to help define their apps, and product teams have relied on me to take features from requirements through release. At XING, I led requirements discussions with Product and Design and built profile and onboarding features in Swift using GraphQL. I care about what happens after a feature ships, from the accessibility of the interface to how easily the next engineer can test and change the code.', content_x, y, content_w, body) - 22

    add_section("Personal project")
    y = paragraph(c, 'Folisona · <link href="https://apps.apple.com/es/app/folisona/id6835442830"><u>View on the App Store</u></link>', content_x, y, content_w, role) - 4
    y = paragraph(c, "Built and published an iOS app that reads books aloud and lets listeners return to a passage using its playback timestamp.", content_x, y, content_w, body) - 22

    add_section("Experience")
    add_role("XING", "Valencia, Spain · May 2020 - November 2026", [
        'Led requirements definition with Product and Design for how XING members update skills on their iOS profiles. Built the flow in Swift with GraphQL and delivered related flows for documents and work eligibility.',
        'Built accessible LinkedIn profile import on iOS. Tested the onboarding journey end to end by simulating service responses in a web view, without live LinkedIn accounts.',
        "Removed dependencies from the modular Swift codebase, improved shared feed components and migrated unit tests to Swift Testing.",
        'Implemented typography and layout behavior for the SwiftUI design system and documented the components for other engineers.',
    ])
    add_role("treeNovum", "Valencia, Spain · January 2019 - May 2020", [
        "Served as the iOS point of contact for the Swiss Ice Hockey League and Coca-Cola apps. Assessed changes with Product and Engineering and took responsibility for implementation and production support.",
    ], compact=True)
    add_role("Navilo Mobile S.L.", "Valencia, Spain · September 2015 - December 2018", [
        "Led iOS delivery for an interactive BMW catalogue, translating the design into custom interfaces and animations.",
        "Led and delivered the iOS implementation of a glucose-monitoring app.",
        "Served as the main iOS contact for international clients, working directly with them to define requirements for their apps.",
        "Worked across native iOS, Django backends and AWS services.",
    ], compact=True)
    add_role("CatalogPlayer", "Valencia, Spain · October 2014 - September 2015", ["Owned iOS delivery for selected CatalogPlayer features, from choosing the implementation approach to shipping and maintaining them in production."], compact=True)
    add_role("Imagina group", "Valencia, Spain · October 2012 - August 2014", ["Built apps from concept to delivery, including Timp and sponsored city guides for more than 20 cities."], compact=True)

    ensure(0)
    draw_sidebar_details(c)
    c.save()


if __name__ == "__main__":
    make_pdf()
    print(OUTPUT)
