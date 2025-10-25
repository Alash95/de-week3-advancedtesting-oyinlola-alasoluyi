from typing import List, Dict, Any, Optional, Iterable
from order_pipeline.shoplink import ShopLink
from order_pipeline.reader import Reader
import csv
import json
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")

class Validator:
    REQUIRED = ["order_id", "timestamp", "item", "quantity", "price", "total", "payment_status"]

    def __init__(self,
                 min_quantity = 0.0,
                 min_price = 0.0,
                 min_total = 0.0
                 ):
        self.min_quantity = min_quantity
        self.min_price = min_price
        self.min_total = min_total

    def _to_number(self, v: Any) -> Optional[float]:
        if v is None or v == "":
            return None
        if isinstance(v, (int, float)) and not isinstance(v, bool):
            return float(v)
        if isinstance(v, str):
            try:
                return float(v)
            except ValueError:
                return None
        return None

    def validate_distinct(self, row: Dict[str, Any]) -> Optional[ShopLink]:
        if not isinstance(row, dict):
            logger.debug("Row is not a dictionary, skipping: %s", row)
            return None

        for field in self.REQUIRED:
            if field not in row:
                logger.debug("Missing required field: %s in %s", field, row)
                return None

        order_id = row.get("order_id")
        timestamp = row.get("timestamp")
        item = self._to_number(row.get("item"))
        quantity = self._to_number(row.get("quantity"))
        price = self._to_number(row.get("price"))
        total = self._to_number(row.get("total"))
        payment_status = self._to_number(row.get("payment_status"))

        if item is None or quantity is None or price is None or total is None or payment_status is None:
            logger.debug("Item or quantity or price or total is None, skipping: %s", row)
            return None

        #range checks
        if not (self.min_quantity <= quantity):
            logger.debug("Quantity is less than minimum quantity, skipping: %s", row)
            return None
        if not (self.min_price < price):
            logger.debug("Price is less than minimum price, skipping: %s", price)
            return None
        if not (self.min_total < total):
            logger.debug("Total is less than minimum total, skipping: %s", total)
            return None

        return ShopLink(
            order_id=str(order_id),
            timestamp=str(timestamp),
            item=str(item),
            quantity=quantity,
            price=price,
            total=total,
            payment_status=str(payment_status),
        )

    def validate(self, rows: Iterable[Dict[str, Any]]) -> List[ShopLink]:
        out = []
        for r in rows:
            rec = self.validate_distinct(r)
            if rec:
                out.append(rec)
        return out

if __name__ == "__main__":

    logger.info("Starting Order Pipeline")
    reader = Reader("C:/Users/HomePC/PycharmProjects/de-week3-advancedtesting-oyinlola-alasoluyi/shoplink.json", "json")
    raw = list(reader.read())
    for item in raw:
        print(item)
    logger.info("Read %d records", len(raw))
    validator = Validator()
    valid = validator.validate(raw)
    print(valid)
    for item in valid:
        print(item)
    print(f'"raw": {len(raw)}, "valid": {len(valid)}')


# def main():
#     logger.info("Starting Order Pipeline")
#
#     # Update this path to your actual JSON file location
#     json_file_path = "C:/Users/HomePC/PycharmProjects/de-week3-advancedtesting-oyinlola-alasoluyi/shoplink.json"  # or use the full path if needed
#
#     reader = Reader(json_file_path, "json")
#     raw = list(reader.read())
#     logger.info("Read %d records", len(raw))
#
#     validator = Validator()
#     valid = validator.validate(raw)
#
#     # Print each valid item
#     for item in valid:
#         print(item)  # Fixed: was printing 'valid' instead of 'item'
#
#     print(f'"raw": {len(raw)}, "valid": {len(valid)}')
#
#
# if __name__ == "__main__":
#     main()