import csv
from storage.base_storage import BaseStorage

class FileStorage(BaseStorage):

    def __init__(self, output_path, logger, mode="w"):
        self.output_path = output_path
        self.logger = logger
        self.mode = mode
        self.file = open(self.output_path, self.mode, newline="", encoding="utf-8")
        self.writer = None

    def save(self, record):

        if not self.writer:
            self.writer = csv.DictWriter(
                self.file, fieldnames=record.keys()
            )
            self.writer.writeheader()

        self.writer.writerow(record)

    def close(self):
        self.file.close()
