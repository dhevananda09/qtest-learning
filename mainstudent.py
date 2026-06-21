import sys
from PySide6.QtWidgets import QApplication

from student_reg import Widget

app = QApplication(sys.argv)

window = Widget()
window.show()

sys.exit(app.exec())