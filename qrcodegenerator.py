import qrcode                       # Bibliothek zum Generieren von QR-Codes
import tkinter as tk                # GUI-Toolkit (Fenster, Buttons, etc.)
from tkinter import filedialog      # Dialog zum Speichern von Dateien
from PIL import Image, ImageTk      # Für Bildbearbeitung und Anzeige im Tkinter-Fenster

# Klasse für die QR-Code-App (erbt von Tkinter Hauptfenster)
class QRCodeGenerator(tk.Tk):
    def __init__(self):
        super().__init__()                     # Initialisiert das Hauptfenster
        self.title("QR-Code Generator")        # Fenster-Titel setzen
        self.geometry("405x450")               # Fenstergröße setzen
        self.qr_image_label = None             # Platzhalter für QR-Code-Bild
        self.init_ui()                         # Benutzeroberfläche aufbauen

    def init_ui(self):
        # Eingabefeld für den Text, aus dem der QR-Code erstellt wird
        self.text_input = tk.Entry(self, width=50)
        self.text_input.pack(pady=20)  # Platzierung mit Abstand
        # Falls Enter gedrückt wird → QR-Code generieren
        self.text_input.bind("<Return>", self.generate_qr_code)

        # Button zum Generieren des QR-Codes
        generate_button = tk.Button(self, text="Generieren", command=self.generate_qr_code)
        generate_button.pack(pady=10)

        # Button zum Speichern des QR-Codes
        save_button = tk.Button(self, text="Speichern", command=self.save_qr_code)
        save_button.pack(pady=10)

    def generate_qr_code(self, event=None):
        # Text aus dem Eingabefeld holen
        qr_data = self.text_input.get()

        # QR-Code erstellen
        qr = qrcode.make(qr_data)

        # Größe anpassen (300x300 Pixel)
        qr = qr.resize((300, 300))

        # QR-Code für Tkinter vorbereiten
        self.qr_image = ImageTk.PhotoImage(qr)

        # Falls noch kein Bild-Label existiert → neues Label erstellen
        if self.qr_image_label is None:
            self.qr_image_label = tk.Label(self, image=self.qr_image)
            self.qr_image_label.pack(pady=20)
        else:
            # Falls schon ein Label existiert → Bild austauschen
            self.qr_image_label.configure(image=self.qr_image)

    def save_qr_code(self):
        # Speicherdialog öffnen
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[
                ("PNG files", "*.png"),
                ("All files", "*.*")
            ])
        
        # Falls ein Speicherort ausgewählt wurde
        if file_path:
            # Text erneut holen
            qr_data = self.text_input.get()
            # QR-Code erstellen und speichern
            qr = qrcode.make(qr_data)
            qr.save(file_path)

# Startpunkt des Programms
if __name__ == "__main__":
    app = QRCodeGenerator()  # App-Objekt erzeugen
    app.mainloop()           # Hauptschleife starten (Fenster bleibt offen)
