import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)
from PySide6.QtWidgets import QApplication
from combobox import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_combobox_default_value():

    widget = Widget()

    assert widget.combo_box.currentText() == "Earth"


def test_combobox_change_value():

    widget = Widget()

    widget.combo_box.setCurrentIndex(3)

    assert widget.combo_box.currentText() == "Mars"