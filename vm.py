class ReturnSignal(Exception):

    def __init__(self, value):
        self.value = value


class Frame:

    def __init__(self, instructions, variables=None):

        self.instructions = instructions

        self.ip = 0

        self.variables = (
            variables
            if variables is not None
            else {}
        )


class VirtualMachine:

    def __init__(self, functions=None, output=print):

        self.stack = []

        self.functions = (
            functions
            if functions is not None
            else {}
        )

        # Keep ordinary program output unchanged, while allowing benchmarks
        # and embedding callers to provide a controlled output sink.
        self.output = output

        self.frames = []

        self.variables = {}

    # ========================================
    # Variable lookup
    # ========================================

    def get_variable(self, name):

        # Look in current frame
        if self.frames:

            frame = self.frames[-1]

            if name in frame.variables:

                return frame.variables[name]

        # Look in global variables
        if name in self.variables:

            return self.variables[name]

        raise RuntimeError(
            f"Variable '{name}' is not defined"
        )

    # ========================================
    # Variable storage
    # ========================================

    def set_variable(self, name, value):

        if self.frames:

            self.frames[
                -1
            ].variables[name] = value

        else:

            self.variables[name] = value

    # ========================================
    # Run program
    # ========================================

    def run(self, instructions):

        frame = Frame(
            instructions
        )

        self.frames.append(frame)

        try:

            while frame.ip < len(
                frame.instructions
            ):

                instruction = (
                    frame.instructions[
                        frame.ip
                    ]
                )

                operation = instruction[0]

                # ----------------------------
                # PUSH
                # ----------------------------

                if operation == "PUSH":

                    value = instruction[1]

                    self.stack.append(value)

                # ----------------------------
                # LOAD
                # ----------------------------

                elif operation == "LOAD":

                    name = instruction[1]

                    value = self.get_variable(
                        name
                    )

                    self.stack.append(value)

                # ----------------------------
                # STORE
                # ----------------------------

                elif operation == "STORE":

                    name = instruction[1]

                    value = self.stack.pop()

                    self.set_variable(
                        name,
                        value
                    )

                # ----------------------------
                # ADD
                # ----------------------------

                elif operation == "ADD":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left + right
                    )

                # ----------------------------
                # SUB
                # ----------------------------

                elif operation == "SUB":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left - right
                    )

                # ----------------------------
                # MUL
                # ----------------------------

                elif operation == "MUL":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left * right
                    )

                # ----------------------------
                # DIV
                # ----------------------------

                elif operation == "DIV":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left / right
                    )

                # ----------------------------
                # GREATER
                # ----------------------------

                elif operation == "GREATER":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left > right
                    )

                # ----------------------------
                # LESS
                # ----------------------------

                elif operation == "LESS":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left < right
                    )

                # ----------------------------
                # PRINT
                # ----------------------------

                elif operation == "PRINT":

                    value = self.stack.pop()

                    self.output(value)

                # ----------------------------
                # JUMP
                # ----------------------------

                elif operation == "JUMP":

                    frame.ip = instruction[1]

                    continue

                # ----------------------------
                # JUMP IF FALSE
                # ----------------------------

                elif operation == "JUMP_IF_FALSE":

                    target = instruction[1]

                    condition = self.stack.pop()

                    if not condition:

                        frame.ip = target

                        continue

                # ----------------------------
                # CALL
                # ----------------------------

                elif operation == "CALL":

                    function_name = (
                        instruction[1]
                    )

                    self.call_function(
                        function_name
                    )

                # ----------------------------
                # RETURN
                # ----------------------------

                elif operation == "RETURN":

                    value = self.stack.pop()

                    raise ReturnSignal(
                        value
                    )

                # ----------------------------
                # Unknown instruction
                # ----------------------------

                else:

                    raise RuntimeError(
                        f"Unknown instruction: "
                        f"{operation}"
                    )

                frame.ip += 1

        except ReturnSignal as signal:

            self.frames.pop()

            self.stack.append(
                signal.value
            )

            return signal.value

        self.frames.pop()

        return None

    # ========================================
    # Function call
    # ========================================

    def call_function(self, name):

        if name not in self.functions:

            raise RuntimeError(
                f"Function '{name}' "
                f"is not defined"
            )

        function = self.functions[name]

        parameters = function[
            "parameters"
        ]

        instructions = function[
            "instructions"
        ]

        # ------------------------------------
        # Get arguments from stack
        # ------------------------------------

        arguments = []

        for _ in range(
            len(parameters)
        ):

            arguments.insert(
                0,
                self.stack.pop()
            )

        # ------------------------------------
        # Create local variables
        # ------------------------------------

        local_variables = {}

        for i in range(
            len(parameters)
        ):

            local_variables[
                parameters[i]
            ] = arguments[i]

        # ------------------------------------
        # Create function frame
        # ------------------------------------

        frame = Frame(
            instructions,
            local_variables
        )

        self.frames.append(frame)

        try:

            while frame.ip < len(
                frame.instructions
            ):

                instruction = (
                    frame.instructions[
                        frame.ip
                    ]
                )

                operation = instruction[0]

                # PUSH
                if operation == "PUSH":

                    self.stack.append(
                        instruction[1]
                    )

                # LOAD
                elif operation == "LOAD":

                    name = instruction[1]

                    value = self.get_variable(
                        name
                    )

                    self.stack.append(
                        value
                    )

                # STORE
                elif operation == "STORE":

                    name = instruction[1]

                    value = self.stack.pop()

                    frame.variables[
                        name
                    ] = value

                # ADD
                elif operation == "ADD":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left + right
                    )

                # SUB
                elif operation == "SUB":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left - right
                    )

                # MUL
                elif operation == "MUL":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left * right
                    )

                # DIV
                elif operation == "DIV":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left / right
                    )

                # GREATER
                elif operation == "GREATER":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left > right
                    )

                # LESS
                elif operation == "LESS":

                    right = self.stack.pop()

                    left = self.stack.pop()

                    self.stack.append(
                        left < right
                    )

                # PRINT
                elif operation == "PRINT":

                    value = self.stack.pop()

                    print(value)

                # JUMP
                elif operation == "JUMP":

                    frame.ip = instruction[1]

                    continue

                # JUMP IF FALSE
                elif operation == "JUMP_IF_FALSE":

                    target = instruction[1]

                    condition = self.stack.pop()

                    if not condition:

                        frame.ip = target

                        continue

                # CALL
                elif operation == "CALL":

                    self.call_function(
                        instruction[1]
                    )

                # RETURN
                elif operation == "RETURN":

                    value = self.stack.pop()

                    self.frames.pop()

                    self.stack.append(
                        value
                    )

                    return value

                else:

                    raise RuntimeError(
                        f"Unknown instruction: "
                        f"{operation}"
                    )

                frame.ip += 1

        except Exception:

            if self.frames and (
                self.frames[-1] is frame
            ):

                self.frames.pop()

            raise

        # Function ended without return

        self.frames.pop()

        self.stack.append(None)

        return None


def run(program):

    vm = VirtualMachine(
        program["functions"]
    )

    vm.run(
        program["instructions"]
    )
