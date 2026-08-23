# Mini Language Compiler

A small programming language and stack-based virtual machine
implemented in Python.

The project was built incrementally to explore the fundamental
components of a compiler and to experimentally investigate the
effect of constant folding optimization.

---

## Research Question

> How does constant folding affect bytecode size and execution
> time in a stack-based virtual machine?

---

## Compiler Pipeline

```text
Source Code
     ↓
   Lexer
     ↓
   Tokens
     ↓
   Parser
     ↓
    AST
     ↓
Semantic Analysis
     ↓
  Optimizer
     ↓
  Compiler
     ↓
  Bytecode
     ↓
Virtual Machine
     ↓
   Result
