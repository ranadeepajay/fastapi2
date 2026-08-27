from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class ProductCreate(BaseModel):

    name: str = Field(
        min_length=1,
        max_length=100
    )

    description: str | None = Field(
        default=None,
        max_length=500
    )

    price: Decimal = Field(
        gt=0
    )

    quantity: int = Field(
        ge=0
    )

    model_config = ConfigDict(
        extra="forbid"
    )


class ProductUpdate(BaseModel):

    name: str | None = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    description: str | None = Field(
        default=None,
        max_length=500
    )

    price: Decimal | None = Field(
        default=None,
        gt=0
    )

    quantity: int | None = Field(
        default=None,
        ge=0
    )

    model_config = ConfigDict(
        extra="forbid"
    )


class ProductResponse(BaseModel):

    product_id: int
    name: str
    description: str | None
    price: Decimal
    quantity: int

    model_config = ConfigDict(
        from_attributes=True
    )