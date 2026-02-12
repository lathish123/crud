from fastapi import APIRouter, HTTPException
from fastapi.responses import JSONResponse
from app.services import get_all_products, get_product_by_id

router = APIRouter()

@router.get("/products")
def read_products():
    return get_all_products()

@router.get("/products/{product_id}")
def read_product(product_id: int):
    product = get_product_by_id(product_id)
    if product is None:
        return JSONResponse(status_code=404, content={"error": "Product not found"})
    return product
