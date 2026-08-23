# Mini Language Compiler Research

## Research Question

How does constant folding affect bytecode size and execution
time in a stack-based virtual machine?

## Project

This project implements a small programming language and compiler
using Python.

The compiler pipeline is:

Source Code
↓
Lexer
↓
Parser
↓
AST
↓
Semantic Analysis
↓
Optimizer
↓
Bytecode Compiler
↓
Virtual Machine

## Optimization

The primary optimization investigated in this project is
constant folding.

For example:

2 + 3 * 4

can be evaluated during compilation:

14

Instead of generating bytecode for every arithmetic operation,
the compiler can generate:

PUSH 14

## Experimental Design

The experiment generates arithmetic expressions of different
sizes.

For each expression, two versions are produced:

1. Unoptimized bytecode
2. Optimized bytecode

The following measurements are collected:

- Number of bytecode instructions
- Execution time
- Speedup
- Bytecode reduction

## Hypothesis

Constant folding should reduce the number of bytecode instructions
required to execute expressions.

This should reduce the amount of work performed by the virtual
machine.

## Results

Results are stored in:

research_results.csv

## Analysis

The experimental results will be analyzed to determine whether
constant folding consistently reduces bytecode size and execution
time.

## Limitations

The virtual machine is implemented in Python, so execution timing
may be affected by Python interpreter overhead and the hardware
used to run the experiment.

The experiments therefore measure the behavior of this particular
implementation rather than making universal claims about all
programming languages or virtual machines.

## Future Work

Possible future optimizations include:

- Dead code elimination
- Algebraic simplification
- Common subexpression elimination
- Peephole optimization
- Constant propagation

Future experiments could compare several optimization techniques.
