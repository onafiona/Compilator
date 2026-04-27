from ast import Number, Bool, Variable, BinaryOp, UnaryOp, Assignment, Print, If, While

# cod intermediar AST-assembly
class IRGenerator:
    def __init__(self):
        self.instructions = [] # lista instructiuni intermediare
        self.temp_count = 0 # contor var temporare
        self.label_count = 0 # contor label pt var

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def new_label(self):
        self.label_count += 1
        return f"L{self.label_count}"

    def generate(self, statements):
        for statement in statements:
            self.generate_statement(statement)

        return self.instructions

    #instructiune AST -> IR
    def generate_statement(self, statement):
        # x=3 -> (ASSIGN, x, 3)
        if isinstance(statement, Assignment):
            value = self.generate_expression(statement.expression)
            self.instructions.append(("ASSIGN", statement.name, value))

        elif isinstance(statement, Print):
            value = self.generate_expression(statement.expression)
            self.instructions.append(("PRINT", value))

        elif isinstance(statement, If):
            condition = self.generate_expression(statement.condition)
            end_label = self.new_label()

            # daca conditia e falsa, sari la end_label
            self.instructions.append(("IF_FALSE_GOTO", condition, end_label))

            for body_statement in statement.body:
                self.generate_statement(body_statement)

            self.instructions.append(("LABEL", end_label))

        elif isinstance(statement, While):
            start_label = self.new_label()
            end_label = self.new_label()

            self.instructions.append(("LABEL", start_label))

            # daca conditia e falsa, sari la end_label
            condition = self.generate_expression(statement.condition)
            self.instructions.append(("IF_FALSE_GOTO", condition, end_label))

            for body_statement in statement.body:
                self.generate_statement(body_statement)

            self.instructions.append(("GOTO", start_label))
            self.instructions.append(("LABEL", end_label))

    # expresie AST -> IR
    def generate_expression(self, expression):
        if isinstance(expression, Number):
            return expression.value

        if isinstance(expression, Bool):
            return expression.value

        if isinstance(expression, Variable):
            return expression.name

        if isinstance(expression, UnaryOp):
            value = self.generate_expression(expression.expression)
            temp = self.new_temp()
            self.instructions.append(("UNARY", temp, expression.operator, value))
            return temp

        if isinstance(expression, BinaryOp):
            left = self.generate_expression(expression.left)
            right = self.generate_expression(expression.right)
            temp = self.new_temp()
            self.instructions.append(("BINARY", temp, left, expression.operator, right))
            return temp