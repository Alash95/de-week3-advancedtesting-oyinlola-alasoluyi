from typing import List, Dict, Any, Optional, Iterable
import csv
import json
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")

class Reader:

    def __init__(self, path: str, format: str = "csv"):
        self.path = path
        self.format = format

    def read(self) -> Iterable[Dict[str, Any]]:

        if self.format == "csv":
            with open(self.path, newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                for row in reader:
                    yield dict(row)

        elif self.format == "json":
            with open(self.path, "r", encoding="utf-8") as f:
                data = json.load(f)
                for item in data:
                    yield item

        else:
            raise ValueError("Invalid format: " + str(self.format))



if __name__ == "__main__":
    reader = Reader("C:/Users/HomePC/PycharmProjects/de-week3-advancedtesting-oyinlola-alasoluyi/shoplink.json", "json")
    for item in reader.read():
        print(item)