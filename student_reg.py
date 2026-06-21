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

        self.setWindowTitle("Student Registration")

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Student Name")

        self.roll_input = QLineEdit()
        self.roll_input.setPlaceholderText("Roll Number")

        self.register_button = QPushButton("Register")

        self.student_list = QListWidget()

        self.status_label = QLabel("")

        self.register_button.clicked.connect(
            self.register_student
        )

        layout = QVBoxLayout()

        layout.addWidget(QLabel("Name"))
        layout.addWidget(self.name_input)

        layout.addWidget(QLabel("Roll No"))
        layout.addWidget(self.roll_input)

        layout.addWidget(self.register_button)

        layout.addWidget(self.student_list)

        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def register_student(self):

        name = self.name_input.text()
        roll = self.roll_input.text()

        if not name or not roll:
            self.status_label.setText(
                "Please fill all fields"
            )
            return

        self.student_list.addItem(
            f"{roll} - {name}"
        )

        self.status_label.setText(
            "Student Registered"
        )

        self.name_input.clear()
        self.roll_input.clear()