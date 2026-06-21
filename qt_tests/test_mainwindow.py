import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from mainwindow import MainWindow
from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_text_edit():

    window = MainWindow(app)

    QTest.keyClicks(
        window.text_edit,
        "Hello Devuu"
    )

    assert window.text_edit.toPlainText() == "Hello Devuu"