
#IR -> assembly
def generate_assembly(ir):
    assembly = []

    variables = set() # colectie fara duplicate -> toate variabilele care trebuie declarate

    for instruction in ir:
        if instruction[0] == "ASSIGN":
            variables.add(instruction[1])

            if isinstance(instruction[2], str):
                variables.add(instruction[2])

        elif instruction[0] == "BINARY":
            _, target, left, operator, right = instruction
            variables.add(target)

            if isinstance(left, str):
                variables.add(left)

            if isinstance(right, str):
                variables.add(right)

        elif instruction[0] == "PRINT":
            _, value = instruction

            if isinstance(value, str):
                variables.add(value)

        elif instruction[0] == "IF_FALSE_GOTO": # dc e var temporara
            _, condition, label = instruction

            if isinstance(condition, str):
                variables.add(condition)

    assembly.append("default rel") # adresare relativa
    assembly.append("global main") # functia princ e main
    assembly.append("extern printf")
    assembly.append("")
    assembly.append("section .data") # sectiune date init
    assembly.append('format db "%d", 10, 0') #def format pentru print
    assembly.append("")
    assembly.append("section .bss") # var neinit

    for var in sorted(variables): # rezerva 8 bytes pt fiecare var
        assembly.append(f"{var} resq 1")

    assembly.append("")
    assembly.append("section .text")
    assembly.append("main:")

    for instruction in ir:
        if instruction[0] == "ASSIGN":
            _, name, value = instruction

            if isinstance(value, str):
                assembly.append(f"    mov rax, qword [{value}]") # dc e var, ia din memorie
            else:
                assembly.append(f"    mov rax, {int(value)}") # dc e numar merge direct in rax (registru al procesorului)

            assembly.append(f"    mov qword [{name}], rax") # valoarea din rax -> name

        elif instruction[0] == "BINARY":
            _, target, left, operator, right = instruction

            if isinstance(left, str):
                assembly.append(f"    mov rax, qword [{left}]")
            else:
                assembly.append(f"    mov rax, {int(left)}")

            if isinstance(right, str):
                assembly.append(f"    mov rbx, qword [{right}]")
            else:
                assembly.append(f"    mov rbx, {int(right)}")

            if operator == "+":
                assembly.append("    add rax, rbx")

            elif operator == "-":
                assembly.append("    sub rax, rbx")

            elif operator == "*":
                assembly.append("    imul rax, rbx")

            elif operator == "/":
                assembly.append("    cqo")
                assembly.append("    idiv rbx")

            elif operator == "%":
                assembly.append("    cqo")
                assembly.append("    idiv rbx")
                assembly.append("    mov rax, rdx")

            elif operator in ("<", ">", "<=", ">=", "==", "!="):
                assembly.append("    cmp rax, rbx")

                if operator == "<":
                    assembly.append("    setl al")
                elif operator == ">":
                    assembly.append("    setg al")
                elif operator == "<=":
                    assembly.append("    setle al")
                elif operator == ">=":
                    assembly.append("    setge al")
                elif operator == "==":
                    assembly.append("    sete al")
                elif operator == "!=":
                    assembly.append("    setne al")

                assembly.append("    movzx rax, al")

            assembly.append(f"    mov qword [{target}], rax")

        elif instruction[0] == "PRINT":
            _, value = instruction

            if isinstance(value, str):
                assembly.append(f"    mov rdx, qword [{value}]")
            else:
                assembly.append(f"    mov rdx, {int(value)}")

            assembly.append("    lea rcx, [format]")
            assembly.append("    sub rsp, 40")
            assembly.append("    call printf")
            assembly.append("    add rsp, 40")

        elif instruction[0] == "LABEL":
            _, label = instruction
            assembly.append(f"{label}:")

        elif instruction[0] == "IF_FALSE_GOTO":
            _, condition, label = instruction

            if isinstance(condition, str):
                assembly.append(f"    cmp qword [{condition}], 0")
            else:
                assembly.append(f"    cmp qword {int(condition)}, 0")

            assembly.append(f"    je {label}")

        elif instruction[0] == "GOTO":
            _, label = instruction
            assembly.append(f"    jmp {label}")

    assembly.append("    mov eax, 0")
    assembly.append("    ret")

    return "\n".join(assembly)