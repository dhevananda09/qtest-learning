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

        self.setWindowTitle("Mini ATM")

        self.balance = 1000   #set initial balance as 1000

        self.balance_label = QLabel(
            f"Balance: {self.balance}"
        )

        self.amount_input = QLineEdit()

        self.deposit_button = QPushButton(
            "Deposit"
        )

        self.withdraw_button = QPushButton(
            "Withdraw"
        )

        self.message_label = QLabel("")

        self.deposit_button.clicked.connect(
            self.deposit
        )

        self.withdraw_button.clicked.connect(
            self.withdraw
        )

        layout = QVBoxLayout()

        layout.addWidget(self.balance_label)
        layout.addWidget(self.amount_input)
        layout.addWidget(self.deposit_button)
        layout.addWidget(self.withdraw_button)
        layout.addWidget(self.message_label)

        self.setLayout(layout)

    def deposit(self):

        amount = int(
            self.amount_input.text()
        )

        self.balance += amount

        self.balance_label.setText(
            f"Balance: {self.balance}"
        )

        self.message_label.setText(
            "Deposit Successful"
        )

    def withdraw(self):

        amount = int(
            self.amount_input.text()
        )

        if amount > self.balance:

            self.message_label.setText(
                "Insufficient Funds"
            )

        else:

            self.balance -= amount

            self.balance_label.setText(
                f"Balance: {self.balance}"
            )

            self.message_label.setText(
                "Withdrawal Successful"
            )