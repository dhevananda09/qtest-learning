from PySide6.QtWidgets import QWidget,QPushButton,QHBoxLayout,QVBoxLayout,QSlider
from PySide6.QtCore import Qt
class Widget (QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("RockWidget")

        #creating button 
        button1 = QPushButton("Button1")
        button1.clicked.connect(self.button1_clicked)
        button2 = QPushButton("Button2")
        button2.setCheckable(True)
        button2.clicked.connect(self.button2_clicked)

        #adding slider

        slider=QSlider(Qt.Horizontal)

        slider.setMinimum(1)
        slider.setMaximum(100)
        slider.setValue(25)

        slider.valueChanged.connect(self.button_slided)

        #making it in vertical or horizontal
        button_layout = QVBoxLayout()
        button_layout.addWidget(button1)
        button_layout.addWidget(button2)

        button_layout.addWidget(slider)

        self.setLayout(button_layout)
    
    #calling the slots
    def button1_clicked(self):
        print("Button1 clicked")

    def button2_clicked(self,data):
        print("Button2 clicked",data)

    def button_slided(self,data):
        print("slided to",data)