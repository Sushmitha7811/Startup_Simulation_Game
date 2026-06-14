from fastapi import FastAPI

from app.api.v1.startup import (
    router as startup_router
)

app = FastAPI(
    title="Startup Simulator API"
)

app.include_router(
    startup_router
)