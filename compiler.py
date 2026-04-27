import sys
import subprocess
import os

from lexer import lexer
from parser import Parser
from semantic import SemanticAnalyzer
from ir_generator import IRGenerator
from optimizer import optimize_ir
from assembly import generate_assembly
from runner import Runner


def compile_file(filename):
    with open(filename, "r") as file:
        code = file.read()

    print("----- COD SURSA -----")
    print(code)

    tokens = lexer(code)

    print("\n----- TOKENS -----")
    for token in tokens:
        print(token)

    parser = Parser(tokens)
    ast = parser.parse()

    semantic_analyzer = SemanticAnalyzer()
    semantic_analyzer.analyze(ast)

    ir_generator = IRGenerator()
    ir = ir_generator.generate(ast)

    print("\n----- COD INAINTE DE OPTIMIZARE -----")
    for instruction in ir:
        print(instruction)

    optimized_ir = optimize_ir(ir)

    print("\n----- COD OPTIMIZAT -----")
    for instruction in optimized_ir:
        print(instruction)

    assembly = generate_assembly(optimized_ir)

    with open("output.asm", "w") as file:
        file.write(assembly)

    generate_object_file()
    generate_executable_file()

    print("\n----- OUTPUT PROGRAM MINILANG -----")
    runner = Runner()
    runner.run(ast)


def generate_object_file():
    print("\n----- GENERARE OUTPUT.OBJ -----")

    nasm_path = r"C:\nasm\nasm.exe"

    if not os.path.exists(nasm_path):
        print("Eroare: NASM nu a fost gasit la C:\\nasm\\nasm.exe")
        return

    try:
        subprocess.run(
            [
                nasm_path,
                "-f", "win64",
                "output.asm",
                "-o", "output.obj"
            ],
            check=True
        )

        print("Fisier obiect generat: output.obj")

    except subprocess.CalledProcessError:
        print("Eroare la generarea fisierului output.obj")

def generate_executable_file():
    print("\n----- GENERARE PROGRAM.EXE -----")

    gcc_path = r"C:\mingw64\bin\gcc.exe"

    if not os.path.exists(gcc_path):
        print("Eroare: GCC nu a fost gasit la C:\\mingw64\\bin\\gcc.exe")
        return

    try:
        subprocess.run(
            [
                gcc_path,
                "output.obj",
                "-o",
                "program.exe"
            ],
            check=True
        )

        print("Fisier executabil generat: program.exe")

    except subprocess.CalledProcessError:
        print("Eroare la generarea fisierului program.exe")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python compiler.py program.minilang")
    else:
        compile_file(sys.argv[1])