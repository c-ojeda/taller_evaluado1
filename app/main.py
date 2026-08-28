from fastapi import FastAPI, HTTPException, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.pets.pets_controller import router as pets_router
from app.shared.response import ApiResponse
from app.students.students_controller import router as students_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="FastAPI CRUD Students & Pets",
        description=(
            "API de un CRUD en memoria para la entidad Student y sus mascotas (Pet)"
        ),
        version="1.0",
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Registrar Routers
    app.include_router(students_router)
    app.include_router(pets_router)

    # Capturador para excepciones HTTP controladas (404 Not Found, 409 Conflict, etc.)
    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException):
        response = ApiResponse.error_response(
            message=str(exc.detail), status_code=exc.status_code
        )
        return JSONResponse(status_code=exc.status_code, content=response.model_dump())

    # Capturador para errores de validación de Pydantic (422 Unprocessable Entity -> 400 Bad Request)
    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ):
        response = ApiResponse.error_response(
            message="Error de validación en los datos de la petición", status_code=400
        )
        return JSONResponse(status_code=400, content=response.model_dump())

    # Capturador genérico para errores no controlados del servidor (500 Internal Server Error)
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        response = ApiResponse.error_response(
            message="Error interno del servidor", status_code=500
        )
        return JSONResponse(status_code=500, content=response.model_dump())

    return app


app = create_app()
