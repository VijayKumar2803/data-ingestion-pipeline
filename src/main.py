import yaml
from utils.logger import setup_logger
from utils.decorators import log_execution
from ingestion.csv_reader import CSVReader
from ingestion.api_reader import APIReader
from validation.schema_validator import SchemaValidator
from validation.data_cleaner import DataCleaner
from storage.file_storage import FileStorage
from utils.exceptions import ValidationError

def load_config(path="config/config.yaml"):
    with open(path, "r") as file:
        return yaml.safe_load(file)

def main():

    config = load_config()
    logger = setup_logger(config["logging"]["level"])

    if config["source"]["type"] == "csv":
        reader = CSVReader(
            config["source"]["path"], logger
        )
    else:
        reader = APIReader(
            config["source"]["api_url"], logger
        )

    validator = SchemaValidator(
        config["validation"]["required_fields"]
    )

    cleaner = DataCleaner()

    storage = FileStorage(
        config["storage"]["output_path"],
        logger,
        config["storage"]["mode"]
    )

    total = valid = invalid = 0

    for record in reader.read():
        total += 1
        try:
            validator.validate(record)
            cleaned = cleaner.clean(record)
            storage.save(cleaned)
            valid += 1
        except ValidationError as e:
            logger.warning(f"Invalid record skipped: {e}")
            invalid += 1

    storage.close()

    logger.info(
        f"Processing Complete | Total: {total}, "
        f"Valid: {valid}, Invalid: {invalid}"
    )

if __name__ == "__main__":
    main()
