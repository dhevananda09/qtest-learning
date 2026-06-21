from PySide6.QtWidgets import QApplication,QPushButton
import sys
def button_clicked():
    print("button clickedd")

app=QApplication(sys.argv)
button=QPushButton("click me");
button.clicked.connect(button_clicked)

button.show()
app.exec()

