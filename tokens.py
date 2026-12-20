from dataclasses import dataclass

@dataclass
class Token:
    type: str
    value: str
    line: int
    column: int

    def __repr__(self):
        return f"Token(type={self.type}, value={self.value}, line={self.line}, column={self.column})"


KEYWORDS = {
    "SENSOR", "PUMP", "LET", "RULE", "PRIORITY",
    "IF", "THEN", "ELSE", "END", "SET",
    "REPEAT", "UNTIL", "MAX", "TIMES",
    "ON", "OFF", "FOR", "UNIT", "RANGE", "TO",
    "AND", "OR", "NOT"
}

UNITS = {"%", "C", "cm", "min", "sec"}
