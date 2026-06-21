from PySide6.QtWidgets import (
    QWidget,
    QLineEdit,
    QPushButton,
    QListWidget,
    QVBoxLayout
)

class Widget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("To Do List")

        self.task_input = QLineEdit()

        self.add_button = QPushButton("Add Task")

        self.task_list = QListWidget()  #create a list

        self.add_button.clicked.connect(
            self.add_task
        )

        layout = QVBoxLayout()

        layout.addWidget(self.task_input)
        layout.addWidget(self.add_button)
        layout.addWidget(self.task_list)

        self.setLayout(layout)

    def add_task(self):

        task = self.task_input.text()

        if task:
            self.task_list.addItem(task)
            self.task_input.clear()