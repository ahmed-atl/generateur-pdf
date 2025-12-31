import pandas as pd
from io import BytesIO
from pdfrw import PdfReader, PdfWriter, PageMerge
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
import requests
from pathlib import Path

EXCEL_URL = "https://drive.google.com/uc?export=download&id=1ky704tr63-DNl0CW7m__4DyoN1zPTP9u"
PDF_TEMPLATE = Path(__file__).resolve().parents[2] / "assets" / "templates_pdf" / "Livret d'Apprentissage Bachelor.pdf"

def safe_get_value(row, idx, default=""):
    """Récupère une valeur de manière sécurisée"""
    try:
        if idx < len(row) and pd.notna(row.iloc[idx]):
            return str(row.iloc[idx])
    except Exception:
        pass
    return default

def generer_livret_bachelor():
    """
    Génère les livrets d'apprentissage Bachelor
    Returns: List[(filename, BytesIO)]
    """
    resultats = []
    
    try:
        # Charger Excel
        resp = requests.get(EXCEL_URL)
        resp.raise_for_status()
        df = pd.read_excel(BytesIO(resp.content))

        for idx, row in df.iterrows():
            try:
                # Récupération sécurisée des valeurs
                prenom = safe_get_value(row, 0, "Prenom")
                nom = safe_get_value(row, 1, "Nom")
                annee = safe_get_value(row, 25, "2024-2025")

                # Créer overlay
                packet = BytesIO()
                c = canvas.Canvas(packet, pagesize=A4)
                c.setFont("Helvetica", 12)
                
                # Ajustez ces positions selon votre template PDF
                c.drawString(250, 250, nom)
                c.drawString(150, 250, prenom)
                c.drawString(100, 250, annee)
                
                c.save()
                packet.seek(0)

                # Fusionner avec template
                overlay = PdfReader(packet)
                base_pdf = PdfReader(str(PDF_TEMPLATE))
                writer = PdfWriter()

                for i, page in enumerate(base_pdf.pages):
                    if i == 0:
                        PageMerge(page).add(overlay.pages[0]).render()
                    writer.addpage(page)

                # Sauvegarder en mémoire
                output = BytesIO()
                writer.write(output)
                output.seek(0)
                filename = f"Livret_Bachelor_{nom}_{prenom}.pdf"
                resultats.append((filename, output))
                
            except Exception as e:
                print(f"Erreur ligne {idx}: {e}")
                continue

    except Exception as e:
        print(f"Erreur lors de la génération des livrets Bachelor : {e}")
        raise

    return resultats
