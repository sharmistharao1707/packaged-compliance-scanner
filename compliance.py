def check_compliance(product):
    missing_fields = []

    if not product.get("product_name"):
        missing_fields.append("product_name")

    if not product.get("manufacturer"):
        missing_fields.append("manufacturer")

    if not product.get("mrp"):
        missing_fields.append("mrp")

    if not product.get("net_quantity"):
        missing_fields.append("net_quantity")

    if not product.get("consumer_care"):
        missing_fields.append("consumer_care")

    if len(missing_fields) == 0:
        return {
            "compliant": True,
            "message": "All basic required information was detected.",
            "missing_fields": []
        }

    return {
        "compliant": False,
        "message": "Some required information was not detected.",
        "missing_fields": missing_fields
    }