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
PDF_TEMPLATE = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Fiche de renseignements.pdf"

# =============================
# MAPPING CHAMPS TEXTE
# =============================

MAPPING = {
    "Champ de texte 110": "A",
    "Champ de texte 111": "F",
    "Champ de texte 112": "J",
    "Champ de texte 113": "N",
    "Champ de texte 114": "H",
    "Champ de texte 115": "L",
    "Champ de texte 117": "G",
    "Champ de texte 118": "K",
    "Champ de texte 120": "I",
    "Champ de texte 121": "M",
    "Champ de texte 122": "E",
    "Champ de texte 123": "B",
    "Champ de texte 124": "C",
    "Champ de texte 125": "D",
    "Champ de texte 126": "O",
    "Champ de texte 127": "P",
    "Champ de texte 128": "Q",
    "Champ de texte 129": "R",
    "Champ de texte 130": "S",
    "Champ de texte 131": "T",
    "Champ de texte 132": "U",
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

def safe_get_value(row, idx):
    """Récupère une valeur de manière sécurisée"""
    try:
        if idx < len(row):
            value = row.iloc[idx]
            if pd.notna(value):
                return str(value)
    except Exception:
        pass
    return ""

# =============================
# GENERATEUR PRINCIPAL
# =============================

def generer_fiches_renseignement():
    """
    Génère les fiches de renseignements
    Returns: List[(filename, BytesIO)]
    """

    # ===== Charger Excel =====
    resp = requests.get(EXCEL_URL)
    resp.raise_for_status()
    df = pd.read_excel(BytesIO(resp.content))

    resultats = []

    # ===== Génération PDF ligne par ligne =====
    for _, row in df.iterrows():
        try:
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
                                value = safe_get_value(row, idx)
                                if value:
                                    x1, y1, _, _ = map(float, a.Rect)
                                    c.drawString(x1 + 4, y1 + 6, value)
                c.showPage()

            c.save()
            overlay.seek(0)

            # ===== Fusion overlay + PDF =====
            overlay_pdf = PdfReader(overlay)
            writer = PdfWriter()
            for i in range(len(base_pdf.pages)):
                PageMerge(base_pdf.pages[i]).add(overlay_pdf.pages[i]).render()
                writer.addpage(base_pdf.pages[i])

            nom = safe_get_value(row, 0) or "Inconnu"
            prenom = safe_get_value(row, 1) or "Inconnu"
            filename = f"Fiche_renseignements_{sanitize_filename(nom)}_{sanitize_filename(prenom)}.pdf"

            output = BytesIO()
            writer.write(output)
            output.seek(0)
            resultats.append((filename, output))
            
        except Exception as e:
            print(f"Erreur lors du traitement d'une ligne : {e}")
            continue

    return resultats
