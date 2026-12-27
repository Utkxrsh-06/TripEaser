from fastapi import APIRouter
from app.schemas import AssistantRequest, AssistantResponse, ExperienceRequest, ExperienceResponse, ItineraryRequest, ItineraryResponse
from app.services.ai import ask_assistant, find_experiences, generate_itinerary

router = APIRouter(prefix="/ai", tags=["AI assistance"])

@router.post("/itinerary", response_model=ItineraryResponse)
async def create_itinerary(request: ItineraryRequest):
    return await generate_itinerary(request)

@router.post("/ask", response_model=AssistantResponse)
async def ask_trip_assistant(request: AssistantRequest):
    return await ask_assistant(request)

@router.post("/experiences", response_model=ExperienceResponse)
async def local_experience_ideas(request: ExperienceRequest):
    return await find_experiences(request)
