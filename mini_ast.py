class Number:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Number({self.value})"


class String:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"String({self.value})"


class Boolean:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Boolean({self.value})"


class Variable:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Variable({self.name})"


class Binary:
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

    def __repr__(self):
        return f"Binary({self.left}, {self.operator}, {self.right})"


class Let:
    def __init__(self, name, value, declared_type=None):
        self.name = name
        self.value = value
        self.declared_type = declared_type

    def __repr__(self):
        return (
            f"Let({self.name}, "
            f"{self.value}, "
            f"{self.declared_type})"
        )


class Print:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Print({self.value})"


class Block:
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        return f"Block({self.statements})"


class If:
    def __init__(self, condition, then_branch, else_branch=None):
        self.condition = condition
        self.then_branch = then_branch
        self.else_branch = else_branch

    def __repr__(self):
        return (
            f"If({self.condition}, "
            f"{self.then_branch}, "
            f"{self.else_branch})"
        )


class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body

    def __repr__(self):
        return f"While({self.condition}, {self.body})"


class Function:
    def __init__(
        self,
        name,
        parameters,
        body,
        return_type=None
    ):
        self.name = name
        self.parameters = parameters
        self.body = body
        self.return_type = return_type

    def __repr__(self):
        return (
            f"Function("
            f"{self.name}, "
            f"{self.parameters}, "
            f"{self.return_type}, "
            f"{self.body})"
        )


class Call:
    def __init__(self, name, arguments):
        self.name = name
        self.arguments = arguments

    def __repr__(self):
        return f"Call({self.name}, {self.arguments})"


class Return:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"Return({self.value})"
