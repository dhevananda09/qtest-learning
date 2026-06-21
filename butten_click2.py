from PySide6.QtWidgets import QApplication,QPushButton
import sys
def button_clicked(data):
    print("button clickedd",data)

app=QApplication(sys.argv)
button=QPushButton("click me");

button.setCheckable(True)
button.clicked.connect(button_clicked)

button.show()
app.exec()

