from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib import colors
from reportlab.lib.units import cm

folder = "/home/kali/Desktop/Digital_Forensics/Reports/"

input_file = folder + "Final_Investigation_Report.txt"
output_file = folder + "Final_Investigation_Report.pdf"

styles = getSampleStyleSheet()

title_style = ParagraphStyle(
    "ReportTitle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    textColor=colors.darkblue,
    spaceAfter=20
)

body_style = ParagraphStyle(
    "ReportBody",
    parent=styles["BodyText"],
    fontSize=10,
    leading=15,
    spaceAfter=8
)

story = []

with open(input_file, "r") as file:
    lines = file.readlines()

for line in lines:
    line = line.strip()

    if not line:
        story.append(Spacer(1, 8))
    elif line.startswith("DIGITAL FORENSICS"):
        story.append(Paragraph(line, title_style))
    elif line[0].isdigit() and "." in line[:3]:
        story.append(Paragraph(line, styles["Heading2"]))
    else:
        story.append(Paragraph(line.replace("&", "&amp;"), body_style))

document = SimpleDocTemplate(
    output_file,
    pagesize=A4,
    rightMargin=2*cm,
    leftMargin=2*cm,
    topMargin=2*cm,
    bottomMargin=2*cm
)

document.build(story)

print("PDF created successfully:")
print(output_file)
