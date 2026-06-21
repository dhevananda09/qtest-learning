import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)
from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest
from PySide6.QtCore import Qt

from Qline import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_grab_data():

    widget = Widget()

    QTest.keyClicks(
        widget.full_name,
        "Devananda"
    )

    QTest.keyClicks(
        widget.last_name,
        "TV"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.text_holder_label.text() == "Devananda TV"