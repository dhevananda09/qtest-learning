from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication,QSlider
import sys
def button_slided(data):
    print("button slided to",data)

app=QApplication(sys.argv)

slider=QSlider(Qt.Horizontal)

slider.setMinimum(1)
slider.setMaximum(100)
slider.setValue(25)

slider.valueChanged.connect(button_slided)

slider.show()

app.exec()

