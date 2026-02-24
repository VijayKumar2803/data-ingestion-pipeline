class DataCleaner:

    def clean(self, record):

        record["name"] = record["name"].strip()
        record["email"] = record["email"].strip().lower()
        record["salary"] = float(record["salary"])

        return record
