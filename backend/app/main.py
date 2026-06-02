from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api.routes import analytics, employees
from app.config import settings


def create_app() -> FastAPI:
    application = FastAPI(title="Salary Management API")

    application.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    application.include_router(employees.router)
    application.include_router(analytics.router)

    @application.get("/health")
    async def health():
        return {"status": "ok"}

    return application


app = create_app()
