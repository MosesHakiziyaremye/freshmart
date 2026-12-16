
from fastapi import FastAPI, Depends, HTTPException, status

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from .database import Base, engine, get_db
from . import models, schemas


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FreshMart API",
    version="1.0.0"
)


@app.get("/health")
def health():

    return {
        "status": "healthy",
        "service": "freshmart-backend"
    }


@app.get("/api/products", response_model=list[schemas.ProductOut])
def list_products(db: Session = Depends(get_db)):

    return db.query(models.Product).order_by(
        models.Product.id.desc()
    ).all()


@app.post(
    "/api/products",
    response_model=schemas.ProductOut,
    status_code=status.HTTP_201_CREATED
)
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db)
):

    record = models.Product(**product.model_dump())

    db.add(record)

    try:
        db.commit()
        db.refresh(record)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=409,
            detail="A product with this SKU already exists"
        )

    return record


@app.delete(
    "/api/products/{product_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    record = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if record is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    db.delete(record)
    db.commit()

    return None
