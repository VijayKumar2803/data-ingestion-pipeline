import requests
from ingestion.base_reader import BaseReader
from utils.exceptions import IngestionError

class APIReader(BaseReader):

    def __init__(self, url, logger, retries=3):
        self.url = url
        self.logger = logger
        self.retries = retries

    def read(self):
        attempt = 0

        while attempt < self.retries:
            try:
                response = requests.get(self.url, timeout=5)
                response.raise_for_status()
                data = response.json()

                for record in data.get("users", []):
                    yield {
                        "id": record.get("id"),
                        "name": record.get("firstName"),
                        "email": record.get("email"),
                        "salary": 50000  # simulated
                    }
                return

            except Exception as e:
                attempt += 1
                self.logger.warning(
                    f"API attempt {attempt} failed"
                )

        raise IngestionError("API failed after retries")
