from ast import Number, Bool, Variable, BinaryOp, UnaryOp, Assignment, Print, If, While

# lexer trimite tokeni catre parses care ii transporma in AST
# x=10; => ID OP NUMBER SEMICOLON
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    # ret token curent
    def current(self):
        return self.tokens[self.pos]

    # verif daca tokenul curent e cel asteptat
    def syntax_check(self, expected_type, expected_value=None):
        token_type, token_value = self.current()

        if token_type != expected_type:
            raise SyntaxError(f"Expected {expected_type}, got {token_type}")

        if expected_value is not None and token_value != expected_value:
            raise SyntaxError(f"Expected {expected_value}, got {token_value}")

        self.pos += 1
        return token_value

    def parse(self):
        statements = [] # lista instructiuni

        while self.current()[0] != "EOF":
            statements.append(self.statement())

        return statements

    def statement(self):
        token_type, token_value = self.current()

        if token_type == "ID":
            name = self.syntax_check("ID")
            self.syntax_check("OP", "=")
            expression = self.expression()
            self.syntax_check("SEMICOLON")
            return Assignment(name, expression)

        if token_type == "PRINT":
            self.syntax_check("PRINT")
            self.syntax_check("LPAREN")
            expression = self.expression()
            self.syntax_check("RPAREN")
            self.syntax_check("SEMICOLON")
            return Print(expression)

        if token_type == "IF":
            self.syntax_check("IF")
            self.syntax_check("LPAREN")
            condition = self.expression()
            self.syntax_check("RPAREN")
            body = self.block()
            return If(condition, body)

        if token_type == "WHILE":
            self.syntax_check("WHILE")
            self.syntax_check("LPAREN")
            condition = self.expression()
            self.syntax_check("RPAREN")
            body = self.block()
            return While(condition, body)

        raise SyntaxError(f"Unknown statement: {token_value}")

    # parseaza codul dintre {}
    def block(self):
        self.syntax_check("LBRACE")
        statements = []

        while self.current()[0] != "RBRACE":
            statements.append(self.statement())

        self.syntax_check("RBRACE")
        return statements

    #parsare expresii prioritate < pana la >
    def expression(self):
        return self.logic_or()

    def logic_or(self):
        node = self.logic_and()

        while self.current()[1] == "||":
            operator = self.syntax_check("OP")
            node = BinaryOp(node, operator, self.logic_and())

        return node

    def logic_and(self):
        node = self.equality()

        while self.current()[1] == "&&":
            operator = self.syntax_check("OP")
            node = BinaryOp(node, operator, self.equality())

        return node

    def equality(self):
        node = self.comparison()

        while self.current()[1] in ("==", "!="):
            operator = self.syntax_check("OP")
            node = BinaryOp(node, operator, self.comparison())

        return node

    def comparison(self):
        node = self.term()

        while self.current()[1] in ("<", ">", "<=", ">="):
            operator = self.syntax_check("OP")
            node = BinaryOp(node, operator, self.term())

        return node

    def term(self):
        node = self.factor()

        while self.current()[1] in ("+", "-"):
            operator = self.syntax_check("OP")
            node = BinaryOp(node, operator, self.factor())

        return node

    def factor(self):
        node = self.unary()

        while self.current()[1] in ("*", "/", "%"):
            operator = self.syntax_check("OP")
            node = BinaryOp(node, operator, self.unary())

        return node

    def unary(self):
        if self.current()[1] in ("!", "-"):
            operator = self.syntax_check("OP")
            return UnaryOp(operator, self.unary())

        return self.primary()

    def primary(self):
        token_type, token_value = self.current()

        if token_type == "NUMBER":
            return Number(self.syntax_check("NUMBER"))

        if token_type == "BOOL":
            return Bool(self.syntax_check("BOOL"))

        if token_type == "ID":
            return Variable(self.syntax_check("ID"))

        if token_type == "LPAREN":
            self.syntax_check("LPAREN")
            expression = self.expression()
            self.syntax_check("RPAREN")
            return expression

        raise SyntaxError(f"Invalid expression: {token_value}")