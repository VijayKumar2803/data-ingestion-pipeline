import re
from utils.exceptions import ValidationError


class SchemaValidator:

    def __init__(self, required_fields):
        self.required_fields = required_fields
        self.seen_ids = set()

    def validate(self, record):

        # Strip whitespace first
        for key in record:
            if isinstance(record[key], str):
                record[key] = record[key].strip()

        # Required field check
        for field in self.required_fields:
            value = record.get(field)

            if value in (None, "", "NULL"):
                raise ValidationError(f"Missing field: {field}")

        # Duplicate ID check
        record_id = record["id"]
        if record_id in self.seen_ids:
            raise ValidationError("Duplicate ID detected")

        self.seen_ids.add(record_id)

        # Email validation
        email_pattern = r"^[\w\.-]+@[\w\.-]+\.\w+$"
        if not re.match(email_pattern, record["email"]):
            raise ValidationError("Invalid email format")

        # Salary validation
        try:
            salary = float(record["salary"])
            if salary <= 0:
                raise ValidationError("Salary must be greater than 0")
        except ValueError:
            raise ValidationError("Invalid salary format")

        return True
