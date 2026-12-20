import re
from tokens import Token, KEYWORDS
from errors import LexicalError


TOKEN_PATTERN = re.compile(
    r"(?P<WHITESPACE>\s+)"
    r"|(?P<COMMENT>\#.*)"
    r"|(?P<REL_OP><=|>=|==|!=|<|>)"
    r"|(?P<ASSIGN>=)"
    r"|(?P<NUMBER>\d+(?:\.\d+)?)"
    r"|(?P<UNIT>%|cm|min|sec|C)"
    r"|(?P<ID>[A-Za-z_][A-Za-z0-9_]*)"
    r"|(?P<PUNCT>[()])"
)


def tokenize(source):
    tokens = []
    line = 1
    column = 1
    position = 0

    while position < len(source):
        match = TOKEN_PATTERN.match(source, position)

        if not match:
            raise LexicalError(
                f"Invalid character '{source[position]}' "
                f"at line {line}, column {column}"
            )

        token_type = match.lastgroup
        value = match.group()

        if token_type == "WHITESPACE":
            newlines = value.count("\n")
            if newlines:
                line += newlines
                column = len(value.rsplit("\n", 1)[-1]) + 1
            else:
                column += len(value)

        elif token_type == "COMMENT":
            pass

        else:
            if token_type == "ID" and value in KEYWORDS:
                token_type = value

            tokens.append(Token(token_type, value, line, column))
            column += len(value)

        position = match.end()

    tokens.append(Token("EOF", "", line, column))
    return tokens
