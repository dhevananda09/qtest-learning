import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(
            os.path.dirname(__file__),
            ".."
        )
    )
)

from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest
from PySide6.QtCore import Qt

from salary import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():

    widget = Widget()

    assert (
        widget.windowTitle()
        ==
        "Salary Calculator"
    )


def test_salary_input():

    widget = Widget()

    QTest.keyClicks(
        widget.salary_input,
        "10000"
    )

    assert (
        widget.salary_input.text()
        ==
        "10000"
    )


def test_calculate_salary():

    widget = Widget()

    QTest.keyClicks(
        widget.salary_input,
        "10000"
    )

    QTest.mouseClick(
        widget.calculate_button,
        Qt.LeftButton
    )

    assert (
        widget.net_salary_label.text()
        ==
        "Net Salary: 13000.0"
    )


def test_hra_calculation():

    widget = Widget()

    QTest.keyClicks(
        widget.salary_input,
        "10000"
    )

    QTest.mouseClick(
        widget.calculate_button,
        Qt.LeftButton
    )

    assert (
        widget.hra_label.text()
        ==
        "HRA: 2000.0"
    )


def test_bonus_calculation():

    widget = Widget()

    QTest.keyClicks(
        widget.salary_input,
        "10000"
    )

    QTest.mouseClick(
        widget.calculate_button,
        Qt.LeftButton
    )

    assert (
        widget.bonus_label.text()
        ==
        "Bonus: 1000.0"
    )


def test_salary_5000():

    widget = Widget()

    QTest.keyClicks(
        widget.salary_input,
        "5000"
    )

    QTest.mouseClick(
        widget.calculate_button,
        Qt.LeftButton
    )

    assert (
        widget.net_salary_label.text()
        ==
        "Net Salary: 6500.0"
    )


def test_salary_20000():

    widget = Widget()

    QTest.keyClicks(
        widget.salary_input,
        "20000"
    )

    QTest.mouseClick(
        widget.calculate_button,
        Qt.LeftButton
    )

    assert (
        widget.net_salary_label.text()
        ==
        "Net Salary: 26000.0"
    )