import sys
import os

sys.path.append(
    os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..")
    )
)

from list import Widget
from PySide6.QtWidgets import QApplication

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_initial_item_count():#see initially how many items were there
    widget = Widget()

    assert widget.list_widget.count() == 3


def test_select_item():
    widget = Widget()

    widget.list_widget.setCurrentRow(1)

    assert widget.list_widget.currentItem().text() == "Two"


def test_add_item():#after  adding it wld be 4 items
    widget = Widget()

    widget.add_item()

    assert widget.list_widget.count() == 4


def test_delete_item():
    widget = Widget()

    widget.list_widget.setCurrentRow(0)

    widget.delete_item()

    assert widget.list_widget.count() == 2