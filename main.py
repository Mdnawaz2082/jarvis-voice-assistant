import sys
from PySide6.QtWidgets import QApplication
from ui.main_window import JarvisWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setApplicationName("JARVIS")
    window = JarvisWindow()
    window.show()
    sys.exit(app.exec())
