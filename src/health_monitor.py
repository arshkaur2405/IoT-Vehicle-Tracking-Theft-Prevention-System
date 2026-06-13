class VehicleHealth:

    def analyze(
        self,
        fuel,
        battery,
        temperature
    ):

        issues = []

        if fuel < 15:
            issues.append("LOW FUEL")

        if battery < 20:
            issues.append("LOW BATTERY")

        if temperature > 95:
            issues.append("HIGH ENGINE TEMP")

        if len(issues) == 0:
            return "HEALTHY"

        return ", ".join(issues)
    # ..