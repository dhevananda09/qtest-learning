import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from PySide6.QtWidgets import QApplication
from PySide6.QtTest import QTest

from qtextedit import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():
    widget = Widget()

    assert widget.windowTitle() == "QTextEdit Demo"


def test_textedit_empty():
    widget = Widget()

    assert widget.text_edit.toPlainText() == ""


def test_typing_text():
    widget = Widget()

    QTest.keyClicks(
        widget.text_edit,
        "Hello Devuu"
    )

    assert (
        widget.text_edit.toPlainText()
        ==
        "Hello Devuu"
    )


def test_set_plain_text():
    widget = Widget()

    widget.set_plain_text()

    assert len(
        widget.text_edit.toPlainText()
    ) > 0


def test_clear_text(): #to see if text is removed
    widget = Widget()

    widget.set_plain_text()

    widget.text_edit.clear()

    assert widget.text_edit.toPlainText() == ""


def test_set_html(): #see if html txt is loaded
    widget = Widget()

    widget.set_html()

    text = widget.text_edit.toPlainText()

    assert "Kigali Districts" in text


def test_html_contains_district(): #see gasabo word is in html
    widget = Widget()

    widget.set_html()

    text = widget.text_edit.toPlainText()

    assert "Gasabo" in text


def test_all_districts_present(): # see if all districts is present
    widget = Widget()

    widget.set_html()

    text = widget.text_edit.toPlainText()

    assert "Gasabo" in text
    assert "Nyarugenge" in text
    assert "Kicukiro" in text


def test_undo():
    widget = Widget()

    QTest.keyClicks(
        widget.text_edit,
        "Hello"
    )

    widget.text_edit.undo()

    assert widget.text_edit.toPlainText() == ""


def test_redo():
    widget = Widget()

    QTest.keyClicks(
        widget.text_edit,
        "Hello"
    )

    widget.text_edit.undo()

    widget.text_edit.redo()

    assert widget.text_edit.toPlainText() == "Hello"