import pandas as pd
from io import BytesIO
from pdfrw import PdfReader, PdfWriter, PageMerge
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import requests
from pathlib import Path
import re

# =============================
# CONFIG
# =============================

EXCEL_URL = "https://drive.google.com/uc?export=download&id=1ky704tr63-DNl0CW7m__4DyoN1zPTP9u"
PDF_TEMPLATE = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Compte rendu de visite entretien.pdf"

# =============================
# MAPPING CHAMPS TEXTE
# =============================

MAPPING = {
    "Champ de texte 96": "B",
    "Champ de texte 97": "A",
    "Champ de texte 98": "G",
    "Champ de texte 99": "F",
    "Champ de texte 103": "Y",
    "Champ de texte 104": "W",
}

# =============================
# UTILITAIRES
# =============================

def col_idx(letter: str) -> int:
    """Convertit une lettre de colonne Excel (A, B...) en index pandas"""
    return ord(letter.upper()) - 65

def sanitize_filename(name: str) -> str:
    """Supprime les caractères invalides pour un nom de fichier"""
    return re.sub(r"[^\w\d-]", "_", name)

# =============================
# GENERATEUR PRINCIPAL
# =============================

def generer_compte_rendu():
    """
    Génère les comptes rendus 
    Returns: List[(filename, BytesIO)]
    """

    # ===== Charger Excel =====
    resp = requests.get(EXCEL_URL)
    resp.raise_for_status()
    df = pd.read_excel(BytesIO(resp.content))

    resultats = []

    # ===== Génération PDF ligne par ligne =====
    for _, row in df.iterrows():
        base_pdf = PdfReader(str(PDF_TEMPLATE))

        overlay = BytesIO()
        c = canvas.Canvas(overlay, pagesize=A4)
        c.setFont("Helvetica", 10)

        for page in base_pdf.pages:
            if page.Annots:
                for a in page.Annots:
                    if a.T and a.Rect:
                        name = a.T.to_unicode()
                        if name in MAPPING:
                            idx = col_idx(MAPPING[name])
                            value = row.iloc[idx]
                            if pd.notna(value):
                                x1, y1, _, _ = map(float, a.Rect)
                                c.drawString(x1 + 4, y1 + 6, str(value))
            c.showPage()

        c.save()
        overlay.seek(0)

        # ===== Fusion overlay + PDF =====
        overlay_pdf = PdfReader(overlay)
        writer = PdfWriter()
        for i in range(len(base_pdf.pages)):
            PageMerge(base_pdf.pages[i]).add(overlay_pdf.pages[i]).render()
            writer.addpage(base_pdf.pages[i])

        nom = str(row.iloc[0])
        prenom = str(row.iloc[1])
        filename = f"Compte_Rendu_{sanitize_filename(nom)}_{sanitize_filename(prenom)}.pdf"

        output = BytesIO()
        writer.write(output)
        output.seek(0)
        resultats.append((filename, output))

    return resultats
