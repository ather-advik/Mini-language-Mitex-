class Token:
    def __init__(self, kind, value):
        self.kind = kind
        self.value = value

    def __repr__(self):
        return f"Token({self.kind}, {self.value})"


def tokenize(source):
    tokens = []

    i = 0

    while i < len(source):
        char = source[i]

        # Whitespace
        if char.isspace():
            i += 1
            continue

        # Strings
        if char == '"':
            i += 1

            value = ""

            while i < len(source) and source[i] != '"':
                value += source[i]
                i += 1

            if i >= len(source):
                raise SyntaxError(
                    "Unterminated string"
                )

            i += 1

            tokens.append(
                Token("STRING", value)
            )

            continue

        # Numbers
        if char.isdigit():
            number = ""

            while (
                i < len(source)
                and source[i].isdigit()
            ):
                number += source[i]
                i += 1

            tokens.append(
                Token("NUMBER", int(number))
            )

            continue

        # Identifiers and keywords
        if char.isalpha() or char == "_":

            word = ""

            while (
                i < len(source)
                and (
                    source[i].isalnum()
                    or source[i] == "_"
                )
            ):
                word += source[i]
                i += 1

            if word == "let":
                tokens.append(
                    Token("LET", word)
                )

            elif word == "print":
                tokens.append(
                    Token("PRINT", word)
                )

            elif word == "if":
                tokens.append(
                    Token("IF", word)
                )

            elif word == "else":
                tokens.append(
                    Token("ELSE", word)
                )

            elif word == "while":
                tokens.append(
                    Token("WHILE", word)
                )

            elif word == "fn":
                tokens.append(
                    Token("FN", word)
                )

            elif word == "return":
                tokens.append(
                    Token("RETURN", word)
                )

            elif word == "true":
                tokens.append(
                    Token("TRUE", True)
                )

            elif word == "false":
                tokens.append(
                    Token("FALSE", False)
                )

            elif word == "number":
                tokens.append(
                    Token("TYPE_NUMBER", word)
                )

            elif word == "string":
                tokens.append(
                    Token("TYPE_STRING", word)
                )

            elif word == "boolean":
                tokens.append(
                    Token("TYPE_BOOLEAN", word)
                )

            else:
                tokens.append(
                    Token(
                        "IDENTIFIER",
                        word
                    )
                )

            continue

        # Operators
        if char == "+":
            tokens.append(Token("PLUS", "+"))
            i += 1
            continue

        if char == "-":
            tokens.append(Token("MINUS", "-"))
            i += 1
            continue

        if char == "*":
            tokens.append(Token("STAR", "*"))
            i += 1
            continue

        if char == "/":
            tokens.append(Token("SLASH", "/"))
            i += 1
            continue

        if char == "=":
            tokens.append(Token("EQUALS", "="))
            i += 1
            continue

        if char == ">":
            tokens.append(Token("GREATER", ">"))
            i += 1
            continue

        if char == "<":
            tokens.append(Token("LESS", "<"))
            i += 1
            continue

        # Colon
        if char == ":":
            tokens.append(Token("COLON", ":"))
            i += 1
            continue

        # Parentheses
        if char == "(":
            tokens.append(
                Token("LEFT_PAREN", "(")
            )
            i += 1
            continue

        if char == ")":
            tokens.append(
                Token("RIGHT_PAREN", ")")
            )
            i += 1
            continue

        # Braces
        if char == "{":
            tokens.append(
                Token("LEFT_BRACE", "{")
            )
            i += 1
            continue

        if char == "}":
            tokens.append(
                Token("RIGHT_BRACE", "}")
            )
            i += 1
            continue

        # Comma
        if char == ",":
            tokens.append(
                Token("COMMA", ",")
            )
            i += 1
            continue

        raise SyntaxError(
            f"Unknown character: {char}"
        )

    tokens.append(
        Token("EOF", "")
    )

    return tokens
