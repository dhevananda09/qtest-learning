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

from atm import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():
    widget = Widget()

    assert widget.windowTitle() == "Mini ATM"


def test_initial_balance():
    widget = Widget()

    assert widget.balance == 1000  #check initial balance is 1000


def test_deposit():
    widget = Widget()

    QTest.keyClicks(
        widget.amount_input,
        "500"
    )

    QTest.mouseClick(
        widget.deposit_button,
        Qt.LeftButton
    )

    assert widget.balance == 1500

    assert (
        widget.message_label.text()
        ==
        "Deposit Successful"
    )


def test_withdraw():
    widget = Widget()

    QTest.keyClicks(
        widget.amount_input,
        "300"
    )

    QTest.mouseClick(
        widget.withdraw_button,
        Qt.LeftButton
    )

    assert widget.balance == 700

    assert (
        widget.message_label.text()
        ==
        "Withdrawal Successful"
    )


def test_insufficient_funds():
    widget = Widget()

    QTest.keyClicks(
        widget.amount_input,
        "5000"
    )

    QTest.mouseClick(
        widget.withdraw_button,
        Qt.LeftButton
    )

    assert widget.balance == 1000

    assert (
        widget.message_label.text()
        ==
        "Insufficient Funds"
    )


def test_multiple_deposits(): #see if deposit works
    widget = Widget()

    QTest.keyClicks(
        widget.amount_input,
        "100"
    )

    QTest.mouseClick(
        widget.deposit_button,
        Qt.LeftButton
    )

    widget.amount_input.clear()

    QTest.keyClicks(
        widget.amount_input,
        "200"
    )

    QTest.mouseClick(
        widget.deposit_button,
        Qt.LeftButton
    )

    assert widget.balance == 1300


def test_multiple_withdrawals(): # see if withdrawls work
    widget = Widget()

    QTest.keyClicks(
        widget.amount_input,
        "100"
    )

    QTest.mouseClick(
        widget.withdraw_button,
        Qt.LeftButton
    )

    widget.amount_input.clear()

    QTest.keyClicks(
        widget.amount_input,
        "200"
    )

    QTest.mouseClick(
        widget.withdraw_button,
        Qt.LeftButton
    )

    assert widget.balance == 700


def test_balance_label_updated():
    widget = Widget()

    QTest.keyClicks(
        widget.amount_input,
        "500"
    )

    QTest.mouseClick(
        widget.deposit_button,
        Qt.LeftButton
    )

    assert (
        widget.balance_label.text()
        ==
        "Balance: 1500"
    )  # see if label works crctly