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


class ReturnSignal(Exception):

    def __init__(self, value):
        self.value = value


class Interpreter:

    def __init__(self):

        # Global variables
        self.variables = {}

        # Functions
        self.functions = {}

        # Stack of local scopes
        self.scopes = []

    # ========================================
    # Variable handling
    # ========================================

    def set_variable(self, name, value):

        if self.scopes:

            self.scopes[-1][name] = value

        else:

            self.variables[name] = value

    def get_variable(self, name):

        # Search local scopes first
        for scope in reversed(self.scopes):

            if name in scope:
                return scope[name]

        # Then search global variables
        if name in self.variables:
            return self.variables[name]

        raise RuntimeError(
            f"Variable '{name}' is not defined"
        )

    # ========================================
    # Execute statements
    # ========================================

    def execute(self, node):

        # ------------------------------------
        # Block
        # ------------------------------------

        if isinstance(node, Block):

            for statement in node.statements:
                self.execute(statement)

            return

        # ------------------------------------
        # Let
        # ------------------------------------

        if isinstance(node, Let):

            value = self.evaluate(
                node.value
            )

            self.set_variable(
                node.name,
                value
            )

            return

        # ------------------------------------
        # Print
        # ------------------------------------

        if isinstance(node, Print):

            value = self.evaluate(
                node.value
            )

            print(value)

            return

        # ------------------------------------
        # Function definition
        # ------------------------------------

        if isinstance(node, Function):

            self.functions[node.name] = node

            return

        # ------------------------------------
        # Return
        # ------------------------------------

        if isinstance(node, Return):

            value = self.evaluate(
                node.value
            )

            raise ReturnSignal(value)

        # ------------------------------------
        # If
        # ------------------------------------

        if isinstance(node, If):

            condition = self.evaluate(
                node.condition
            )

            if condition:

                self.execute(
                    node.then_branch
                )

            elif node.else_branch is not None:

                self.execute(
                    node.else_branch
                )

            return

        # ------------------------------------
        # While
        # ------------------------------------

        if isinstance(node, While):

            while self.evaluate(
                node.condition
            ):

                self.execute(
                    node.body
                )

            return

        raise RuntimeError(
            f"Unknown statement: {node}"
        )

    # ========================================
    # Evaluate expressions
    # ========================================

    def evaluate(self, node):

        # ------------------------------------
        # Number
        # ------------------------------------

        if isinstance(node, Number):

            return node.value

        # ------------------------------------
        # String
        # ------------------------------------

        if isinstance(node, String):

            return node.value

        # ------------------------------------
        # Boolean
        # ------------------------------------

        if isinstance(node, Boolean):

            return node.value

        # ------------------------------------
        # Variable
        # ------------------------------------

        if isinstance(node, Variable):

            return self.get_variable(
                node.name
            )

        # ------------------------------------
        # Binary expression
        # ------------------------------------

        if isinstance(node, Binary):

            left = self.evaluate(
                node.left
            )

            right = self.evaluate(
                node.right
            )

            if node.operator == "+":

                return left + right

            if node.operator == "-":

                return left - right

            if node.operator == "*":

                return left * right

            if node.operator == "/":

                return left / right

            if node.operator == ">":

                return left > right

            if node.operator == "<":

                return left < right

            raise RuntimeError(
                f"Unknown operator: "
                f"{node.operator}"
            )

        # ------------------------------------
        # Function call
        # ------------------------------------

        if isinstance(node, Call):

            return self.call_function(
                node
            )

        raise RuntimeError(
            f"Unknown expression: {node}"
        )

    # ========================================
    # Function calls
    # ========================================

    def call_function(self, node):

        if node.name not in self.functions:

            raise RuntimeError(
                f"Function '{node.name}' "
                f"is not defined"
            )

        function = self.functions[
            node.name
        ]

        # Check argument count
        if len(node.arguments) != len(
            function.parameters
        ):

            raise RuntimeError(
                f"Function '{node.name}' "
                f"expects "
                f"{len(function.parameters)} "
                f"arguments, got "
                f"{len(node.arguments)}"
            )

        # Evaluate arguments BEFORE
        # creating the function scope.
        arguments = []

        for argument in node.arguments:

            value = self.evaluate(
                argument
            )

            arguments.append(value)

        # Create a new local scope
        local_scope = {}

        # Put parameters into local scope
        for i in range(
            len(function.parameters)
        ):

            parameter_name = (
                function.parameters[i][0]
            )

            local_scope[
                parameter_name
            ] = arguments[i]

        # Add the scope
        self.scopes.append(
            local_scope
        )

        try:

            self.execute(
                function.body
            )

        except ReturnSignal as signal:

            return signal.value

        finally:

            self.scopes.pop()

        # Function without return
        return None


def execute(tree):

    interpreter = Interpreter()

    interpreter.execute(tree)
