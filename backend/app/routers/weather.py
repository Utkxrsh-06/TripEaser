from datetime import date, datetime, timedelta, timezone
import httpx
from fastapi import APIRouter, HTTPException
from app.schemas import ForecastDay, ForecastRequest, ForecastResponse

router = APIRouter(prefix="/weather", tags=["Weather"])

@router.post("/forecast", response_model=ForecastResponse)
async def forecast(request: ForecastRequest):
    today = datetime.now(timezone.utc).date()
    if request.end_date < request.start_date or request.start_date < today or request.end_date > today + timedelta(days=16):
        raise HTTPException(status_code=422, detail="Forecasts are available only for trip dates from today through the provider's 16-day forecast horizon.")
    params = {"latitude": request.latitude, "longitude": request.longitude, "daily": "weather_code,temperature_2m_min,temperature_2m_max,precipitation_probability_max", "start_date": request.start_date.isoformat(), "end_date": request.end_date.isoformat(), "timezone": "auto"}
    try:
        async with httpx.AsyncClient(timeout=httpx.Timeout(12, connect=4), headers={"User-Agent": "TripEaser/0.1 (travel planner)"}) as client:
            response = await client.get("https://api.open-meteo.com/v1/forecast", params=params)
            response.raise_for_status()
        daily = response.json().get("daily", {})
        days = [ForecastDay(date=date.fromisoformat(d), weather_code=int(code), min_celsius=low, max_celsius=high, precipitation_probability=rain) for d, code, low, high, rain in zip(daily.get("time", []), daily.get("weather_code", []), daily.get("temperature_2m_min", []), daily.get("temperature_2m_max", []), daily.get("precipitation_probability_max", []))]
        if not days:
            raise ValueError("No daily forecast returned")
        return ForecastResponse(generated_at=datetime.now(timezone.utc).isoformat(), forecast=days)
    except (httpx.HTTPError, ValueError, TypeError) as exc:
        raise HTTPException(status_code=502, detail="The weather provider could not return a forecast for these coordinates.") from exc
