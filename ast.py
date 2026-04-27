class Number:
    def __init__(self, value):
        self.value = float(value) if "." in value else int(value)


class Bool:
    def __init__(self, value):
        self.value = value == "true"


class Variable:
    def __init__(self, name):
        self.name = name

# operatie 2 termeni
class BinaryOp:
    def __init__(self, left, operator, right):
        self.left = left
        self.operator = operator
        self.right = right

# op cu un singur operand ex. !true, -10
class UnaryOp:
    def __init__(self, operator, expression):
        self.operator = operator
        self.expression = expression


class Assignment:
    def __init__(self, name, expression):
        self.name = name
        self.expression = expression


class Print:
    def __init__(self, expression):
        self.expression = expression


class If:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body


class While:
    def __init__(self, condition, body):
        self.condition = condition
        self.body = body