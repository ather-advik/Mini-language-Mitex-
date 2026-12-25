import time
import csv

from lexer import tokenize
from parser import parse
from semantic import analyze
from optimizer import optimize
from compiler import compile_program
from vm import VirtualMachine


# ========================================
# Compile source code
# ========================================

def compile_source(source, use_optimizer):

    tokens = tokenize(source)

    tree = parse(tokens)

    analyze(tree)

    if use_optimizer:

        tree = optimize(tree)

    program = compile_program(tree)

    return program


# ========================================
# Measure execution time
# ========================================

def measure(program, repetitions=1000):

    start = time.perf_counter()

    for _ in range(repetitions):

        # Exclude terminal I/O from execution-time measurements. The VM's
        # default output remains print for normal program execution.
        vm = VirtualMachine(
            program["functions"],
            output=lambda _value: None,
        )

        vm.run(
            program["instructions"]
        )

    end = time.perf_counter()

    return end - start


# ========================================
# Programs to test
# ========================================

programs = [

    (
        "small",
        """
        print(2 + 3)
        """
    ),

    (
        "medium",
        """
        print(
            2 + 3 * 4
        )
        """
    ),

    (
        "large",
        """
        print(
            2 + 3 * 4
            + 5 * 6
            + 7 * 8
            + 9 * 10
        )
        """
    ),

    (
        "larger",
        """
        print(
            (2 + 3) * 4
            + (5 + 6) * 7
            + (8 + 9) * 10
            + (11 + 12) * 13
        )
        """
    ),

]


# ========================================
# CSV file
# ========================================

csv_file = open(
    "benchmark_results.csv",
    "w",
    newline=""
)

writer = csv.writer(csv_file)


writer.writerow([
    "program",
    "unoptimized_instructions",
    "optimized_instructions",
    "unoptimized_time",
    "optimized_time",
    "speedup",
    "bytecode_reduction"
])


# ========================================
# Run benchmarks
# ========================================

print("=" * 60)
print("BENCHMARK RESULTS")
print("=" * 60)


for name, source in programs:

    print()
    print(
        f"Testing: {name}"
    )

    # ------------------------------------
    # Compile without optimization
    # ------------------------------------

    unoptimized = compile_source(
        source,
        False
    )

    # ------------------------------------
    # Compile with optimization
    # ------------------------------------

    optimized = compile_source(
        source,
        True
    )

    # ------------------------------------
    # Instruction counts
    # ------------------------------------

    unoptimized_size = len(
        unoptimized["instructions"]
    )

    optimized_size = len(
        optimized["instructions"]
    )

    # ------------------------------------
    # Execution times
    # ------------------------------------

    unoptimized_time = measure(
        unoptimized,
        5000
    )

    optimized_time = measure(
        optimized,
        5000
    )

    # ------------------------------------
    # Speedup
    # ------------------------------------

    if optimized_time > 0:

        speedup = (
            unoptimized_time
            / optimized_time
        )

    else:

        speedup = 0

    # ------------------------------------
    # Bytecode reduction
    # ------------------------------------

    if unoptimized_size > 0:

        reduction = (
            1
            - optimized_size
            / unoptimized_size
        ) * 100

    else:

        reduction = 0

    # ------------------------------------
    # Print results
    # ------------------------------------

    print(
        "Unoptimized instructions:",
        unoptimized_size
    )

    print(
        "Optimized instructions:",
        optimized_size
    )

    print(
        "Unoptimized time:",
        f"{unoptimized_time:.6f}s"
    )

    print(
        "Optimized time:",
        f"{optimized_time:.6f}s"
    )

    print(
        "Speedup:",
        f"{speedup:.2f}x"
    )

    print(
        "Bytecode reduction:",
        f"{reduction:.2f}%"
    )

    # ------------------------------------
    # Save CSV row
    # ------------------------------------

    writer.writerow([
        name,
        unoptimized_size,
        optimized_size,
        f"{unoptimized_time:.8f}",
        f"{optimized_time:.8f}",
        f"{speedup:.4f}",
        f"{reduction:.2f}",
    ])


csv_file.close()


print()
print("=" * 60)
print("DONE")
print("=" * 60)

print()
print(
    "Results saved to:"
)

print(
    "benchmark_results.csv"
)
