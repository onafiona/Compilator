from ast import Number, Bool, Variable, BinaryOp, UnaryOp, Assignment, Print, If, While

# verif cata logica are programul
class SemanticAnalyzer:
    def __init__(self):
        self.variables = {} # dictionar pt variabile

    def analyze(self, statements):
        for statement in statements:
            self.analyze_statement(statement)

    def analyze_statement(self, statement):
        if isinstance(statement, Assignment):
            value_type = self.analyze_expression(statement.expression)
            self.variables[statement.name] = value_type

        elif isinstance(statement, Print):
            self.analyze_expression(statement.expression)

        elif isinstance(statement, If):
            condition_type = self.analyze_expression(statement.condition)

            if condition_type != "bool":
                raise TypeError("Condition in if must be bool")

            self.analyze(statement.body)

        elif isinstance(statement, While):
            condition_type = self.analyze_expression(statement.condition)

            if condition_type != "bool":
                raise TypeError("Condition in while must be bool")

            self.analyze(statement.body)

    def analyze_expression(self, expression):
        if isinstance(expression, Number):
            if isinstance(expression.value, float):
                return "float"
            return "int"

        if isinstance(expression, Bool):
            return "bool"

        if isinstance(expression, Variable):
            if expression.name not in self.variables:
                raise NameError(f"Variable '{expression.name}' was not declared")

            return self.variables[expression.name]

        if isinstance(expression, UnaryOp):
            expression_type = self.analyze_expression(expression.expression)

            if expression.operator == "!" and expression_type != "bool":
                raise TypeError("Operator ! can only be used with bool")

            return expression_type

        if isinstance(expression, BinaryOp):
            left_type = self.analyze_expression(expression.left)
            right_type = self.analyze_expression(expression.right)

            if expression.operator == "/" and isinstance(expression.right, Number):
                if expression.right.value == 0:
                    raise ZeroDivisionError("Division by zero detected")

            if expression.operator in ("+", "-", "*", "/", "%"):
                if left_type not in ("int", "float") or right_type not in ("int", "float"):
                    raise TypeError("Arithmetic operators require numbers")

                if left_type == "float" or right_type == "float":
                    return "float"

                return "int"

            if expression.operator in ("==", "!=", "<", ">", "<=", ">="):
                return "bool"

            if expression.operator in ("&&", "||"):
                if left_type != "bool" or right_type != "bool":
                    raise TypeError("Logical operators require bool")

                return "bool"

        raise TypeError("Unknown expression type")