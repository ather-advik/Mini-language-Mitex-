from vm import VirtualMachine


def test_vm_can_route_output_to_sink():
    observed = []
    vm = VirtualMachine({}, output=observed.append)
    vm.run([("PUSH", 42), ("PRINT",)])
    assert observed == [42]


def test_vm_default_print_output_remains_compatible(capsys):
    vm = VirtualMachine({})
    vm.run([("PUSH", "normal output"), ("PRINT",)])
    assert capsys.readouterr().out == "normal output\n"
