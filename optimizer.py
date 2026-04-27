
# x=2+3 -> x=5
def optimize_ir(ir):
    optimized = []

    for instruction in ir:
        if instruction[0] == "BINARY":
            _, target, left, operator, right = instruction

            if isinstance(left, (int, float)) and isinstance(right, (int, float)):
                if operator == "+":
                    value = left + right
                elif operator == "-":
                    value = left - right
                elif operator == "*":
                    value = left * right
                elif operator == "/":
                    value = left / right
                elif operator == "%":
                    value = left % right
                elif operator == ">":
                    value = left > right
                elif operator == "<":
                    value = left < right
                elif operator == ">=":
                    value = left >= right
                elif operator == "<=":
                    value = left <= right
                elif operator == "==":
                    value = left == right
                elif operator == "!=":
                    value = left != right
                else:
                    optimized.append(instruction)
                    continue

                optimized.append(("ASSIGN", target, value))
            else:
                optimized.append(instruction)

        else:
            optimized.append(instruction)

    return optimized