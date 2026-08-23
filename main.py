from lexer import tokenize
from parser import parse
from semantic import analyze
from optimizer import optimize
from compiler import compile_program
from vm import run


# ========================================
# Mini Language Program
# ========================================

source = """
let x: number = 10
let y: number = 20

fn add(a: number, b: number) {
    return a + b
}

let result = add(x, y)

print(result)
print(2 + 3 * 4)
print((2 + 3) * 4)
"""


# ========================================
# 1. Lexing
# ========================================

tokens = tokenize(source)


# ========================================
# 2. Parsing
# ========================================

tree = parse(tokens)


# ========================================
# 3. Semantic Analysis
# ========================================

analyze(tree)


# ========================================
# 4. Optimization
# ========================================

tree = optimize(tree)


# ========================================
# 5. Compile AST → Bytecode
# ========================================

program = compile_program(tree)


# ========================================
# 6. Execute Bytecode
# ========================================

run(program)
