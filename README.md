# ⚡ Mitex — Mini Language & VM

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Build Status](https://img.shields.io/badge/tests-passing-brightgreen.svg)]()
[![License](https://img.shields.io/badge/license-MIT-informational.svg)]()

> A lightweight, end-to-end interpreted/compiled programming language, stack-based virtual machine, and compiler optimization testbed built entirely in Python.

Mitex was created to peel back the curtain on how source code transforms into executable bytecode. Beyond serving as an educational language, it double-hats as a research environment to measure the real-world impact of **Constant Folding** on stack-based VMs.

---

## 🎯 Key Highlights

* **Full-Stack Execution:** End-to-end pipeline covering lexing, parsing, semantic checking, optimization, compilation, and stack execution.
* **AST Constant Folding:** High-efficiency compiler optimization pass reducing bytecode sizes by **~90%**.
* **Empirical Research:** Comes with automated benchmarking, data collection, and visualization scripts to measure execution time vs. bytecode size reductions.

---

## 🔄 Compilation & Execution Pipeline

Mitex converts human-readable source code into stack bytecode via the following pipeline:

```mermaid
flowchart TD
    A[📄 Source Code] --> B[🔍 Lexer]
    B --> C[🏷️ Tokens]
    C --> D[🌳 Parser]
    D --> E[🌲 AST]
    E --> F[🛡️ Semantic Analysis]
    F --> G[⚡ Optimizer]
    G --> H[⚙️ Compiler]
    H --> I[📦 Bytecode]
    I --> J[💻 Virtual Machine]
    J --> K[🎯 Result]
