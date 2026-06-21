from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout
)

class Widget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Login Form")

        self.username = QLineEdit()
        self.password = QLineEdit()

        self.password.setEchoMode(
            QLineEdit.Password
        )

        self.button = QPushButton("Login")

        self.result = QLabel("")

        self.button.clicked.connect(
            self.login
        )

        layout = QVBoxLayout()

        layout.addWidget(self.username)
        layout.addWidget(self.password)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def login(self):

        if (
            self.username.text() == "admin"
            and
            self.password.text() == "1234"
        ):
            self.result.setText("Success")

        else:
            self.result.setText("Failed")