# 🔬 RESEARCH.md — Constant Folding Optimization Study

> **Core Inquiry:** *Does constant folding significantly reduce execution overhead and instruction footprint in a custom stack-based Virtual Machine?*

---

## 📌 Executive Summary

This research investigates the quantitative impacts of **Constant Folding** within the Mitex compiler and stack-based VM. By evaluating automatically generated arithmetic expressions under optimized and unoptimized regimes, we isolated the correlation between instruction set reduction and wall-clock performance gains.

### Key Metrics At A Glance

| Metric | Measured Value | Significance |
| :--- | :---: | :--- |
| **Bytecode Footprint Reduction** | **`89.91%`** | Drastic decrease in total emitted VM instructions. |
| **Execution Speedup** | **`1.27×`** | ~27% average reduction in runtime execution duration. |

---

## 💡 Concept: Constant Folding

**Constant Folding** evaluates compile-time invariants directly in the Abstract Syntax Tree (AST), bypassing runtime evaluation on the execution stack.

$$\text{AST Node}(2 + 3 \times 4) \xrightarrow{\quad\text{Optimizer Pass}\quad} \text{AST Node}(14)$$

### Bytecode Comparison

* **Unoptimized (`O0`):** Requires $N$ pushes and $N-1$ arithmetic stack operations.
  ```assembly
  PUSH 2  |  PUSH 3  |  PUSH 4  |  MUL  |  ADD
