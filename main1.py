from PySide6.QtWidgets import QApplication

from butten_holder import ButtonHolder


import sys

app = QApplication(sys.argv)

window = ButtonHolder()
window.show()

app.exec()