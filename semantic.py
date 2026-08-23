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


class SemanticAnalyzer:

    def __init__(self):

        self.scopes = [{}]

        self.functions = {}

        self.inside_function = False

        self.current_return_type = None

    # --------------------------------
    # Scope
    # --------------------------------

    def enter_scope(self):
        self.scopes.append({})

    def exit_scope(self):
        self.scopes.pop()

    def define_variable(
        self,
        name,
        variable_type
    ):

        current = self.scopes[-1]

        if name in current:
            raise RuntimeError(
                f"Variable '{name}' "
                f"is already defined"
            )

        current[name] = variable_type

    def get_variable_type(self, name):

        for scope in reversed(self.scopes):

            if name in scope:
                return scope[name]

        raise RuntimeError(
            f"Variable '{name}' "
            f"is not defined"
        )

    # --------------------------------
    # Main analyzer
    # --------------------------------

    def analyze(self, node):

        if isinstance(node, Block):

            for statement in node.statements:
                self.analyze(statement)

            return

        # --------------------------------
        # LET
        # --------------------------------

        if isinstance(node, Let):

            actual_type = (
                self.check_expression(
                    node.value
                )
            )

            if node.declared_type is not None:

                if actual_type != node.declared_type:

                    raise RuntimeError(
                        f"Type mismatch: "
                        f"variable '{node.name}' "
                        f"expects "
                        f"{node.declared_type}, "
                        f"got {actual_type}"
                    )

                variable_type = (
                    node.declared_type
                )

            else:

                variable_type = actual_type

            self.define_variable(
                node.name,
                variable_type
            )

            return

        # --------------------------------
        # PRINT
        # --------------------------------

        if isinstance(node, Print):

            self.check_expression(
                node.value
            )

            return

        # --------------------------------
        # IF
        # --------------------------------

        if isinstance(node, If):

            condition_type = (
                self.check_expression(
                    node.condition
                )
            )

            if condition_type != "boolean":

                raise RuntimeError(
                    "If condition must be boolean"
                )

            self.enter_scope()

            self.analyze(
                node.then_branch
            )

            self.exit_scope()

            if node.else_branch is not None:

                self.enter_scope()

                self.analyze(
                    node.else_branch
                )

                self.exit_scope()

            return

        # --------------------------------
        # WHILE
        # --------------------------------

        if isinstance(node, While):

            condition_type = (
                self.check_expression(
                    node.condition
                )
            )

            if condition_type != "boolean":

                raise RuntimeError(
                    "While condition must be boolean"
                )

            self.enter_scope()

            self.analyze(node.body)

            self.exit_scope()

            return

        # --------------------------------
        # FUNCTION
        # --------------------------------

        if isinstance(node, Function):

            if node.name in self.functions:

                raise RuntimeError(
                    f"Function '{node.name}' "
                    f"is already defined"
                )

            self.functions[node.name] = node

            old_function_state = (
                self.inside_function
            )

            old_return_type = (
                self.current_return_type
            )

            self.inside_function = True

            self.current_return_type = (
                node.return_type
            )

            self.enter_scope()

            # Define typed parameters
            for parameter in node.parameters:

                parameter_name = parameter[0]
                parameter_type = parameter[1]

                self.define_variable(
                    parameter_name,
                    parameter_type
                )

            self.analyze(node.body)

            self.exit_scope()

            self.inside_function = (
                old_function_state
            )

            self.current_return_type = (
                old_return_type
            )

            return

        # --------------------------------
        # RETURN
        # --------------------------------

        if isinstance(node, Return):

            if not self.inside_function:

                raise RuntimeError(
                    "Return statement outside "
                    "of a function"
                )

            actual_type = (
                self.check_expression(
                    node.value
                )
            )

            if (
                self.current_return_type
                is not None
            ):

                if (
                    actual_type
                    != self.current_return_type
                ):

                    raise RuntimeError(
                        "Return type mismatch: "
                        f"expected "
                        f"{self.current_return_type}, "
                        f"got {actual_type}"
                    )

            return

        raise RuntimeError(
            f"Unknown AST node: {node}"
        )

    # --------------------------------
    # Expression types
    # --------------------------------

    def check_expression(self, node):

        if isinstance(node, Number):
            return "number"

        if isinstance(node, String):
            return "string"

        if isinstance(node, Boolean):
            return "boolean"

        if isinstance(node, Variable):

            return self.get_variable_type(
                node.name
            )

        # --------------------------------
        # Binary
        # --------------------------------

        if isinstance(node, Binary):

            left_type = (
                self.check_expression(
                    node.left
                )
            )

            right_type = (
                self.check_expression(
                    node.right
                )
            )

            if node.operator in (
                "+",
                "-",
                "*",
                "/"
            ):

                if (
                    left_type != "number"
                    or right_type != "number"
                ):

                    raise RuntimeError(
                        f"Operator "
                        f"'{node.operator}' "
                        f"requires numbers"
                    )

                return "number"

            if node.operator in (
                ">",
                "<"
            ):

                if (
                    left_type != "number"
                    or right_type != "number"
                ):

                    raise RuntimeError(
                        f"Operator "
                        f"'{node.operator}' "
                        f"requires numbers"
                    )

                return "boolean"

            raise RuntimeError(
                f"Unknown operator: "
                f"{node.operator}"
            )

        # --------------------------------
        # FUNCTION CALL
        # --------------------------------

        if isinstance(node, Call):

            if node.name not in self.functions:

                raise RuntimeError(
                    f"Function '{node.name}' "
                    f"is not defined"
                )

            function = self.functions[
                node.name
            ]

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

            for i in range(
                len(node.arguments)
            ):

                argument_type = (
                    self.check_expression(
                        node.arguments[i]
                    )
                )

                expected_type = (
                    function.parameters[i][1]
                )

                if (
                    argument_type
                    != expected_type
                ):

                    raise RuntimeError(
                        f"Argument "
                        f"{i + 1} of function "
                        f"'{node.name}' "
                        f"expects "
                        f"{expected_type}, "
                        f"got {argument_type}"
                    )

            if function.return_type is None:
                return "number"

            return function.return_type

        raise RuntimeError(
            f"Unknown expression: {node}"
        )


def analyze(node):

    analyzer = SemanticAnalyzer()

    analyzer.analyze(node)
