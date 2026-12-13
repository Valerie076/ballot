from PyQt6.QtWidgets import QApplication

from app.main_window import App

def main() -> None:
    application: QApplication = QApplication([])
    window = App()
    window.show()
    _ = application.exec()

if __name__ == "__main__":
    main()