from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet

class PDFTool:

    def execute(self, context):

        data = context["CalculationTool"]

        pdf_name = "Liquidity_Report.pdf"

        doc = SimpleDocTemplate(pdf_name)
        styles = getSampleStyleSheet()

        elements = [
            Paragraph("<b>Daily Liquidity Report</b>", styles["Heading1"]),
            Paragraph(f"Liquidity Ratio : {data['liquidity_ratio']}", styles["BodyText"]),
            Paragraph(f"Repo Rate : {data['repo_rate']}", styles["BodyText"]),
            Paragraph(f"Status : {data['status']}", styles["BodyText"]),
        ]

        doc.build(elements)

        return {
            "pdf_path": pdf_name
        }