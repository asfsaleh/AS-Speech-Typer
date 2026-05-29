import sys
from PyQt5.QtWidgets import QApplication
from ui.window import VoiceTyperWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = VoiceTyperWindow()
    window.show()
    sys.exit(app.exec_())
