from fastapi import APIRouter

from app.shared.response import ApiResponse
from app.students.students_schemas import CreateStudentDto, Student, UpdateStudentDto
from app.students.students_service import students_service

router = APIRouter(
    prefix="/api/students",
    tags=["Students"],
)


@router.get("")
def find_all() -> ApiResponse[list[Student]]:
    data = students_service.find_all()
    return ApiResponse.success_response(
        data=data, message="Lista de estudiantes obtenida exitosamente"
    )


@router.get("/{id}")
def find_one(id: str) -> ApiResponse[Student]:
    data = students_service.find_one(id)
    return ApiResponse.success_response(
        data=data, message="Estudiante encontrado exitosamente"
    )


@router.post("", status_code=201)
def create(body: CreateStudentDto) -> ApiResponse[Student]:
    data = students_service.create(body)
    return ApiResponse.success_response(
        data=data, message="Estudiante creado exitosamente", status_code=201
    )


@router.patch("/{id}")
def update(id: str, body: UpdateStudentDto) -> ApiResponse[Student]:
    data = students_service.update(id, body)
    return ApiResponse.success_response(
        data=data, message="Estudiante actualizado exitosamente"
    )


@router.delete("/{id}")
def delete(id: str) -> ApiResponse[Student]:
    data = students_service.delete(id)
    return ApiResponse.success_response(
        data=data, message="Estudiante eliminado exitosamente"
    )
