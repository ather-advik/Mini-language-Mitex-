from lexer import tokenize
from parser import parse
from compiler import compile_program


def test_compile_addition():

    tokens = tokenize(
        "print(2 + 3)"
    )

    tree = parse(tokens)

    program = compile_program(
        tree
    )

    assert "instructions" in program


def test_compile_expression():

    tokens = tokenize(
        "print(2 * 3 + 4)"
    )

    tree = parse(tokens)

    program = compile_program(
        tree
    )

    assert len(
        program["instructions"]
    ) > 0
