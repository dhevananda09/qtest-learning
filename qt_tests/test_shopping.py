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

from shopping_cart import Widget

app = QApplication.instance()

if app is None:
    app = QApplication([])


def test_window_title():

    widget = Widget()

    assert (
        widget.windowTitle()
        ==
        "Shopping Cart"
    )


def test_initial_total(): #total is initialised as zero

    widget = Widget()

    assert (
        widget.total_label.text()
        ==
        "Total: 0"
    )


def test_add_single_product():

    widget = Widget()

    QTest.keyClicks(
        widget.product_input,
        "Book"
    )

    QTest.keyClicks(
        widget.price_input,
        "100"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert widget.cart_list.count() == 1

    assert (
        widget.total_label.text()
        ==
        "Total: 100"
    )


def test_product_text(): #see if crct item is shown

    widget = Widget()

    QTest.keyClicks(
        widget.product_input,
        "Book"
    )

    QTest.keyClicks(
        widget.price_input,
        "100"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert (
        widget.cart_list.item(0).text()
        ==
        "Book - 100"
    )


def test_add_multiple_products():#can multiple products can done

    widget = Widget()

    products = [
        ("Book", "100"),
        ("Pen", "20"),
        ("Bag", "500")
    ]

    for product, price in products:

        QTest.keyClicks(
            widget.product_input,
            product
        )

        QTest.keyClicks(
            widget.price_input,
            price
        )

        QTest.mouseClick(
            widget.add_button,
            Qt.LeftButton
        )

    assert widget.cart_list.count() == 3


def test_total_calculation():

    widget = Widget()

    products = [
        ("Book", "100"),
        ("Pen", "20"),
        ("Bag", "500")
    ]

    for product, price in products:

        QTest.keyClicks(
            widget.product_input,
            product
        )

        QTest.keyClicks(
            widget.price_input,
            price
        )

        QTest.mouseClick(
            widget.add_button,
            Qt.LeftButton
        )

    assert (
        widget.total_label.text()
        ==
        "Total: 620"
    )


def test_input_cleared_after_add():#test input is cleared 

    widget = Widget()

    QTest.keyClicks(
        widget.product_input,
        "Book"
    )

    QTest.keyClicks(
        widget.price_input,
        "100"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert widget.product_input.text() == ""

    assert widget.price_input.text() == ""


def test_empty_product_not_added():#empty product cant be added

    widget = Widget()

    QTest.keyClicks(
        widget.price_input,
        "100"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert widget.cart_list.count() == 0


def test_total_after_two_products():

    widget = Widget()

    QTest.keyClicks(
        widget.product_input,
        "Book"
    )

    QTest.keyClicks(
        widget.price_input,
        "100"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    QTest.keyClicks(
        widget.product_input,
        "Pen"
    )

    QTest.keyClicks(
        widget.price_input,
        "20"
    )

    QTest.mouseClick(
        widget.add_button,
        Qt.LeftButton
    )

    assert (
        widget.total_label.text()
        ==
        "Total: 120"
    )