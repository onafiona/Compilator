from ast import Number, Bool, Variable, BinaryOp, UnaryOp, Assignment, Print, If, While

# executa minilang in python
class Runner:
    def __init__(self):
        self.variables = {}

    def run(self, statements):
        for statement in statements:
            self.run_statement(statement)

    def run_statement(self, statement):
        if isinstance(statement, Assignment):
            self.variables[statement.name] = self.evaluate_expression(statement.expression)

        elif isinstance(statement, Print):
            print(self.evaluate_expression(statement.expression))

        elif isinstance(statement, If):
            if self.evaluate_expression(statement.condition):
                self.run(statement.body)

        elif isinstance(statement, While):
            while self.evaluate_expression(statement.condition):
                self.run(statement.body)

    def evaluate_expression(self, expression):
        if isinstance(expression, Number):
            return expression.value

        if isinstance(expression, Bool):
            return expression.value

        if isinstance(expression, Variable):
            return self.variables[expression.name]

        if isinstance(expression, UnaryOp):
            value = self.evaluate_expression(expression.expression)

            if expression.operator == "!":
                return not value

            if expression.operator == "-":
                return -value

        if isinstance(expression, BinaryOp):
            left = self.evaluate_expression(expression.left)
            right = self.evaluate_expression(expression.right)

            if expression.operator == "+":
                return left + right
            if expression.operator == "-":
                return left - right
            if expression.operator == "*":
                return left * right
            if expression.operator == "/":
                return left / right
            if expression.operator == "%":
                return left % right

            if expression.operator == "==":
                return left == right
            if expression.operator == "!=":
                return left != right
            if expression.operator == "<":
                return left < right
            if expression.operator == ">":
                return left > right
            if expression.operator == "<=":
                return left <= right
            if expression.operator == ">=":
                return left >= right

            if expression.operator == "&&":
                return left and right
            if expression.operator == "||":
                return left or right