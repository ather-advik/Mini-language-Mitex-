from lexer import tokenize


def test_numbers():

    tokens = tokenize(
        "123"
    )

    assert tokens[0].kind == "NUMBER"
    assert tokens[0].value == 123


def test_addition():

    tokens = tokenize(
        "2 + 3"
    )

    assert tokens[0].kind == "NUMBER"
    assert tokens[1].kind == "PLUS"
    assert tokens[2].kind == "NUMBER"


def test_let():

    tokens = tokenize(
        "let x = 10"
    )

    assert tokens[0].kind == "LET"
    assert tokens[1].kind == "IDENTIFIER"
    assert tokens[2].kind == "EQUALS"
    assert tokens[3].kind == "NUMBER"


def test_print():

    tokens = tokenize(
        "print(10)"
    )

    assert tokens[0].kind == "PRINT"
    assert tokens[1].kind == "LEFT_PAREN"
    assert tokens[2].kind == "NUMBER"
    assert tokens[3].kind == "RIGHT_PAREN"
