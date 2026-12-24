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
    QMessageBox,
)


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        self.db = Database()
        self.setWindowTitle("Contacts")

        form = QGridLayout()
        form.addWidget(QLabel("Phone"), 0, 0)
        self.phone_input = QLineEdit()
        form.addWidget(self.phone_input, 0, 1)
        self.search_button = QPushButton("Search")
        form.addWidget(self.search_button, 0, 2)
        self.search_button.clicked.connect(self.search_by_phone)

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
        self.add_contact_button.clicked.connect(self.add_contact_in_db)

        self.edit_contact_button = QPushButton("edit contact")
        buttons.addWidget(self.edit_contact_button)
        self.edit_contact_button.clicked.connect(self.edit_contact_in_db)

        layout = QVBoxLayout()
        layout.addLayout(form)
        layout.addStretch()
        layout.addLayout(buttons)

        central_widget = QWidget()
        central_widget.setLayout(layout)
        self.setCentralWidget(central_widget)

    def search_by_phone(self):
        phone = self.phone_input.text()
        results = self.db.get_contact_from_phone(phone)
        if results:
            result = results[0]
            self.first_name_input.setText(result[0])
            self.last_name_input.setText(result[1])
            self.age_input.setValue(result[2])
        else:
            QMessageBox.information(self, "Note", "The phone is not in database")

    def add_contact_in_db(self):
        phone = self.phone_input.text()
        f_name = self.first_name_input.text()
        l_name = self.last_name_input.text()
        age = self.age_input.value()
        if self.db.add_contact(phone, f_name, l_name, age) == True:
            QMessageBox.information(self, "Note", "The phone is already registered")

    def edit_contact_in_db(self):
        phone = self.phone_input.text()
        f_name = self.first_name_input.text()
        l_name = self.last_name_input.text()
        age = self.age_input.value()
        self.db.edit_contact(phone, f_name, l_name, age)
        



def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
