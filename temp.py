from PySide6.QtWidgets import (
    QWidget,
    QLineEdit,
    QPushButton,
    QLabel,
    QVBoxLayout
)

class Widget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Temperature Converter")

        self.celsius = QLineEdit()

        self.button = QPushButton("Convert")

        self.result = QLabel("")

        self.button.clicked.connect(self.convert)

        layout = QVBoxLayout()

        layout.addWidget(self.celsius)
        layout.addWidget(self.button)
        layout.addWidget(self.result)

        self.setLayout(layout)

    def convert(self):

        c = float(self.celsius.text())

        f = (c * 9/5) + 32

        self.result.setText(str(f))