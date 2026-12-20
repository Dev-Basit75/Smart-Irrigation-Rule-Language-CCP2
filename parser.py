from errors import SyntaxError


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.position = 0

    def current(self):
        return self.tokens[self.position]

    def check(self, token_type):
        return self.current().type == token_type

    def advance(self):
        token = self.current()
        if not self.check("EOF"):
            self.position += 1
        return token

    def expect(self, token_type):
        if not self.check(token_type):
            token = self.current()
            raise SyntaxError(
                f"Expected {token_type}, got {token.type} "
                f"('{token.value}') at line {token.line}"
            )
        return self.advance()

    def parse(self):
        while self.check("SENSOR") or self.check("PUMP") or self.check("LET"):
            self.declaration()

        while self.check("RULE"):
            self.rule()

        self.expect("EOF")
        return True

    def declaration(self):
        if self.check("SENSOR"):
            self.advance()
            self.expect("ID")
            self.expect("UNIT")
            self.unit()
            self.expect("RANGE")
            self.expect("NUMBER")
            self.expect("TO")
            self.expect("NUMBER")

        elif self.check("PUMP"):
            self.advance()
            self.expect("ID")
            self.expect("MAX")
            self.expect("NUMBER")
            self.time_unit()

        elif self.check("LET"):
            self.advance()
            self.expect("ID")
            self.expect("ASSIGN")
            self.value()

    def rule(self):
        self.expect("RULE")
        self.expect("ID")
        self.expect("PRIORITY")
        self.expect("NUMBER")

        while not self.check("END"):
            if self.check("EOF"):
                raise SyntaxError("Missing END in rule")
            self.statement()

        self.expect("END")

    def statement(self):
        if self.check("SET"):
            self.advance()
            self.expect("ID")
            self.expect("ASSIGN")
            self.value()

        elif self.check("PUMP"):
            self.advance()
            self.expect("ID")

            if self.check("ON"):
                self.advance()
                self.expect("FOR")
                self.expect("NUMBER")
                self.time_unit()
            else:
                self.expect("OFF")

        elif self.check("IF"):
            self.advance()
            self.boolean_expression()
            self.expect("THEN")

            while not self.check("ELSE") and not self.check("END"):
                if self.check("EOF"):
                    raise SyntaxError("Missing END in IF statement")
                self.statement()

            if self.check("ELSE"):
                self.advance()
                while not self.check("END"):
                    if self.check("EOF"):
                        raise SyntaxError("Missing END in ELSE statement")
                    self.statement()

            self.expect("END")

        elif self.check("REPEAT"):
            self.advance()

            while not self.check("UNTIL"):
                if self.check("EOF"):
                    raise SyntaxError("Missing UNTIL in REPEAT")
                self.statement()

            self.advance()
            self.boolean_expression()
            self.expect("MAX")
            self.expect("NUMBER")
            self.expect("TIMES")

        else:
            token = self.current()
            raise SyntaxError(
                f"Unexpected statement '{token.value}' at line {token.line}"
            )

    def boolean_expression(self):
        self.boolean_term()

        while self.check("OR"):
            self.advance()
            self.boolean_term()

    def boolean_term(self):
        self.boolean_factor()

        while self.check("AND"):
            self.advance()
            self.boolean_factor()

    def boolean_factor(self):
        if self.check("NOT"):
            self.advance()
            self.boolean_factor()

        elif self.check("PUNCT") and self.current().value == "(":
            self.advance()
            self.boolean_expression()
            self.expect("PUNCT")

        else:
            self.value()
            if self.check("REL_OP"):
                self.advance()
            else:
                raise SyntaxError("Expected relational operator")
            self.value()

    def value(self):
        if self.check("ID"):
            self.advance()
        elif self.check("NUMBER"):
            self.advance()
            if self.check("UNIT"):
                self.advance()
        else:
            token = self.current()
            raise SyntaxError(
                f"Expected value, got '{token.value}' at line {token.line}"
            )

    def unit(self):
        self.expect("UNIT")

    def time_unit(self):
        if self.check("UNIT") and self.current().value in ("min", "sec"):
            self.advance()
        else:
            token = self.current()
            raise SyntaxError(
                f"Expected time unit (min/sec), got '{token.value}'"
            )
