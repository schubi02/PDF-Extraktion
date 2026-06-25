import os
import pdfplumber
import re

def main():
    aktuelles_verzeichnis = os.path.dirname(__file__)
    
    # Das Suchmuster:
    # 1. \(511\) 34 : Sucht genau nach diesem Start
    # 2. (.*?)      : Nimmt alles danach mit (nicht-gierig)
    # 3. __________ : Stoppt genau bei der Trennlinie
    # re.DOTALL     : Erlaubt, dass die Suche über Zeilenumbrüche hinweg geht
    suchmuster = re.compile(r"\(511\) 34(.*?)(?:_+)", re.DOTALL)

    for datei in os.listdir(aktuelles_verzeichnis):
        if datei.endswith(".pdf"):
            pfad = os.path.join(aktuelles_verzeichnis, datei)
            
            with pdfplumber.open(pfad) as pdf:
                # Wir lesen die gesamte PDF als einen großen Textblock ein
                ganzer_text = ""
                for seite in pdf.pages:
                    text = seite.extract_text()
                    if text:
                        ganzer_text += text + "\n"
                
                # Suchen
                treffer = suchmuster.findall(ganzer_text)
                
                for i, inhalt in enumerate(treffer):
                    print(f"--- Treffer in {datei} gefunden ---")
                    print(inhalt.strip())
                    print("-----------------------------------")

if __name__ == "__main__":
    main()