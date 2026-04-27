import re

TOKEN_SPEC = [
    ("NUMBER", r"\d+(\.\d+)?"),
    ("BOOL", r"\btrue\b|\bfalse\b"),
    ("IF", r"\bif\b"),
    ("WHILE", r"\bwhile\b"),
    ("PRINT", r"\bprint\b"),
    ("ID", r"[a-zA-Z_][a-zA-Z0-9_]*"),
    ("OP", r"==|!=|<=|>=|&&|\|\||[+\-*/%<>=!]"),
    ("LPAREN", r"\("),
    ("RPAREN", r"\)"),
    ("LBRACE", r"\{"),
    ("RBRACE", r"\}"),
    ("SEMICOLON", r";"),
    ("SKIP", r"[ \t\n]+"),
    ("COMMENT", r"//.*"), # name, regex
]

# cod sursa -> tokeni
def lexer(code):
    tokens = []
    pattern = "|".join(f"(?P<{name}>{regex})" for name, regex in TOKEN_SPEC)

    for match in re.finditer(pattern, code):
        kind = match.lastgroup # tip token
        value = match.group() # val cod

        if kind in ("SKIP", "COMMENT"):
            continue

        tokens.append((kind, value))

    tokens.append(("EOF", "EOF")) # end of file token
    return tokens