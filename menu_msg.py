from PySide6.QtCore import QSize
from PySide6.QtGui import QAction,QIcon
from PySide6.QtWidgets import QMainWindow,QToolBar,QPushButton,QStatusBar,QTextEdit,QMessageBox


class MainWindow(QMainWindow):
    def __init__(self, app):
        super().__init__()
        self.app = app #declare an app member this app is from our mainw.py one
        self.setWindowTitle("Custom MainWindow")


        self.text_edit = QTextEdit()
        self.setCentralWidget(self.text_edit)

        #Menubar and menus
        menu_bar = self.menuBar()
        file_menu = menu_bar.addMenu("File")
        
        save_action=file_menu.addAction("Save")
        #its a command lyk save
        quit_action = file_menu.addAction("Quit")
        quit_action.triggered.connect(self.quit_app) #we r using triggered because it belongs to an action 
        


        edit_menu =menu_bar.addMenu("Edit")

        copy_action =edit_menu.addAction("Copy")
        copy_action.triggered.connect(self.text_edit.copy)

        edit_menu.addAction("Cut")
        paste_action=edit_menu.addAction("Paste")
        paste_action.triggered.connect(self.text_edit.paste)
        
        undo_action = edit_menu.addAction("Undo")
        undo_action.triggered.connect(self.text_edit.undo)

        redo_action = edit_menu.addAction("Redo")
        redo_action.triggered.connect(self.text_edit.redo)
        #A bunch of other menu options just for the fun of it
        menu_bar.addMenu("Window")
        menu_bar.addMenu("Setting")
        menu_bar.addMenu("Help")



        #Working with toolbars
        toolbar = QToolBar("My main toolbar")
        toolbar.setIconSize(QSize(16, 16))
        self.addToolBar(toolbar)

        #Add the quit action to the toolbar
        toolbar.addAction(quit_action)

        add_student_action = QAction("Add Student", self)
        add_student_action.triggered.connect(self.add_student)
        toolbar.addAction(add_student_action)

        action2 = QAction(QIcon("start.png"), "Some other action", self)
        action2.setStatusTip("Status message for some other action")#this msg wld be shown down when mouse hovers over it
        action2.triggered.connect(self.toolbar_button_click)
        #action2.setCheckable(True)
        toolbar.addAction(action2)

        toolbar.addSeparator()#add a divinding line |

        button=QPushButton("Click here")
        toolbar.addWidget(button)
        button.clicked.connect(self.button_click)


        # Working with status bars
        self.setStatusBar(QStatusBar(self))#ettavum thazhathe bhaagam



    def button1_clicked(self):
        print("Clicked on the button")
    def quit_app(self):
        ret = QMessageBox.question(self,"Exit",
                                        "Are u sure u wnt to quit?",
                                        QMessageBox.Ok | QMessageBox.Cancel)
        if ret == QMessageBox.Ok : 
            self.app.quit()
        else : 
            print ("User chose Cancel")

    def add_student(self):
        QMessageBox.information(
        self,
        "Student",
        "Student added successfully!"
    )

    def toolbar_button_click(self):
        self.statusBar().showMessage("Message from my app",3000)#shows at the bottom when we click it

    def button_click(self):
        print("this button was clicked by user")