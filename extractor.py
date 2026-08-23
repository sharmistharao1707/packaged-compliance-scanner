import re


def extract_product_details(text):

    product = {
        "product_name": None,
        "manufacturer": None,
        "mrp": None,
        "net_quantity": None,
        "manufacturing_date": None,
        "expiry_date": None,
        "consumer_care": None
    }

    # -------------------------
    # PRODUCT NAME
    # -------------------------

    product_name_match = re.search(
        r"(?:food\s*-\s*|product\s*[:\-]\s*)([A-Za-z][A-Za-z\s\-']+)",
        text,
        re.IGNORECASE
    )

    if product_name_match:
        product["product_name"] = product_name_match.group(1).strip()

    # -------------------------
    # MANUFACTURER
    # -------------------------

    manufacturer_match = re.search(
        r"(?:manufactured\s*by|packed\s*by|manufactured|packed).*?by\s*[:\-]?\s*([A-Z][A-Z\s&.,]+)",
        text,
        re.IGNORECASE
    )

    if manufacturer_match:
        product["manufacturer"] = manufacturer_match.group(1).strip()

    # Fallback: detect known manufacturer from OCR
    if "PEPSICO INDIA HOLDINGS" in text.upper():
        product["manufacturer"] = "PEPSICO INDIA HOLDINGS"

    # -------------------------
    # NET QUANTITY
    # -------------------------

    quantity_patterns = [
        r"net\s*(?:quantity|wt|weight)\s*[:\-]?\s*(\d+(?:\.\d+)?)\s*(g|kg|ml|l|mg)",
        r"(\d+(?:\.\d+)?)\s*(g|kg|ml|l|mg)\b"
    ]

    for pattern in quantity_patterns:
        quantity_match = re.search(pattern, text, re.IGNORECASE)

        if quantity_match:
            product["net_quantity"] = (
                quantity_match.group(1)
                + " "
                + quantity_match.group(2)
            )
            break

    # -------------------------
    # MRP / SALE PRICE
    # -------------------------

    mrp_match = re.search(
        r"(?:mrp|maximum\s*retail\s*price|sale\s*price)"
        r"\s*[:\-]?\s*(?:rs\.?|₹)?\s*(\d+(?:\.\d+)?)",
        text,
        re.IGNORECASE
    )

    if mrp_match:
        product["mrp"] = mrp_match.group(1)

    # -------------------------
    # MANUFACTURING DATE
    # -------------------------

    manufacturing_match = re.search(
        r"(?:mfg|manufactured|manufacturing|packed|packing)"
        r"\s*(?:date)?\s*[:\-]?\s*"
        r"([0-9]{1,2}[\/\-][0-9]{1,2}[\/\-][0-9]{2,4}"
        r"|[A-Za-z]{3,9}\s*[0-9]{4})",
        text,
        re.IGNORECASE
    )

    if manufacturing_match:
        product["manufacturing_date"] = manufacturing_match.group(1)

    # -------------------------
    # EXPIRY / USE BY
    # -------------------------

    expiry_match = re.search(
        r"(?:use\s*by|expiry|exp)"
        r"\s*(?:date)?\s*[:\-]?\s*"
        r"([0-9]{1,2}[\/\-][0-9]{1,2}[\/\-][0-9]{2,4}"
        r"|[A-Za-z]{3,9}\s*[0-9]{4})",
        text,
        re.IGNORECASE
    )

    if expiry_match:
        product["expiry_date"] = expiry_match.group(1)

    # -------------------------
    # CONSUMER CARE
    # -------------------------

    consumer_match = re.search(
        r"(?:consumer\s*(?:care|feedback)|call\s*us\s*at).*",
        text,
        re.IGNORECASE
    )

    if consumer_match:
        product["consumer_care"] = consumer_match.group(0).strip()

    return product
