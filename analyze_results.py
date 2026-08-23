import csv
import statistics

import matplotlib.pyplot as plt


# ========================================
# Read CSV
# ========================================

data = []

with open(
    "research_results.csv",
    "r"
) as file:

    reader = csv.DictReader(file)

    for row in reader:

        data.append({
            "length": int(
                row["expression_length"]
            ),

            "unoptimized_instructions": int(
                row["unoptimized_instructions"]
            ),

            "optimized_instructions": int(
                row["optimized_instructions"]
            ),

            "unoptimized_time": float(
                row["unoptimized_time"]
            ),

            "optimized_time": float(
                row["optimized_time"]
            ),

            "speedup": float(
                row["speedup"]
            ),

            "bytecode_reduction": float(
                row["bytecode_reduction"]
            )
        })


# ========================================
# Group results by expression length
# ========================================

lengths = sorted(
    set(
        row["length"]
        for row in data
    )
)


avg_unoptimized_size = []
avg_optimized_size = []

avg_unoptimized_time = []
avg_optimized_time = []

avg_speedup = []
avg_reduction = []


for length in lengths:

    rows = [
        row
        for row in data
        if row["length"] == length
    ]

    avg_unoptimized_size.append(
        statistics.mean(
            row[
                "unoptimized_instructions"
            ]
            for row in rows
        )
    )

    avg_optimized_size.append(
        statistics.mean(
            row[
                "optimized_instructions"
            ]
            for row in rows
        )
    )

    avg_unoptimized_time.append(
        statistics.mean(
            row["unoptimized_time"]
            for row in rows
        )
    )

    avg_optimized_time.append(
        statistics.mean(
            row["optimized_time"]
            for row in rows
        )
    )

    avg_speedup.append(
        statistics.mean(
            row["speedup"]
            for row in rows
        )
    )

    avg_reduction.append(
        statistics.mean(
            row["bytecode_reduction"]
            for row in rows
        )
    )


# ========================================
# Graph 1: Bytecode size
# ========================================

plt.figure(figsize=(10, 6))

plt.plot(
    lengths,
    avg_unoptimized_size,
    label="Unoptimized",
    marker="o"
)

plt.plot(
    lengths,
    avg_optimized_size,
    label="Optimized",
    marker="o"
)

plt.xlabel(
    "Expression Length"
)

plt.ylabel(
    "Average Bytecode Instructions"
)

plt.title(
    "Effect of Constant Folding on Bytecode Size"
)

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "bytecode_size.png"
)

plt.close()


# ========================================
# Graph 2: Execution time
# ========================================

plt.figure(figsize=(10, 6))

plt.plot(
    lengths,
    avg_unoptimized_time,
    label="Unoptimized",
    marker="o"
)

plt.plot(
    lengths,
    avg_optimized_time,
    label="Optimized",
    marker="o"
)

plt.xlabel(
    "Expression Length"
)

plt.ylabel(
    "Average Execution Time (seconds)"
)

plt.title(
    "Effect of Constant Folding on Execution Time"
)

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "execution_time.png"
)

plt.close()


# ========================================
# Graph 3: Speedup
# ========================================

plt.figure(figsize=(10, 6))

plt.plot(
    lengths,
    avg_speedup,
    marker="o"
)

plt.axhline(
    y=1,
    color="red",
    linestyle="--",
    label="No speedup"
)

plt.xlabel(
    "Expression Length"
)

plt.ylabel(
    "Speedup (×)"
)

plt.title(
    "Execution Speedup from Constant Folding"
)

plt.legend()

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "speedup.png"
)

plt.close()


# ========================================
# Graph 4: Bytecode reduction
# ========================================

plt.figure(figsize=(10, 6))

plt.plot(
    lengths,
    avg_reduction,
    marker="o"
)

plt.xlabel(
    "Expression Length"
)

plt.ylabel(
    "Bytecode Reduction (%)"
)

plt.title(
    "Bytecode Reduction from Constant Folding"
)

plt.grid(True)

plt.tight_layout()

plt.savefig(
    "bytecode_reduction.png"
)

plt.close()


# ========================================
# Print summary
# ========================================

print("=" * 60)

print(
    "RESEARCH ANALYSIS"
)

print("=" * 60)

print()

print(
    f"Average speedup: "
    f"{statistics.mean(avg_speedup):.2f}x"
)

print(
    f"Average bytecode reduction: "
    f"{statistics.mean(avg_reduction):.2f}%"
)

print()

print(
    "Graphs created:"
)

print(
    "bytecode_size.png"
)

print(
    "execution_time.png"
)

print(
    "speedup.png"
)

print(
    "bytecode_reduction.png"
)
