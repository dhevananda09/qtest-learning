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

from login import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():
    widget = Widget()

    assert widget.windowTitle() == "Login Form"


def test_valid_login():
    widget = Widget()

    QTest.keyClicks(
        widget.username,
        "admin"
    )

    QTest.keyClicks(
        widget.password,
        "1234"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "Success"


def test_invalid_password():
    widget = Widget()

    QTest.keyClicks(
        widget.username,
        "admin"
    )

    QTest.keyClicks(
        widget.password,
        "wrong"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "Failed"


def test_invalid_username():
    widget = Widget()

    QTest.keyClicks(
        widget.username,
        "user"
    )

    QTest.keyClicks(
        widget.password,
        "1234"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "Failed"


def test_empty_username():
    widget = Widget()

    QTest.keyClicks(
        widget.password,
        "1234"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "Failed"


def test_empty_password():
    widget = Widget()

    QTest.keyClicks(
        widget.username,
        "admin"
    )

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "Failed"


def test_both_fields_empty():
    widget = Widget()

    QTest.mouseClick(
        widget.button,
        Qt.LeftButton
    )

    assert widget.result.text() == "Failed"


def test_username_text():
    widget = Widget()

    QTest.keyClicks(
        widget.username,
        "Devuu"
    )

    assert widget.username.text() == "Devuu"


def test_password_text():
    widget = Widget()

    QTest.keyClicks(
        widget.password,
        "secret"
    )

    assert widget.password.text() == "secret"