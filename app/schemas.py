from pydantic import BaseModel, Field

class HouseFeatures(BaseModel):
    med_inc: float = Field(..., gt=0, description="Median income in block group (tens of thousands of USD)")
    house_age: float = Field(..., ge=0, le=100, description="Median house age in block group")
    ave_rooms: float = Field(..., gt=0, description="Average number of rooms per household")
    ave_bedrms: float = Field(..., gt=0, description="Average number of bedrooms per household")
    population: float = Field(..., gt=0, description="Block group population")
    ave_occup: float = Field(..., gt=0, description="Average number of household members")
    latitude: float = Field(..., ge=32.0, le=42.5, description="Block group latitude")
    longitude: float = Field(..., ge=-125.0, le=-114.0, description="Block group longitude")

    model_config = {
        "json_schema_extra": {
            "example": {
                "med_inc": 8.3252,
                "house_age": 41.0,
                "ave_rooms": 6.9841,
                "ave_bedrms": 1.0238,
                "population": 322.0,
                "ave_occup": 2.5556,
                "latitude": 37.88,
                "longitude": -122.23
            }
        }
    }

class PredictionResponse(BaseModel):
    predicted_house_price_usd: float
    model_version: str = "v1"
