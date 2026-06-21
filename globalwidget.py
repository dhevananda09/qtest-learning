from PySide6.QtWidgets import QWidget,  QCheckBox, QHBoxLayout, QVBoxLayout, QGroupBox, QRadioButton, QPushButton,QButtonGroup

"""
| Widget       | Purpose                  |
| ------------ | ------------------------ |
| QWidget      | Main window              |
| QCheckBox    | Checkbox                 |
| QRadioButton | Radio button             |
| QGroupBox    | Creates a box with title |
| QVBoxLayout  | Vertical arrangement     |
| QHBoxLayout  | Horizontal arrangement   |
| QButtonGroup | Groups buttons together  |

"""

class Widget(QWidget):
    def __init__(self):
        super().__init__()
       
        self.setWindowTitle("QCheckBox and QRadioButton")

        #Checkboxes : operating system
        os = QGroupBox("Choose operating system")

        self.windows = QCheckBox("Windows")
        self.windows.toggled.connect(self.windows_box_toggled)#toggled vecha chechkox check cheythaalm illelem ee fucntion illathkond msg veruu ith oru signal slot aan

        self.linux = QCheckBox("Linux")
        self.linux.toggled.connect(self.linux_box_toggled)

        self.mac = QCheckBox("Mac")
        self.mac.toggled.connect(self.mac_box_toggled)

        os_layout = QVBoxLayout()
        os_layout.addWidget(self.windows)
        os_layout.addWidget(self.linux)
        os_layout.addWidget(self.mac)
        os.setLayout(os_layout)


        #Exclusive checkboxes : Drinks
        drinks = QGroupBox("Choose your drink")

        self.beer = QCheckBox("Beer")
        self.juice = QCheckBox("Juice")
        self.coffe = QCheckBox("Coffe")
        self.beer.setChecked(True)

        #exclusive means can choose only one....similar to radio button but by using this checkboxum onn choose chyya
        exclusive_button_group = QButtonGroup(self) # The self parent is needed here.
        exclusive_button_group.addButton(self.beer)
        exclusive_button_group.addButton(self.juice)
        exclusive_button_group.addButton(self.coffe)
        exclusive_button_group.setExclusive(True)

        drink_layout = QVBoxLayout()
        drink_layout.addWidget(self.beer)
        drink_layout.addWidget(self.juice)
        drink_layout.addWidget(self.coffe)
        drinks.setLayout(drink_layout)


        #Radio buttons : answers
        answers = QGroupBox("Choose Answer")
        self.answer_a = QRadioButton("A")
        self.answer_b = QRadioButton("B")
        self.answer_c = QRadioButton("C")
        self.answer_a.setChecked(True)
         
        """
 we r not adding
 exclusive_button_group = QButtonGroup(self) # The self parent is needed here.
        exclusive_button_group.addButton(beer)
        exclusive_button_group.addButton(juice)
        exclusive_button_group.addButton(coffe)
        exclusive_button_group.setExclusive(True) bcoz radio button ethelm onn select cheyyan avuu
"""

        answers_layout = QVBoxLayout()
        answers_layout.addWidget(self.answer_a)
        answers_layout.addWidget(self.answer_b)
        answers_layout.addWidget(self.answer_c)
        answers.setLayout(answers_layout)
 

        #same line os+drinks veru    
        h_layout = QHBoxLayout()
        h_layout.addWidget(os)
        h_layout.addWidget(drinks)
 
        #os+drinks(in h_loayout)thaazhe answers verum
        v_layout = QVBoxLayout()
        v_layout.addLayout(h_layout)
        v_layout.addWidget(answers)

        self.setLayout(v_layout)
  
    #function use cheyynuu coz os toggle cheyymbo msg aykkan namml type cheythirinn linux.toggled.connect(self.linux_box_toggled)

    def windows_box_toggled(self,checked): 
            if(checked):
                print("Windows box checked")
            else:
                print("Windows box unchecked")

    def linux_box_toggled(self,checked): 
            if(checked):
                print("Linux box checked")
            else:
                print("Linux box unchecked")

    def mac_box_toggled(self,checked): 
            if(checked):
                print("Mac box checked")
            else:
                print("Mac box unchecked")