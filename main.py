from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from models.product import Product
from services.ocr import extract_text
from services.extractor import extract_product_details
from services.compliance import check_compliance
from PIL import Image
import io

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



@app.get("/")
def home():
    return {"message": "Packaged Compliance Checker Backend is running!"}


@app.post("/check-compliance")
def check_manual_compliance(product: Product):

    missing_fields = []

    if not product.product_name:
        missing_fields.append("product_name")

    if not product.manufacturer:
        missing_fields.append("manufacturer")

    if not product.mrp:
        missing_fields.append("mrp")

    if not product.net_quantity:
        missing_fields.append("net_quantity")

    if len(missing_fields) == 0:
        return {
            "compliant": True,
            "message": "All basic product information is present.",
            "missing_fields": []
        }

    return {
        "compliant": False,
        "message": "Some required product information is missing.",
        "missing_fields": missing_fields
    }


@app.post("/upload-image")
async def upload_image(file: UploadFile = File(...)):

    image_data = await file.read()

    image = Image.open(io.BytesIO(image_data))

    # Step 1: OCR
    extracted_text = extract_text(image)

    # Step 2: Extract product information
    product_details = extract_product_details(extracted_text)

    # Step 3: Check compliance
    compliance_result = check_compliance(product_details)

    return {
        "filename": file.filename,
        "extracted_text": extracted_text,
        "product": product_details,
        "compliance": compliance_result
    }