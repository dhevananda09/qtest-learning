import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from PySide6.QtWidgets import QApplication, QToolBar
from PySide6.QtTest import QTest
from unittest.mock import patch

from menu_msg import MainWindow

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():
    window = MainWindow(app)

    assert window.windowTitle() == "Custom MainWindow"  #test window title


def test_textedit_empty():
    window = MainWindow(app)

    assert window.text_edit.toPlainText() == "" #see editor is empty


def test_typing_text():
    window = MainWindow(app)

    QTest.keyClicks(
        window.text_edit,
        "Hello Devuu"
    )

    assert (
        window.text_edit.toPlainText()
        ==
        "Hello Devuu"                           # see if this can be typed
    )


def test_multiple_text():
    window = MainWindow(app)

    QTest.keyClicks(
        window.text_edit,
        "Hello"
    )

    QTest.keyClicks(
        window.text_edit,
        " Devuu"
    )

    assert (
        window.text_edit.toPlainText()
        ==
        "Hello Devuu"
    )


def test_toolbar_exists():
    window = MainWindow(app)

    toolbar = window.findChild(QToolBar)         #findchild()  se if it exiists

    assert toolbar is not None                   


def test_statusbar_exists():
    window = MainWindow(app)

    assert window.statusBar() is not None


def test_menubar_exists():
    window = MainWindow(app)

    assert window.menuBar() is not None


def test_status_message():
    window = MainWindow(app)

    window.toolbar_button_click()

    assert (
        window.statusBar().currentMessage()
        ==
        "Message from my app"
    )

