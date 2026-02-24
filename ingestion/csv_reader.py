import csv
from ingestion.base_reader import BaseReader
from utils.exceptions import IngestionError

class CSVReader(BaseReader):

    def __init__(self, file_path, logger):
        self.file_path = file_path
        self.logger = logger

    def read(self):
        try:
            with open(self.file_path, newline="", encoding="utf-8") as file:
                reader = csv.DictReader(file)
                for row in reader:
                    yield row   # generator
        except Exception as e:
            self.logger.error("CSV reading failed")
            raise IngestionError(str(e))
