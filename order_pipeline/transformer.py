from typing import List, Dict, Any, Optional, Iterable
from order_pipeline.shoplink import ShopLink
from order_pipeline.reader import Reader
import csv
import json
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")


class Transformer:

    def __init__(self, dedupe_key=("order_id", "timestamp")):
        self.dedupe_key = dedupe_key

