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

        self.setWindowTitle("Salary Calculator")

        self.salary_input = QLineEdit()

        self.calculate_button = QPushButton(
            "Calculate Salary"
        )

        self.hra_label = QLabel("HRA: ")
        self.bonus_label = QLabel("Bonus: ")
        self.net_salary_label = QLabel("Net Salary: ")

        self.calculate_button.clicked.connect(
            self.calculate_salary
        )

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Basic Salary"))
        layout.addWidget(self.salary_input)
        layout.addWidget(self.calculate_button)

        layout.addWidget(self.hra_label)
        layout.addWidget(self.bonus_label)
        layout.addWidget(self.net_salary_label)

        self.setLayout(layout)

    def calculate_salary(self):

        salary = int(
            self.salary_input.text()
        )

        hra = salary * 0.20
        bonus = salary * 0.10

        net_salary = (
            salary + hra + bonus
        )

        self.hra_label.setText(
            f"HRA: {hra}"
        )

        self.bonus_label.setText(
            f"Bonus: {bonus}"
        )

        self.net_salary_label.setText(
            f"Net Salary: {net_salary}"
        )