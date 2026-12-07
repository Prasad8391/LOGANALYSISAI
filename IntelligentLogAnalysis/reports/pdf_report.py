from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph
)
from reportlab.lib.styles import getSampleStyleSheet

class PDFReport:

    @staticmethod
    def generate(
            filename,
            root_cause,
            recommendation):

        pdf = SimpleDocTemplate(filename)

        styles = getSampleStyleSheet()

        content = []

        content.append(
            Paragraph(
                "<b>ROOT CAUSE</b><br/><br/>"
                + root_cause,
                styles["BodyText"]
            )
        )

        content.append(
            Paragraph(
                "<br/><b>RECOMMENDATION</b><br/><br/>"
                + recommendation,
                styles["BodyText"]
            )
        )

        pdf.build(content)