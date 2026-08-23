from lexer import tokenize
from parser import parse


def test_addition():

    tokens = tokenize(
        "print(2 + 3)"
    )

    tree = parse(tokens)

    assert tree is not None


def test_precedence():

    tokens = tokenize(
        "print(2 + 3 * 4)"
    )

    tree = parse(tokens)

    assert tree is not None


def test_parentheses():

    tokens = tokenize(
        "print((2 + 3) * 4)"
    )

    tree = parse(tokens)

    assert tree is not None


def test_variable():

    tokens = tokenize(
        """
        let x: number = 10
        print(x)
        """
    )

    tree = parse(tokens)

    assert tree is not None
