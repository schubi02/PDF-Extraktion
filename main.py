import os
import pdfplumber
import re
from reportlab.pdfgen import canvas

# ... (erstelle_treffer_pdf Funktion bleibt wie gehabt) ...

def main():
    # Benutzer gibt nur die Klasse ein, z.B. "34"
    such_klasse = input("Welche Klasse suchst du? (z.B. 34): ")
    
    # Muster: Suche alles zwischen Trennlinien
    # Wir suchen nach einem Block, der (511) enthält
    block_muster = re.compile(r"_{3,}(.*?)_{{3,}}", re.DOTALL)
    # Und wir prüfen innerhalb des Blocks, ob er (511) und unsere Klasse hat
    klasse_muster = re.compile(rf"\(511\).*?\b{re.escape(such_klasse)}\b", re.IGNORECASE)

    for datei in os.listdir(os.path.dirname(__file__)):
        if datei.endswith(".pdf"):
            with pdfplumber.open(datei) as pdf:
                for seite_nr, seite in enumerate(pdf.pages):
                    # Spalten trennen
                    w = seite.width
                    for spalte_nr, box in enumerate([(0, 0, w/2, seite.height), (w/2, 0, w, seite.height)]):
                        text = seite.crop(box).extract_text() or ""
                        # Trennlinien sicherstellen
                        text = "__________\n" + text + "\n__________"
                        
                        # Blöcke zwischen Linien finden
                        bloecke = block_muster.findall(text)
                        for block in bloecke:
                            # Logik: Block muss "(511)" UND die Klasse enthalten
                            if "(511)" in block and klasse_muster.search(block):
                                dateiname = f"Treffer_{datei.replace('.pdf', '')}_S{seite_nr+1}_Sp{spalte_nr+1}.pdf"
                                erstelle_treffer_pdf(block, dateiname)
                                print(f"Treffer gefunden: {dateiname}")

if __name__ == "__main__":
    main()