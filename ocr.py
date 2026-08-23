import pytesseract

from PIL import Image, ImageEnhance, ImageFilter


# Tell Python exactly where Tesseract is installed
pytesseract.pytesseract.tesseract_cmd = (
    r"C:\Program Files\Tesseract-OCR\tesseract.exe"
)


def extract_text(image):
    # Crop the useful part of the product image
    width, height = image.size

    crop = image.crop((
        int(width * 0.15),
        int(height * 0.15),
        int(width * 0.85),
        int(height * 0.85)
    ))

    # Make the image larger
    crop = crop.resize(
        (crop.width * 3, crop.height * 3)
    )

    # Convert to grayscale
    crop = crop.convert("L")

    # Increase contrast
    crop = ImageEnhance.Contrast(crop).enhance(2)

    # Sharpen
    crop = crop.filter(ImageFilter.SHARPEN)

    # OCR using Python Tesseract
    text = pytesseract.image_to_string(
        crop,
        config="--psm 6"
    )

    return text