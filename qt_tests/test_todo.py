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

from todo import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():
    widget = Widget()

    assert widget.windowTitle() == "To Do List"


def test_add_single_task():
    widget = Widget()

    QTest.keyClicks(
        widget.task_input,
        "Study Qt"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert widget.task_list.count() == 1


def test_task_text():
    widget = Widget()

    QTest.keyClicks(
        widget.task_input,
        "Study Qt"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert (
        widget.task_list.item(0).text()
        ==
        "Study Qt"
    )


def test_add_multiple_tasks():
    widget = Widget()

    tasks = [
        "Study Qt",
        "Write Tests",
        "Submit Work"
    ]

    for task in tasks:

        QTest.keyClicks(
            widget.task_input,
            task
        )

        QTest.mouseClick(
            widget.add_button,
            Qt.LeftButton
        )

    assert widget.task_list.count() == 3


def test_input_cleared_after_add():
    widget = Widget()

    QTest.keyClicks(
        widget.task_input,
        "Study Qt"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert widget.task_input.text() == ""


def test_empty_task_not_added():
    widget = Widget()

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert widget.task_list.count() == 0    #no empty task added