from fastapi import APIRouter, HTTPException
import base64
import binascii
import logging
from io import BytesIO
from apps.calculator.utils import analyze_image
from schema import ImageData
from PIL import Image

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post('')
async def run(data: ImageData):
    try:
        if "," not in data.image:
            raise HTTPException(status_code=400, detail="Invalid image format")
        
        image_data = base64.b64decode(data.image.split(",")[1])
        image_bytes = BytesIO(image_data)
        image = Image.open(image_bytes)
        responses = analyze_image(image, dict_of_vars=data.dict_of_vars)
        
        processed_data = responses if responses else []
        logger.info(f"Processed {len(processed_data)} responses")
        
        return {"message": "Image processed", "data": processed_data, "status": "success"}
    except binascii.Error:
        raise HTTPException(status_code=400, detail="Invalid base64 image data")
    except Exception as e:
        logger.error(f"Error processing image: {str(e)}")
        raise HTTPException(status_code=500, detail="Internal server error")
