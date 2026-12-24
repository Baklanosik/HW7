from Database import Database
import sys

from PySide6.QtWidgets import (
    QApplication,
    QGridLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMainWindow,
    QPushButton,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Contacts")

        form = QGridLayout()
        form.addWidget(QLabel("Phone"), 0, 0)
        self.phone_input = QLineEdit()
        form.addWidget(self.phone_input, 0, 1)
        self.search_button = QPushButton("Search")
        form.addWidget(self.search_button, 0, 2)

        form.addWidget(QLabel("First Name"), 1, 0)
        self.first_name_input = QLineEdit()
        form.addWidget(self.first_name_input, 1, 1, 1, 2)

        form.addWidget(QLabel("Last Name"), 2, 0)
        self.last_name_input = QLineEdit()
        form.addWidget(self.last_name_input, 2, 1, 1, 2)

        form.addWidget(QLabel("Age"), 3, 0)
        self.age_input = QSpinBox()
        form.addWidget(self.age_input, 3, 1, 1, 2)

        buttons = QHBoxLayout()
        self.add_contact_button = QPushButton("add contact")
        buttons.addWidget(self.add_contact_button)
        self.edit_contact_button = QPushButton("edit contact")
        buttons.addWidget(self.edit_contact_button)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addStretch()
        layout.addLayout(buttons)

        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
