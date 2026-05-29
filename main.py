import sys
from PyQt5.QtWidgets import QApplication, QMessageBox
from PyQt5.QtCore import QSharedMemory
from ui.window import VoiceTyperWindow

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
        
    window = VoiceTyperWindow()
    window.show()
    sys.exit(app.exec_())
