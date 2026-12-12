import sys

from PyQt6.QtWidgets import QApplication

from logic import Logic


def main() -> None:
    """Open the window and run the app."""
    application = QApplication([])
    window = Logic()
    window.show()
    sys.exit(application.exec())


if __name__ == "__main__":
    main()
