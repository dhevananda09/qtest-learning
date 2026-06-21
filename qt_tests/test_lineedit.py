from PySide6.QtWidgets import QApplication, QLineEdit
from PySide6.QtTest import QTest

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_line_edit():

    line_edit = QLineEdit()

    QTest.keyClicks(
        line_edit,
        "Devuu"
    )

    assert line_edit.text() == "Devuu"