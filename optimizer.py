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


class Optimizer:

    def optimize(self, node):

        # ====================================
        # Number
        # ====================================

        if isinstance(node, Number):
            return node

        # ====================================
        # String
        # ====================================

        if isinstance(node, String):
            return node

        # ====================================
        # Boolean
        # ====================================

        if isinstance(node, Boolean):
            return node

        # ====================================
        # Variable
        # ====================================

        if isinstance(node, Variable):
            return node

        # ====================================
        # Binary
        # ====================================

        if isinstance(node, Binary):

            left = self.optimize(node.left)

            right = self.optimize(node.right)

            # Only fold when BOTH sides
            # are compile-time constants.

            if (
                isinstance(left, Number)
                and isinstance(right, Number)
            ):

                return self.fold_constants(
                    left,
                    node.operator,
                    right
                )

            return Binary(
                left,
                node.operator,
                right
            )

        # ====================================
        # Let
        # ====================================

        if isinstance(node, Let):

            value = self.optimize(
                node.value
            )

            return Let(
                node.name,
                value,
                getattr(
                    node,
                    "type",
                    None
                )
            )

        # ====================================
        # Print
        # ====================================

        if isinstance(node, Print):

            value = self.optimize(
                node.value
            )

            return Print(value)

        # ====================================
        # Block
        # ====================================

        if isinstance(node, Block):

            statements = []

            for statement in node.statements:

                statements.append(
                    self.optimize(statement)
                )

            return Block(statements)

        # ====================================
        # If
        # ====================================

        if isinstance(node, If):

            condition = self.optimize(
                node.condition
            )

            then_branch = self.optimize(
                node.then_branch
            )

            else_branch = None

            if node.else_branch is not None:

                else_branch = self.optimize(
                    node.else_branch
                )

            return If(
                condition,
                then_branch,
                else_branch
            )

        # ====================================
        # While
        # ====================================

        if isinstance(node, While):

            condition = self.optimize(
                node.condition
            )

            body = self.optimize(
                node.body
            )

            return While(
                condition,
                body
            )

        # ====================================
        # Function
        # ====================================

        if isinstance(node, Function):

            body = self.optimize(
                node.body
            )

            return Function(
                node.name,
                node.parameters,
                body,
                getattr(
                    node,
                    "return_type",
                    None
                )
            )

        # ====================================
        # Function call
        # ====================================

        if isinstance(node, Call):

            arguments = []

            for argument in node.arguments:

                arguments.append(
                    self.optimize(argument)
                )

            return Call(
                node.name,
                arguments
            )

        # ====================================
        # Return
        # ====================================

        if isinstance(node, Return):

            value = self.optimize(
                node.value
            )

            return Return(value)

        raise RuntimeError(
            f"Cannot optimize node: {node}"
        )

    # ========================================
    # Constant folding
    # ========================================

    def fold_constants(
        self,
        left,
        operator,
        right
    ):

        a = left.value
        b = right.value

        if operator == "+":
            return Number(a + b)

        if operator == "-":
            return Number(a - b)

        if operator == "*":
            return Number(a * b)

        if operator == "/":
            return Number(a / b)

        if operator == ">":
            return Boolean(a > b)

        if operator == "<":
            return Boolean(a < b)

        return Binary(
            left,
            operator,
            right
        )


def optimize(tree):

    optimizer = Optimizer()

    return optimizer.optimize(tree)
