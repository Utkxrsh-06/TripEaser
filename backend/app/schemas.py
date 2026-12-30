from datetime import date
from typing import Literal
from pydantic import BaseModel, Field, ConfigDict, field_validator, model_validator

class ActivitySuggestion(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=2, max_length=120)
    description: str = Field(max_length=400)
    location: str = Field(max_length=160)
    time: str = Field(pattern=r"^([01]\d|2[0-3]):[0-5]\d$")
    duration_minutes: int = Field(ge=15, le=720)
    category: Literal["Sightseeing", "Food", "Culture", "Outdoors", "Travel", "Other"]
    estimated_cost: float | None = Field(default=None, ge=0, le=100000)
    notes: str = Field(max_length=240)

class ItineraryDay(BaseModel):
    model_config = ConfigDict(extra="forbid")
    day: int = Field(ge=1, le=16)
    summary: str = Field(max_length=300)
    activities: list[ActivitySuggestion] = Field(min_length=1, max_length=5)

class ItineraryResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    days: list[ItineraryDay] = Field(min_length=1, max_length=16)
    caveat: str = Field(max_length=500)

class ItineraryRequest(BaseModel):
    destination: str = Field(min_length=2, max_length=120)
    origin: str = Field(default="", max_length=120)
    start_date: date
    days: int = Field(ge=1, le=16)
    travelers: int = Field(ge=1, le=50)
    currency: Literal["USD", "EUR", "GBP", "INR", "CAD", "AUD", "JPY"]
    budget: float = Field(ge=0, le=10000000)
    interests: list[str] = Field(default_factory=list, max_length=15)
    pace: Literal["Relaxed", "Balanced", "Packed"] = "Balanced"

    @field_validator("interests")
    @classmethod
    def validate_interest_items(cls, value: list[str]) -> list[str]:
        if any(len(item) > 60 for item in value):
            raise ValueError("Each interest must be 60 characters or fewer.")
        return value

class AssistantRequest(BaseModel):
    question: str = Field(min_length=2, max_length=1200)
    trip: dict[str, str | int | float | list[str] | None] = Field(default_factory=dict)

    @field_validator("trip")
    @classmethod
    def validate_trip_summary(cls, value: dict[str, str | int | float | list[str] | None]) -> dict[str, str | int | float | list[str] | None]:
        if len(value) > 30:
            raise ValueError("Trip summary cannot have more than 30 fields.")
        for key, item in value.items():
            if len(key) > 64:
                raise ValueError("Trip summary field names must be 64 characters or fewer.")
            if isinstance(item, str) and len(item) > 500:
                raise ValueError("Trip summary string fields must be 500 characters or fewer.")
            if isinstance(item, list) and (len(item) > 30 or any(len(entry) > 120 for entry in item)):
                raise ValueError("Trip summary list fields exceed allowed limits.")
        return value

class AssistantResponse(BaseModel):
    answer: str = Field(min_length=1, max_length=4000)
    suggestions: list[str] = Field(default_factory=list, max_length=4)

class ExperienceSuggestion(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: str = Field(min_length=2, max_length=120)
    description: str = Field(max_length=400)
    category: Literal["Food", "Culture", "Market", "Outdoors", "Arts", "Other"]
    area_hint: str = Field(max_length=120)
    why_it_may_fit: str = Field(max_length=240)

class ExperienceResponse(BaseModel):
    model_config = ConfigDict(extra="forbid")
    suggestions: list[ExperienceSuggestion] = Field(min_length=1, max_length=8)
    caveat: str = Field(max_length=300)

class ExperienceRequest(BaseModel):
    destination: str = Field(min_length=2, max_length=120)
    interests: list[str] = Field(default_factory=list, max_length=15)
    categories: list[str] = Field(default_factory=list, max_length=6)

    @field_validator("interests", "categories")
    @classmethod
    def validate_string_items(cls, value: list[str]) -> list[str]:
        if any(len(item) > 60 for item in value):
            raise ValueError("Each item must be 60 characters or fewer.")
        return value

class ForecastRequest(BaseModel):
    latitude: float = Field(ge=-90, le=90)
    longitude: float = Field(ge=-180, le=180)
    start_date: date
    end_date: date

    @model_validator(mode="after")
    def validate_date_order(self) -> "ForecastRequest":
        if self.end_date < self.start_date:
            raise ValueError("end_date must be on or after start_date.")
        return self

class ForecastDay(BaseModel):
    date: date
    weather_code: int
    min_celsius: float | None
    max_celsius: float | None
    precipitation_probability: int | None

class ForecastResponse(BaseModel):
    provider: Literal["Open-Meteo"] = "Open-Meteo"
    generated_at: str
    forecast: list[ForecastDay]
    attribution: str = "Weather data by Open-Meteo; based on available numerical weather prediction models."
