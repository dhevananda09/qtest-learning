import sys
from PySide6.QtWidgets import QApplication

from salary import Widget

app = QApplication(sys.argv)

window = Widget()
window.show()

sys.exit(app.exec())