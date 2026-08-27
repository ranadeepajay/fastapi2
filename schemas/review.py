from pydantic import BaseModel, ConfigDict, Field


class ReviewCreate(BaseModel):

    rating: int = Field(
        ge=1,
        le=5
    )

    comment: str | None = Field(
        default=None,
        max_length=500
    )

    product_id: int = Field(
        gt=0
    )

    model_config = ConfigDict(
        extra="forbid"
    )


class ReviewUpdate(BaseModel):

    rating: int | None = Field(
        default=None,
        ge=1,
        le=5
    )

    comment: str | None = Field(
        default=None,
        max_length=500
    )

    model_config = ConfigDict(
        extra="forbid"
    )


class ReviewResponse(BaseModel):

    review_id: int
    rating: int
    comment: str | None
    product_id: int

    model_config = ConfigDict(
        from_attributes=True
    )