from vm import VirtualMachine


def test_vm_addition():

    instructions = [
        ("PUSH", 2),
        ("PUSH", 3),
        ("ADD",),
    ]

    vm = VirtualMachine({})

    vm.run(instructions)

    assert vm.stack[-1] == 5


def test_vm_multiplication():

    instructions = [
        ("PUSH", 4),
        ("PUSH", 5),
        ("MUL",),
    ]

    vm = VirtualMachine({})

    vm.run(instructions)

    assert vm.stack[-1] == 20


def test_vm_subtraction():

    instructions = [
        ("PUSH", 10),
        ("PUSH", 3),
        ("SUB",),
    ]

    vm = VirtualMachine({})

    vm.run(instructions)

    assert vm.stack[-1] == 7
