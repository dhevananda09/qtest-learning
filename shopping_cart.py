from PySide6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QListWidget,
    QVBoxLayout
)


class Widget(QWidget):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Shopping Cart")

        self.total = 0

        self.product_input = QLineEdit()
        self.product_input.setPlaceholderText("Product Name")

        self.price_input = QLineEdit()
        self.price_input.setPlaceholderText("Price")

        self.add_button = QPushButton("Add Product")

        self.cart_list = QListWidget()

        self.total_label = QLabel("Total: 0")

        self.add_button.clicked.connect(
            self.add_product
        )

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Product"))
        layout.addWidget(self.product_input)

        layout.addWidget(QLabel("Price"))
        layout.addWidget(self.price_input)

        layout.addWidget(self.add_button)

        layout.addWidget(self.cart_list)

        layout.addWidget(self.total_label)

        self.setLayout(layout)

    def add_product(self):

        product = self.product_input.text()

        if not product:
            return

        price = int(
            self.price_input.text()
        )

        self.cart_list.addItem(
            f"{product} - {price}"
        )

        self.total += price

        self.total_label.setText(
            f"Total: {self.total}"
        )

        self.product_input.clear()
        self.price_input.clear()