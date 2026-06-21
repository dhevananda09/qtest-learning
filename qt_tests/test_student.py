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

from student_reg import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():

    widget = Widget()

    assert (
        widget.windowTitle()
        ==
        "Student Registration"
    )


def test_valid_registration():

    widget = Widget()

    QTest.keyClicks(
        widget.name_input,
        "Devuu"
    )

    QTest.keyClicks(
        widget.roll_input,
        "101"
    )

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert (
        widget.status_label.text()
        ==
        "Student Registered"
    )


def test_student_added_to_list():

    widget = Widget()

    QTest.keyClicks(
        widget.name_input,
        "Devuu"
    )

    QTest.keyClicks(
        widget.roll_input,
        "101"
    )

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert (
        widget.student_list.item(0).text()
        ==
        "101 - Devuu"
    )


def test_list_count():

    widget = Widget()

    QTest.keyClicks(
        widget.name_input,
        "Devuu"
    )

    QTest.keyClicks(
        widget.roll_input,
        "101"
    )

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert widget.student_list.count() == 1


def test_empty_name():

    widget = Widget()

    QTest.keyClicks(
        widget.roll_input,
        "101"
    )

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert (
        widget.status_label.text()
        ==
        "Please fill all fields"
    )


def test_empty_roll_number():

    widget = Widget()

    QTest.keyClicks(
        widget.name_input,
        "Devuu"
    )

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert (
        widget.status_label.text()
        ==
        "Please fill all fields"
    )


def test_both_fields_empty():

    widget = Widget()

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert (
        widget.status_label.text()
        ==
        "Please fill all fields"
    )


def test_multiple_students():

    widget = Widget()

    students = [
        ("101", "Devuu"),
        ("102", "Manoj"),
        ("103", "Hari")
    ]

    for roll, name in students:

        QTest.keyClicks(
            widget.name_input,
            name
        )

        QTest.keyClicks(
            widget.roll_input,
            roll
        )

        QTest.mouseClick(
            widget.register_button,
            Qt.LeftButton
        )

    assert widget.student_list.count() == 3


def test_inputs_cleared_after_registration():

    widget = Widget()

    QTest.keyClicks(
        widget.name_input,
        "Devuu"
    )

    QTest.keyClicks(
        widget.roll_input,
        "101"
    )

    QTest.mouseClick(
        widget.register_button,
        Qt.LeftButton
    )

    assert widget.name_input.text() == ""

    assert widget.roll_input.text() == ""


def test_last_student_added():

    widget = Widget()

    students = [
        ("101", "Devuu"),
        ("102", "Manoj"),
        ("103", "Hari")
    ]

    for roll, name in students:

        QTest.keyClicks(
            widget.name_input,
            name
        )

        QTest.keyClicks(
            widget.roll_input,
            roll
        )

        QTest.mouseClick(
            widget.register_button,
            Qt.LeftButton
        )

    assert (
        widget.student_list.item(2).text()
        ==
        "103 - Hari"
    )