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
PDF_TEMPLATE_REGLEMENT = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Reglement interrieur Rush School.pdf"
PAGE_CIBLE = 23
POS_NOM = (115, 296)
POS_DATE = (70, 195)

# Indices des colonnes (0-indexed)
COL_PRENOM = 0  # Colonne A
COL_NOM = 1     # Colonne B
COL_DATE = 21   # Colonne V (21ème colonne, index 21)

def sanitize_filename(name: str) -> str:
    return re.sub(r"[^\w\d-]", "_", name)

def safe_get_value_reglement(row, idx, default=""):
    try:
        if idx < len(row) and pd.notna(row.iloc[idx]):
            val = row.iloc[idx]
            if isinstance(val, pd.Timestamp):
                return val.strftime("%d/%m/%Y")
            return str(val)
    except Exception:
        pass
    return default

def generer_reglement_interieur():
    resultats = []
    
    try:
        resp = requests.get(EXCEL_URL)
        resp.raise_for_status()
        df = pd.read_excel(BytesIO(resp.content))
        base_pdf_template = PdfReader(str(PDF_TEMPLATE_REGLEMENT))
        
        for idx, row in df.iterrows():
            try:
                # Récupération des valeurs
                prenom = safe_get_value_reglement(row, COL_PRENOM, "")
                nom = safe_get_value_reglement(row, COL_NOM, "")
                date = safe_get_value_reglement(row, COL_DATE, "")
                
                # Combinaison Nom + Prénom
                nom_complet = f"{nom} {prenom}".strip()
                if not nom_complet:
                    nom_complet = "Nom_Prenom"
                
                # Création de l'overlay
                overlay = BytesIO()
                c = canvas.Canvas(overlay, pagesize=A4)
                
                # Écriture du nom complet
                c.setFont("Helvetica", 11)
                c.drawString(POS_NOM[0], POS_NOM[1], nom_complet)
                
                # Écriture de la date
                c.setFont("Helvetica", 10)
                c.drawString(POS_DATE[0], POS_DATE[1], date)
                
                c.save()
                overlay.seek(0)
                overlay_pdf = PdfReader(overlay)
                
                # Fusion avec le template
                writer = PdfWriter()
                for i, page in enumerate(base_pdf_template.pages):
                    page_copy = page.copy()
                    if i == PAGE_CIBLE:
                        PageMerge(page_copy).add(overlay_pdf.pages[0]).render()
                    writer.addpage(page_copy)
                
                # Génération du fichier
                filename = f"Reglement_interieur_{sanitize_filename(nom_complet)}.pdf"
                output = BytesIO()
                writer.write(output)
                output.seek(0)
                
                resultats.append((filename, output))
                
            except Exception as e:
                print(f"Erreur ligne {idx}: {e}")
                continue
                
    except Exception as e:
        print(f"Erreur génération règlement: {e}")
        raise
    
    return resultats