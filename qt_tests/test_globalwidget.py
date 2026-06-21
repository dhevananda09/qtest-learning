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

from globalwidget import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():#test the title of window is same
    widget = Widget()

    assert widget.windowTitle() == "QCheckBox and QRadioButton"


def test_windows_checkbox():#see if user can check all 3 buttons...can use @pytest.mark.parametrize also 
    widget = Widget()

    QTest.mouseClick(
        widget.windows,
        Qt.LeftButton
    )

    assert widget.windows.isChecked()


def test_linux_checkbox():
    widget = Widget()

    QTest.mouseClick(
        widget.linux,
        Qt.LeftButton
    )

    assert widget.linux.isChecked()


def test_mac_checkbox():
    widget = Widget()

    QTest.mouseClick(
        widget.mac,
        Qt.LeftButton
    )

    assert widget.mac.isChecked()


def test_default_drink():#see  if default drink is beer
    widget = Widget()

    assert widget.beer.isChecked()


def test_select_juice():
    widget = Widget()

    QTest.mouseClick(
        widget.juice,
        Qt.LeftButton
    )

    assert widget.juice.isChecked()#see juice is checked

    assert not widget.beer.isChecked() #see beer is not checked   only one drink can be selected coz its exclusive
    assert not widget.coffe.isChecked()

def test_select_coffee():
    widget = Widget()

    QTest.mouseClick(
        widget.coffe,
        Qt.LeftButton
    )

    assert widget.coffe.isChecked()

    assert not widget.beer.isChecked()
    assert not widget.juice.isChecked()


def test_default_answer():
    widget = Widget()

    assert widget.answer_a.isChecked()


def test_select_answer_b():
    widget = Widget()

    QTest.mouseClick(
        widget.answer_b,
        Qt.LeftButton
    )

    assert widget.answer_b.isChecked()

    assert not widget.answer_a.isChecked()


def test_select_answer_c():
    widget = Widget()

    QTest.mouseClick(
        widget.answer_c,
        Qt.LeftButton
    )

    assert widget.answer_c.isChecked()

    assert not widget.answer_a.isChecked()