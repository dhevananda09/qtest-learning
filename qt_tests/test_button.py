from PySide6.QtWidgets import QApplication, QPushButton
from PySide6.QtTest import QTest
from PySide6.QtCore import Qt

app = QApplication.instance()

if app is None:
    app = QApplication([])

clicked = False

def on_click():
    global clicked
    clicked = True

def test_button_click():
    global clicked

    button = QPushButton("Click Me")
    button.clicked.connect(on_click)

    QTest.mouseClick(button, Qt.LeftButton)

    assert clicked