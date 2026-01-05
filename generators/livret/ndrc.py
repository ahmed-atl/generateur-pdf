import pandas as pd
from io import BytesIO
from pdfrw import PdfReader, PdfWriter, PageMerge
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import requests
from pathlib import Path

EXCEL_URL = "https://drive.google.com/uc?export=download&id=1ky704tr63-DNl0CW7m__4DyoN1zPTP9u"
PDF_TEMPLATE = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Livret d'apprentissage NDRC.pdf"

def generer_livret_ndrc():
    resultats = []
    df = pd.read_excel(BytesIO(requests.get(EXCEL_URL).content))

    for _, row in df.iterrows():
        nom = str(row.iloc[1])
        prenom = str(row.iloc[0])
        annee = str(row.iloc[25]) if pd.notna(row.iloc[25]) else ""

        packet = BytesIO()
        c = canvas.Canvas(packet, pagesize=A4)
        c.setFont("Helvetica", 12)
        c.drawString(250, 250, nom)
        c.drawString(150, 250, prenom)
        c.drawString(100, 250, annee)
        c.save()
        packet.seek(0)

        overlay = PdfReader(packet)
        base_pdf = PdfReader(str(PDF_TEMPLATE))
        writer = PdfWriter()

        for i, page in enumerate(base_pdf.pages):
            if i == 0:
                PageMerge(page).add(overlay.pages[0]).render()
            writer.addpage(page)

        output = BytesIO()
        writer.write(output)
        output.seek(0)
        filename = f"Livret_NDRC_{nom}_{prenom}.pdf"
        resultats.append((filename, output))

    return resultats
