import sys
import os
from PyQt5.QtWidgets import QApplication, QMessageBox, QSplashScreen
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import QSharedMemory, QTimer, Qt
from ui.window import VoiceTyperWindow
from core.security import load_settings

def get_asset_path(filename):
    if hasattr(sys, '_MEIPASS'):
        return os.path.join(sys._MEIPASS, 'assets', filename)
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'assets', filename)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    
    # Ensure single instance using system shared memory
    shared_mem_key = "AS_Speech_Typer_Single_Instance_Lock"
    shared_mem = QSharedMemory(shared_mem_key)
    if not shared_mem.create(1):
        # Already running, show warning and exit
        msg = QMessageBox()
        msg.setIcon(QMessageBox.Warning)
        msg.setWindowTitle("AS Speech Typer")
        msg.setText("AS Speech Typer is already running.")
        msg.setInformativeText("You can find the floating widget on your screen or in the system notification tray.")
        msg.setStandardButtons(QMessageBox.Ok)
        msg.exec_()
        sys.exit(0)

    # Load settings and check splash screen preference
    settings = load_settings()
    show_splash = settings.get("show_splash", True)
    
    splash = None
    if show_splash:
        splash_pix = QPixmap(get_asset_path("splash.png"))
        # Ensure splash pixmap exists and is valid
        if not splash_pix.isNull():
            # Scale splash screen image to a premium size (500px width, preserving aspect ratio)
            splash_pix = splash_pix.scaledToWidth(500, Qt.SmoothTransformation)
            splash = QSplashScreen(splash_pix)
            splash.show()
            app.processEvents()

    # Initialize main window
    window = VoiceTyperWindow()
    
    if splash:
        # Display splash screen for at least 1.5 seconds to show loading aesthetic
        def show_main_window():
            window.show()
            splash.finish(window)
        QTimer.singleShot(1500, show_main_window)
    else:
        window.show()
        
    sys.exit(app.exec_())
