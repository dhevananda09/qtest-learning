from PySide6.QtWidgets import QWidget, QLineEdit, QHBoxLayout, QVBoxLayout, QLabel, QPushButton

class Widget(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("QLabel and QLineEdit")

        #A set of signals we can connect to
        label1 = QLabel("Fullname : ")
        self.full_name = QLineEdit()
        label2=QLabel("Lastname: ")
        self.last_name = QLineEdit()
        self.full_name.textChanged.connect(self.text_changed)#to change text we type in the full name character by character
        self.last_name.textChanged.connect(self.text_changed)#to change text we type in the full name character by character
        #self.line_edit.cursorPositionChanged.connect(self.cursor_position_changed)
        #self.line_edit.cursorPositionChanged.connect(self.cursor_position_changed)
       # self.line_edit.editingFinished.connect(self.editing_finished)
       # self.line_edit.returnPressed.connect(self.return_pressed)
       # self.line_edit.selectionChanged.connect(self.selection_changed)
     #self.line_edit.textEdited.connect(self.text_edited)





        self.button = QPushButton("Grab data")
        self.button.clicked.connect(self.button_clicked)
        self.text_holder_label = QLabel("I AM HERE")

        h_layout1 = QHBoxLayout()
        h_layout1.addWidget(label1)
        h_layout1.addWidget(self.full_name)

        h_layout2 = QHBoxLayout()
        h_layout2.addWidget(label2)
        h_layout2.addWidget(self.last_name)

        v_layout = QVBoxLayout()
        v_layout.addLayout(h_layout1)
        v_layout.addLayout(h_layout2)
        v_layout.addWidget(self.button)
        v_layout.addWidget(self.text_holder_label)


        self.setLayout(v_layout)

    #Slots
    def button_clicked(self):
        #print("Fullname : ",self.line_edit.text())
        self.text_holder_label.setText(self.full_name.text()+" "+self.last_name.text())#get whtaver is written in txt box only shows when user click grab data

    def text_changed(self):
        #print("Text  changed to ",self.line_edit.text())
        self.text_holder_label.setText(self.full_name.text()+" "+self.last_name.text())#This function runs whenever text changes.

    def cursor_position_changed(self,old,new):
        print("cursor old position : ",old," -new position : ",new)

    def editing_finished(self) : 
        print("Editing finished")

    def return_pressed(self):
        print("Return pressed")

    def selection_changed(self):
        print("Selection Changed : ",self.line_edit.selectedText())

    def text_edited(self,new_text) : 
        print("Text edited. New text : ",new_text)