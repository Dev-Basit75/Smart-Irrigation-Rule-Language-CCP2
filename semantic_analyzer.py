from errors import SemanticError


class SemanticAnalyzer:
    def __init__(self):
        self.sensors = {}
        self.pumps = {}
        self.variables = {}

    def analyze(self, tokens):
        i = 0

        while i < len(tokens):
            token = tokens[i]

            if token.type == "SENSOR":
                name = tokens[i + 1].value
                unit = tokens[i + 3].value
                minimum = float(tokens[i + 5].value)
                maximum = float(tokens[i + 7].value)

                if minimum >= maximum:
                    raise SemanticError(
                        f"Invalid range for sensor '{name}'"
                    )

                if unit == "%" and (minimum < 0 or maximum > 100):
                    raise SemanticError(
                        f"Sensor '{name}' percentage range must be 0-100"
                    )

                self.sensors[name] = {
                    "unit": unit,
                    "min": minimum,
                    "max": maximum
                }

            elif token.type == "PUMP":
                if i + 1 < len(tokens) and tokens[i + 1].type == "ID":
                    name = tokens[i + 1].value

                    if i + 2 < len(tokens) and tokens[i + 2].type == "MAX":
                        maximum = float(tokens[i + 3].value)
                        unit = tokens[i + 4].value

                        if maximum <= 0:
                            raise SemanticError(
                                f"Pump '{name}' maximum duration must be positive"
                            )

                        self.pumps[name] = {
                            "max": maximum,
                            "unit": unit
                        }

            elif token.type == "LET":
                name = tokens[i + 1].value
                value_token = tokens[i + 3]

                if value_token.type == "NUMBER":
                    value = float(value_token.value)

                    if i + 4 < len(tokens) and tokens[i + 4].type == "UNIT":
                        value_unit = tokens[i + 4].value
                    else:
                        value_unit = None

                    self.variables[name] = {
                        "value": value,
                        "unit": value_unit
                    }

            i += 1

        self._check_duplicates()
        self._check_pump_actions(tokens)

        return True

    def _check_duplicates(self):
        all_names = list(self.sensors) + list(self.pumps) + list(self.variables)

        if len(all_names) != len(set(all_names)):
            raise SemanticError("Duplicate declaration found")

    def _check_pump_actions(self, tokens):
        for i, token in enumerate(tokens):
            if token.type == "PUMP" and i + 2 < len(tokens):
                name = tokens[i + 1].value

                if tokens[i + 2].type == "ON":
                    if name not in self.pumps:
                        raise SemanticError(
                            f"Undeclared pump '{name}'"
                        )

                    duration = float(tokens[i + 4].value)
                    unit = tokens[i + 5].value
                    declared = self.pumps[name]

                    if unit != declared["unit"]:
                        raise SemanticError(
                            f"Time unit mismatch for pump '{name}'"
                        )

                    if duration <= 0 or duration > declared["max"]:
                        raise SemanticError(
                            f"Pump '{name}' duration exceeds allowed limit"
                        )
