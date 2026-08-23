from mini_ast import (
    Number,
    String,
    Boolean,
    Variable,
    Binary,
    Let,
    Print,
    Block,
    If,
    While,
    Function,
    Call,
    Return,
)


class Parser:

    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        return self.tokens[self.position]

    def advance(self):
        token = self.current()

        if self.position < len(self.tokens) - 1:
            self.position += 1

        return token

    def check(self, kind):
        return self.current().kind == kind

    def match(self, kind):
        if self.check(kind):
            self.advance()
            return True

        return False

    def expect(self, kind):
        if not self.check(kind):
            raise SyntaxError(
                f"Expected {kind}, "
                f"got {self.current().kind}"
            )

        return self.advance()

    def parse(self):

        statements = []

        while not self.check("EOF"):
            statements.append(
                self.statement()
            )

        return Block(statements)

    def statement(self):

        if self.match("LET"):
            return self.parse_let()

        if self.match("PRINT"):
            return self.parse_print()

        if self.match("IF"):
            return self.parse_if()

        if self.match("WHILE"):
            return self.parse_while()

        if self.match("FN"):
            return self.parse_function()

        if self.match("RETURN"):
            return self.parse_return()

        raise SyntaxError(
            f"Unexpected token: {self.current()}"
        )

    # --------------------------------
    # Type parsing
    # --------------------------------

    def parse_type(self):

        if self.match("TYPE_NUMBER"):
            return "number"

        if self.match("TYPE_STRING"):
            return "string"

        if self.match("TYPE_BOOLEAN"):
            return "boolean"

        raise SyntaxError(
            "Expected type"
        )

    # --------------------------------
    # let
    # --------------------------------

    def parse_let(self):

        name = self.expect(
            "IDENTIFIER"
        ).value

        declared_type = None

        if self.match("COLON"):
            declared_type = self.parse_type()

        self.expect("EQUALS")

        value = self.expression()

        return Let(
            name,
            value,
            declared_type
        )

    # --------------------------------
    # print
    # --------------------------------

    def parse_print(self):

        self.expect("LEFT_PAREN")

        value = self.expression()

        self.expect("RIGHT_PAREN")

        return Print(value)

    # --------------------------------
    # if
    # --------------------------------

    def parse_if(self):

        condition = self.expression()

        then_branch = self.parse_block()

        else_branch = None

        if self.match("ELSE"):
            else_branch = self.parse_block()

        return If(
            condition,
            then_branch,
            else_branch
        )

    # --------------------------------
    # while
    # --------------------------------

    def parse_while(self):

        condition = self.expression()

        body = self.parse_block()

        return While(
            condition,
            body
        )

    # --------------------------------
    # function
    # --------------------------------

    def parse_function(self):

        name = self.expect(
            "IDENTIFIER"
        ).value

        self.expect("LEFT_PAREN")

        parameters = []

        if not self.check("RIGHT_PAREN"):

            parameter_name = self.expect(
                "IDENTIFIER"
            ).value

            self.expect("COLON")

            parameter_type = self.parse_type()

            parameters.append(
                (
                    parameter_name,
                    parameter_type
                )
            )

            while self.match("COMMA"):

                parameter_name = self.expect(
                    "IDENTIFIER"
                ).value

                self.expect("COLON")

                parameter_type = self.parse_type()

                parameters.append(
                    (
                        parameter_name,
                        parameter_type
                    )
                )

        self.expect("RIGHT_PAREN")

        return_type = None

        if self.match("COLON"):
            return_type = self.parse_type()

        body = self.parse_block()

        return Function(
            name,
            parameters,
            body,
            return_type
        )

    # --------------------------------
    # return
    # --------------------------------

    def parse_return(self):

        value = self.expression()

        return Return(value)

    # --------------------------------
    # block
    # --------------------------------

    def parse_block(self):

        self.expect("LEFT_BRACE")

        statements = []

        while not self.check("RIGHT_BRACE"):

            if self.check("EOF"):
                raise SyntaxError(
                    "Expected '}' before EOF"
                )

            statements.append(
                self.statement()
            )

        self.expect("RIGHT_BRACE")

        return Block(statements)

    # --------------------------------
    # expressions
    # --------------------------------

    def expression(self):
        return self.comparison()

    def comparison(self):

        node = self.term()

        while True:

            if self.match("GREATER"):
                operator = ">"

            elif self.match("LESS"):
                operator = "<"

            else:
                break

            right = self.term()

            node = Binary(
                node,
                operator,
                right
            )

        return node

    def term(self):

        node = self.factor()

        while True:

            if self.match("PLUS"):
                operator = "+"

            elif self.match("MINUS"):
                operator = "-"

            else:
                break

            right = self.factor()

            node = Binary(
                node,
                operator,
                right
            )

        return node

    def factor(self):

        node = self.primary()

        while True:

            if self.match("STAR"):
                operator = "*"

            elif self.match("SLASH"):
                operator = "/"

            else:
                break

            right = self.primary()

            node = Binary(
                node,
                operator,
                right
            )

        return node

    def primary(self):

        if self.check("NUMBER"):
            return Number(
                self.advance().value
            )

        if self.check("STRING"):
            return String(
                self.advance().value
            )

        if self.match("TRUE"):
            return Boolean(True)

        if self.match("FALSE"):
            return Boolean(False)

        if self.check("IDENTIFIER"):

            name = self.advance().value

            if self.match("LEFT_PAREN"):

                arguments = []

                if not self.check(
                    "RIGHT_PAREN"
                ):

                    arguments.append(
                        self.expression()
                    )

                    while self.match("COMMA"):

                        arguments.append(
                            self.expression()
                        )

                self.expect(
                    "RIGHT_PAREN"
                )

                return Call(
                    name,
                    arguments
                )

            return Variable(name)

        if self.match("LEFT_PAREN"):

            node = self.expression()

            self.expect(
                "RIGHT_PAREN"
            )

            return node

        raise SyntaxError(
            f"Expected expression, "
            f"got {self.current()}"
        )


def parse(tokens):

    parser = Parser(tokens)

    return parser.parse()
