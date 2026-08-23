from pydantic import BaseModel


class Product(BaseModel):
    product_name: str
    manufacturer: str
    mrp: str
    net_quantity: str