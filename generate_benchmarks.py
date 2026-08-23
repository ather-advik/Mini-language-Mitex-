import random
import csv
import time

from lexer import tokenize
from parser import parse
from semantic import analyze
from optimizer import optimize
from compiler import compile_program
from vm import VirtualMachine


# ========================================
# Generate a random arithmetic expression
# ========================================

def generate_expression(length):

    expression = str(
        random.randint(1, 100)
    )

    operators = [
        "+",
        "-",
        "*"
    ]

    for _ in range(length):

        operator = random.choice(
            operators
        )

        number = random.randint(
            1,
            100
        )

        expression += (
            f" {operator} {number}"
        )

    return expression


# ========================================
# Compile source
# ========================================

def compile_source(
    source,
    use_optimizer
):

    tokens = tokenize(source)

    tree = parse(tokens)

    analyze(tree)

    if use_optimizer:

        tree = optimize(tree)

    program = compile_program(
        tree
    )

    return program


# ========================================
# Measure VM execution
# ========================================

def measure(
    program,
    repetitions=100
):

    start = time.perf_counter()

    for _ in range(repetitions):

        vm = VirtualMachine(
            program["functions"]
        )

        vm.run(
            program["instructions"]
        )

    end = time.perf_counter()

    return end - start


# ========================================
# Create CSV
# ========================================

with open(
    "research_results.csv",
    "w",
    newline=""
) as file:

    writer = csv.writer(file)

    writer.writerow([
        "expression_length",
        "unoptimized_instructions",
        "optimized_instructions",
        "unoptimized_time",
        "optimized_time",
        "speedup",
        "bytecode_reduction"
    ])

    # ------------------------------------
    # Generate many programs
    # ------------------------------------

    for length in range(1, 31):

        print(
            f"Testing expression length: "
            f"{length}"
        )

        for experiment in range(20):

            expression = (
                generate_expression(
                    length
                )
            )

            source = (
                f"print({expression})"
            )

            # ----------------------------
            # Unoptimized
            # ----------------------------

            unoptimized = compile_source(
                source,
                False
            )

            # ----------------------------
            # Optimized
            # ----------------------------

            optimized = compile_source(
                source,
                True
            )

            # ----------------------------
            # Instruction counts
            # ----------------------------

            unoptimized_size = len(
                unoptimized[
                    "instructions"
                ]
            )

            optimized_size = len(
                optimized[
                    "instructions"
                ]
            )

            # ----------------------------
            # Timing
            # ----------------------------

            unoptimized_time = measure(
                unoptimized
            )

            optimized_time = measure(
                optimized
            )

            # ----------------------------
            # Speedup
            # ----------------------------

            if optimized_time > 0:

                speedup = (
                    unoptimized_time
                    / optimized_time
                )

            else:

                speedup = 0

            # ----------------------------
            # Bytecode reduction
            # ----------------------------

            if unoptimized_size > 0:

                reduction = (
                    1
                    - (
                        optimized_size
                        / unoptimized_size
                    )
                ) * 100

            else:

                reduction = 0

            # ----------------------------
            # Save result
            # ----------------------------

            writer.writerow([
                length,
                unoptimized_size,
                optimized_size,
                f"{unoptimized_time:.8f}",
                f"{optimized_time:.8f}",
                f"{speedup:.4f}",
                f"{reduction:.2f}"
            ])


print()
print("=" * 60)
print("RESEARCH EXPERIMENT COMPLETE")
print("=" * 60)

print()
print(
    "Results saved to:"
)

print(
    "research_results.csv"
)
