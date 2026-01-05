import pandas as pd
from io import BytesIO
from pdfrw import PdfReader, PdfWriter, PageMerge
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import requests
from pathlib import Path

# ===== CONFIG =====
EXCEL_URL = "https://drive.google.com/uc?export=download&id=1ky704tr63-DNl0CW7m__4DyoN1zPTP9u"
PDF_TEMPLATE = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Guides+Prise de connaissance.pdf"

def generer_guide_attestation():
    """
    Génère les PDF 'Guide + Prise de connaissance'
    Colonne B + Colonne A → champ texte 106
    Returns: List[(filename, BytesIO)]
    """
    resultats = []

    # Chargement Excel
    df = pd.read_excel(BytesIO(requests.get(EXCEL_URL).content))

    for _, row in df.iterrows():
        prenom = str(row.iloc[0])   # Colonne A
        nom = str(row.iloc[1])      # Colonne B

        # Texte pour le champ 106 (B + A)
        texte_champ_106 = f"{nom} {prenom}"

        # Création du calque texte
        packet = BytesIO()
        c = canvas.Canvas(packet, pagesize=A4)
        c.setFont("Helvetica", 10)

        # Position du champ 106
        c.drawString(100, 750, texte_champ_106)

        c.save()
        packet.seek(0)

        # Fusion avec le PDF modèle
        overlay = PdfReader(packet)
        base_pdf = PdfReader(str(PDF_TEMPLATE))
        writer = PdfWriter()

        for i, page in enumerate(base_pdf.pages):
            if i == 0:
                PageMerge(page).add(overlay.pages[0]).render()
            writer.addpage(page)

        # Export final
        output = BytesIO()
        writer.write(output)
        output.seek(0)

        filename = f"Guide_Prise_connaissance_{nom}_{prenom}.pdf"
        resultats.append((filename, output))

    return resultats
