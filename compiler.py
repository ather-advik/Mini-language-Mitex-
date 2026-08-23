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


class Compiler:

    def __init__(self):
        self.instructions = []
        self.functions = {}

    # ========================================
    # Emit instruction
    # ========================================

    def emit(self, instruction, argument=None):

        if argument is None:
            self.instructions.append(
                (instruction,)
            )
        else:
            self.instructions.append(
                (instruction, argument)
            )

    # ========================================
    # Compile node
    # ========================================

    def compile(self, node):

        # ------------------------------------
        # Block
        # ------------------------------------

        if isinstance(node, Block):

            for statement in node.statements:
                self.compile(statement)

            return

        # ------------------------------------
        # Number
        # ------------------------------------

        if isinstance(node, Number):

            self.emit(
                "PUSH",
                node.value
            )

            return

        # ------------------------------------
        # String
        # ------------------------------------

        if isinstance(node, String):

            self.emit(
                "PUSH",
                node.value
            )

            return

        # ------------------------------------
        # Boolean
        # ------------------------------------

        if isinstance(node, Boolean):

            self.emit(
                "PUSH",
                node.value
            )

            return

        # ------------------------------------
        # Variable
        # ------------------------------------

        if isinstance(node, Variable):

            self.emit(
                "LOAD",
                node.name
            )

            return

        # ------------------------------------
        # Let
        # ------------------------------------

        if isinstance(node, Let):

            self.compile(
                node.value
            )

            self.emit(
                "STORE",
                node.name
            )

            return

        # ------------------------------------
        # Print
        # ------------------------------------

        if isinstance(node, Print):

            self.compile(
                node.value
            )

            self.emit("PRINT")

            return

        # ------------------------------------
        # Binary
        # ------------------------------------

        if isinstance(node, Binary):

            self.compile(
                node.left
            )

            self.compile(
                node.right
            )

            operators = {
                "+": "ADD",
                "-": "SUB",
                "*": "MUL",
                "/": "DIV",
                ">": "GREATER",
                "<": "LESS",
            }

            if node.operator not in operators:

                raise RuntimeError(
                    f"Unknown operator: "
                    f"{node.operator}"
                )

            self.emit(
                operators[node.operator]
            )

            return

        # ------------------------------------
        # Function definition
        # ------------------------------------

        if isinstance(node, Function):

            function_compiler = Compiler()

            # Compile the function body
            function_compiler.compile(
                node.body
            )

            # Store parameter names
            parameters = []

            for parameter in node.parameters:

                parameters.append(
                    parameter[0]
                )

            # Add function information
            self.functions[node.name] = {
                "parameters": parameters,
                "instructions":
                    function_compiler.instructions,
            }

            return

        # ------------------------------------
        # Function call
        # ------------------------------------

        if isinstance(node, Call):

            for argument in node.arguments:

                self.compile(
                    argument
                )

            self.emit(
                "CALL",
                node.name
            )

            return

        # ------------------------------------
        # Return
        # ------------------------------------

        if isinstance(node, Return):

            self.compile(
                node.value
            )

            self.emit(
                "RETURN"
            )

            return

        # ------------------------------------
        # If
        # ------------------------------------

        if isinstance(node, If):

            self.compile(
                node.condition
            )

            jump_index = len(
                self.instructions
            )

            self.emit(
                "JUMP_IF_FALSE",
                None
            )

            self.compile(
                node.then_branch
            )

            if node.else_branch is not None:

                end_jump_index = len(
                    self.instructions
                )

                self.emit(
                    "JUMP",
                    None
                )

                else_start = len(
                    self.instructions
                )

                self.instructions[
                    jump_index
                ] = (
                    "JUMP_IF_FALSE",
                    else_start
                )

                self.compile(
                    node.else_branch
                )

                end = len(
                    self.instructions
                )

                self.instructions[
                    end_jump_index
                ] = (
                    "JUMP",
                    end
                )

            else:

                end = len(
                    self.instructions
                )

                self.instructions[
                    jump_index
                ] = (
                    "JUMP_IF_FALSE",
                    end
                )

            return

        # ------------------------------------
        # While
        # ------------------------------------

        if isinstance(node, While):

            loop_start = len(
                self.instructions
            )

            self.compile(
                node.condition
            )

            jump_index = len(
                self.instructions
            )

            self.emit(
                "JUMP_IF_FALSE",
                None
            )

            self.compile(
                node.body
            )

            self.emit(
                "JUMP",
                loop_start
            )

            loop_end = len(
                self.instructions
            )

            self.instructions[
                jump_index
            ] = (
                "JUMP_IF_FALSE",
                loop_end
            )

            return

        raise RuntimeError(
            f"Cannot compile node: {node}"
        )


def compile_program(tree):

    compiler = Compiler()

    compiler.compile(tree)

    return {
        "instructions":
            compiler.instructions,

        "functions":
            compiler.functions,
    }
