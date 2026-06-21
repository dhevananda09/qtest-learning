from PySide6.QtWidgets import QApplication
from todo import Widget
import sys

app = QApplication(sys.argv)
window = Widget()
window.show()

app.exec()