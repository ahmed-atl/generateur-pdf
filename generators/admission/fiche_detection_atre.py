import pandas as pd
from io import BytesIO
from pdfrw import PdfReader, PdfWriter, PageMerge
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import requests
from pathlib import Path

EXCEL_URL = "https://drive.google.com/uc?export=download&id=1ky704tr63-DNl0CW7m__4DyoN1zPTP9u"
PDF_TEMPLATE_ATRE = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Fiche de detection pour l'ATRE.pdf"

def col_idx(letter: str) -> int:
    return ord(letter.upper()) - 65

def safe_get_value_atre(row, idx, default=""):
    try:
        if idx < len(row) and pd.notna(row.iloc[idx]):
            return str(row.iloc[idx])
    except Exception:
        pass
    return default

def generer_fiches_detection_atre():
    resultats = []
    text_fields = {
        "Champ de texte 178": "B",
        "Champ de texte 179": "A",
        "Champ de texte 180": "H",
        "Champ de texte 181": "W",
        "Champ de texte 182": "G",
        "Champ de texte 183": "F",
    }
    x_to_checkbox = {
        "BAC": "Case à cocher 34",
        "BAC+1": "Case à cocher 35",
        "BAC+2": "Case à cocher 36",
        "BAC+3": "Case à cocher 37",
        "BAC+4": "Case à cocher 38",
        "BAC+5": "Case à cocher 39",
    }
    COL_X_INDEX = 23

    try:
        resp = requests.get(EXCEL_URL)
        resp.raise_for_status()
        df = pd.read_excel(BytesIO(resp.content))

        for idx, row in df.iterrows():
            try:
                base_pdf = PdfReader(str(PDF_TEMPLATE_ATRE))
                overlay = BytesIO()
                c = canvas.Canvas(overlay, pagesize=A4)
                c.setFont("Helvetica", 10)

                valeur_x = safe_get_value_atre(row, COL_X_INDEX, "").strip().upper().replace(" ", "")
                case_to_check = x_to_checkbox.get(valeur_x)

                for page in base_pdf.pages:
                    if page.Annots:
                        for a in page.Annots:
                            if a.T and a.Rect:
                                name = a.T.to_unicode()
                                x1, y1, _, _ = map(float, a.Rect)

                                if name in text_fields:
                                    col_idx_val = col_idx(text_fields[name])
                                    value = safe_get_value_atre(row, col_idx_val)
                                    if value:
                                        c.drawString(x1 + 2, y1 + 4, value)

                                if name == case_to_check:
                                    c.drawString(x1 + 2, y1 + 2, "X")
                    c.showPage()

                c.save()
                overlay.seek(0)
                overlay_pdf = PdfReader(overlay)
                writer = PdfWriter()
                
                for i in range(len(base_pdf.pages)):
                    PageMerge(base_pdf.pages[i]).add(overlay_pdf.pages[i]).render()
                    writer.addpage(base_pdf.pages[i])

                nom = safe_get_value_atre(row, 0, "Nom")
                prenom = safe_get_value_atre(row, 1, "Prenom")
                filename = f"Fiche_ATRE_{nom}_{prenom}.pdf"

                output = BytesIO()
                writer.write(output)
                output.seek(0)
                resultats.append((filename, output))

            except Exception as e:
                print(f"Erreur ligne {idx}: {e}")
                continue

    except Exception as e:
        print(f"Erreur génération ATRE: {e}")
        raise

    return resultats
