import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from app.config import get_settings
from app.routers import ai, weather

settings = get_settings()
logging.basicConfig(level=settings.log_level)
app = FastAPI(title="TripEaser API", version="0.1.0", docs_url="/api/docs", redoc_url=None)
origins = [origin.strip() for origin in settings.cors_origins.split(",") if origin.strip() and origin.strip() != "*"]
if "*" in {origin.strip() for origin in settings.cors_origins.split(",")}:
    logging.warning("Ignoring wildcard '*' in CORS_ORIGINS; configure explicit origins instead.")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type"])
app.include_router(ai.router, prefix="/api/v1")
app.include_router(weather.router, prefix="/api/v1")

MAX_REQUEST_BYTES = 65_536

@app.middleware("http")
async def security_headers(request: Request, call_next):
    content_length = request.headers.get("content-length")
    if content_length is not None and (not content_length.isdigit() or int(content_length) > MAX_REQUEST_BYTES):
        return JSONResponse(status_code=413, content={"detail": "Request body is too large."})
    if request.method in {"POST", "PUT", "PATCH"} and content_length is None:
        body = await request.body()
        if len(body) > MAX_REQUEST_BYTES:
            return JSONResponse(status_code=413, content={"detail": "Request body is too large."})
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    response.headers["Permissions-Policy"] = "camera=(), microphone=(), geolocation=()"
    response.headers["Cross-Origin-Opener-Policy"] = "same-origin"
    if request.url.path.startswith("/api/v1/"):
        response.headers["Cache-Control"] = "no-store"
        response.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
    return response

@app.get("/api/v1/health")
async def health():
    return {"status": "ok", "service": "tripeaser-api", "version": app.version}

@app.exception_handler(Exception)
async def safe_error_handler(request: Request, exc: Exception):
    logging.error("Unhandled API error on %s", request.url.path)
    return JSONResponse(status_code=500, content={"detail": "An unexpected error occurred."})
