import sys
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QTextEdit, QPushButton, QGroupBox
)
from PyQt6.QtCore import QThread, QObject, pyqtSignal, pyqtSlot
from PyQt6.QtGui import QFont, QPalette, QColor

# --- Imports pour la Correction et Traduction ---
from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# --- Worker pour le traitement en thread ---
class Worker(QObject):
    finished = pyqtSignal(str)

    def __init__(self, chain, input_text):
        super().__init__()
        self.chain = chain
        self.input_text = input_text

    @pyqtSlot()
    def run(self):
        """Exécute la logique de traitement (correction ou traduction)."""
        if not self.chain:
            resultat = "Erreur : La chaîne de traitement n'est pas initialisée."
        else:
            try:
                # Le nom du paramètre dans invoke doit correspondre à celui du prompt
                resultat = self.chain.invoke({"texte_a_traiter": self.input_text})
            except Exception as e:
                print(f"Erreur lors du traitement : {e}")
                resultat = f"Une erreur est survenue : {e}"
        self.finished.emit(resultat)

# --- Classe de l'application PyQt ---

class CorrecteurAppQT(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Mon Bescherelle")
        self.setGeometry(100, 100, 1080, 800)

        # Variables
        self.selected_model = "gemma3n:e4b"
        self.chaine_correction = None
        self.chaine_traduction_en = None
        self.chaine_traduction_fr = None
        self.temperature_modele = 0.1
        self.thread = None
        self.worker = None

        # Initialiser l'interface
        self.init_ui()
        # Charger les modèles au démarrage
        self.load_models()

    def init_ui(self):
        """Crée et place tous les widgets dans la fenêtre."""
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        # --- Style pour les boutons ---
        button_style = "QPushButton { min-height: 40px; font-size: 14pt; }"

        # --- Zones de Texte ---
        text_layout = QHBoxLayout()
        
        font_spec = QFont("Arial", 14)

        # Zone de texte original
        original_group = QGroupBox("Texte Original")
        original_layout = QVBoxLayout(original_group)
        self.original_text = QTextEdit()
        self.original_text.setFont(font_spec)
        self.original_text.setPlaceholderText("Saisissez votre texte ici.")
        original_layout.addWidget(self.original_text)
        text_layout.addWidget(original_group)

        # Zone de texte résultat
        result_group = QGroupBox("Résultat")
        result_layout = QVBoxLayout(result_group)
        self.result_text = QTextEdit()
        self.result_text.setFont(font_spec)
        self.result_text.setReadOnly(True)
        result_layout.addWidget(self.result_text)
        text_layout.addWidget(result_group)
        
        main_layout.addLayout(text_layout)

        # --- Panneau de Contrôle ---
        control_layout = QVBoxLayout()

        # Bouton de correction
        self.correction_button = QPushButton("Lancer la Correction")
        self.correction_button.setStyleSheet(button_style)
        self.correction_button.clicked.connect(self.start_correction_thread)
        control_layout.addWidget(self.correction_button)

        # Bouton de traduction en français
        self.translation_fr_button = QPushButton("Traduire en Français")
        self.translation_fr_button.setStyleSheet(button_style)
        self.translation_fr_button.clicked.connect(self.start_translation_fr_thread)
        control_layout.addWidget(self.translation_fr_button)

        # Bouton de traduction en anglais
        self.translation_en_button = QPushButton("Traduire en Anglais")
        self.translation_en_button.setStyleSheet(button_style)
        self.translation_en_button.clicked.connect(self.start_translation_en_thread)
        control_layout.addWidget(self.translation_en_button)

        # Bouton de sortie
        self.exit_button = QPushButton("Exit")
        self.exit_button.setStyleSheet(button_style)
        self.exit_button.clicked.connect(self.close)
        control_layout.addWidget(self.exit_button)
        
        main_layout.addLayout(control_layout)

    def load_models(self):
        """Appelé pour charger le modèle LLM et créer les chaînes."""
        nom_du_modele = self.selected_model
        print(f"Utilisation du modèle : {nom_du_modele}")
        try:
            llm = OllamaLLM(model=nom_du_modele, temperature=self.temperature_modele)
            
            # Chaîne de correction
            prompt_correction = ChatPromptTemplate.from_messages([
                ("system", "Tu es un correcteur professionnel de langue française. Ton rôle est de corriger l'orthographe, la grammaire, la syntaxe et la forme d'un texte. Tu dois fournir uniquement la version corrigée du texte, sans aucune explication supplémentaire."),
                ("user", "{texte_a_traiter}")
            ])
            self.chaine_correction = prompt_correction | llm | StrOutputParser()

            # Chaîne de traduction en anglais
            prompt_traduction_en = ChatPromptTemplate.from_messages([
                ("system", "Tu es un traducteur expert. Traduis le texte suivant du français vers l'anglais. Fournis uniquement la traduction, sans texte ou explication supplémentaire."),
                ("user", "{texte_a_traiter}")
            ])
            self.chaine_traduction_en = prompt_traduction_en | llm | StrOutputParser()

            # Chaîne de traduction en français
            prompt_traduction_fr = ChatPromptTemplate.from_messages([
                ("system", "Tu es un traducteur expert. Traduis le texte suivant vers le français. Fournis uniquement la traduction, sans texte ou explication supplémentaire."),
                ("user", "{texte_a_traiter}")
            ])
            self.chaine_traduction_fr = prompt_traduction_fr | llm | StrOutputParser()

            self.correction_button.setEnabled(True)
            self.translation_en_button.setEnabled(True)
            self.translation_fr_button.setEnabled(True)
            print("Modèle et chaînes chargés avec succès.")
        except Exception as e:
            print(f"Erreur lors du chargement du modèle : {e}")
            self.chaine_correction = None
            self.chaine_traduction_en = None
            self.chaine_traduction_fr = None
            self.correction_button.setEnabled(False)
            self.translation_en_button.setEnabled(False)
            self.translation_fr_button.setEnabled(False)
            self.result_text.setText(f"Erreur : Impossible de charger le modèle {nom_du_modele}.")

    def start_correction_thread(self):
        """Lance la correction dans un thread."""
        self.result_text.setText("Correction en cours...")
        self.start_processing_thread(self.chaine_correction)

    def start_translation_en_thread(self):
        """Lance la traduction en anglais dans un thread."""
        self.result_text.setText("Traduction en anglais en cours...")
        self.start_processing_thread(self.chaine_traduction_en)

    def start_translation_fr_thread(self):
        """Lance la traduction en français dans un thread."""
        self.result_text.setText("Traduction en français en cours...")
        self.start_processing_thread(self.chaine_traduction_fr)

    def start_processing_thread(self, chain):
        """Lance le traitement (correction/traduction) dans un thread pour ne pas geler l'UI."""
        self.correction_button.setEnabled(False)
        self.translation_en_button.setEnabled(False)
        self.translation_fr_button.setEnabled(False)
        
        input_text = self.original_text.toPlainText()

        self.thread = QThread()
        self.worker = Worker(chain, input_text)
        self.worker.moveToThread(self.thread)

        self.thread.started.connect(self.worker.run)
        self.worker.finished.connect(self.update_ui_after_processing)
        self.worker.finished.connect(self.thread.quit)
        self.worker.finished.connect(self.worker.deleteLater)
        self.thread.finished.connect(self.thread.deleteLater)

        self.thread.start()

    @pyqtSlot(str)
    def update_ui_after_processing(self, result_text):
        """Met à jour l'UI avec le résultat depuis le thread principal."""
        self.result_text.setText(result_text)
        self.correction_button.setEnabled(True)
        self.translation_en_button.setEnabled(True)
        self.translation_fr_button.setEnabled(True)

def set_dark_theme(app):
    dark_palette = QPalette()
    dark_palette.setColor(QPalette.ColorRole.Window, QColor(53, 53, 53))
    dark_palette.setColor(QPalette.ColorRole.WindowText, QColor(255, 255, 255))
    dark_palette.setColor(QPalette.ColorRole.Base, QColor(42, 42, 42))
    dark_palette.setColor(QPalette.ColorRole.AlternateBase, QColor(66, 66, 66))
    dark_palette.setColor(QPalette.ColorRole.ToolTipBase, QColor(255, 255, 255))
    dark_palette.setColor(QPalette.ColorRole.ToolTipText, QColor(255, 255, 255))
    dark_palette.setColor(QPalette.ColorRole.Text, QColor(255, 255, 255))
    dark_palette.setColor(QPalette.ColorRole.Button, QColor(53, 53, 53))
    dark_palette.setColor(QPalette.ColorRole.ButtonText, QColor(255, 255, 255))
    dark_palette.setColor(QPalette.ColorRole.BrightText, QColor(255, 0, 0))
    dark_palette.setColor(QPalette.ColorRole.Link, QColor(42, 130, 218))
    dark_palette.setColor(QPalette.ColorRole.Highlight, QColor(42, 130, 218))
    dark_palette.setColor(QPalette.ColorRole.HighlightedText, QColor(0, 0, 0))
    app.setPalette(dark_palette)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    set_dark_theme(app)
    main_win = CorrecteurAppQT()
    main_win.show()
    sys.exit(app.exec())