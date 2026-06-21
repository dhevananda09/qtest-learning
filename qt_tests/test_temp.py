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

from temp import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():
    widget = Widget()

    assert widget.windowTitle() == "Temperature Converter"


def test_convert_zero():
    widget = Widget()

    QTest.keyClicks(
        widget.celsius,
        "0"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "32.0"


def test_convert_hundred():
    widget = Widget()

    QTest.keyClicks(
        widget.celsius,
        "100"                   #input
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "212.0"    #output


def test_convert_twentyfive():
    widget = Widget()

    QTest.keyClicks(
        widget.celsius,
        "25"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "77.0"


def test_input_text():
    widget = Widget()

    QTest.keyClicks(
        widget.celsius,
        "50"
    )

    assert widget.celsius.text() == "50"