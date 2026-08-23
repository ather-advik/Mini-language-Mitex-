from lexer import tokenize
from parser import parse
from optimizer import optimize


def test_constant_folding():

    tokens = tokenize(
        "print(2 + 3)"
    )

    tree = parse(tokens)

    optimized = optimize(tree)

    assert optimized is not None


def test_constant_expression():

    tokens = tokenize(
        "print(2 + 3 * 4)"
    )

    tree = parse(tokens)

    optimized = optimize(tree)

    assert optimized is not None


def test_parentheses():

    tokens = tokenize(
        "print((2 + 3) * 4)"
    )

    tree = parse(tokens)

    optimized = optimize(tree)

    assert optimized is not None
