from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"), 
    #Cursos
    path('nuevoCurso', views.nuevoCurso, name="nuevoCurso"),
    path('agregarCurso', views.agregarCurso),
    path('listadoCursos', views.verCursos, name="listadoCurso"),
    path('editarCurso/<id>', views.editarCurso),
    path('eliminarCurso/<id>', views.eliminarCurso),
    path('actualizarCurso', views.actualizarCurso),
    #Matriculas
    path('nuevaMatricula', views.nuevaMatricula, name="nuevaMatricula"),
    path('agregarMatricula', views.agregarMatricula),
    path('listadoMatriculas', views.verMatriculas, name="listadoMatricula"),
    path('editarMatricula/<id>', views.editarMatricula),
    path('eliminarMatricula/<id>', views.eliminarMatricula),
    path('actualizarMatricula', views.actualizarMatricula),
    #Instructor
    path('nuevoInstructor', views.nuevoInstr),
    path('agregarInstructor', views.agregarInstructor),
    path('listadoInstructores', views.verInstructor),
    path('eliminarInstructor/<id>', views.eliminarInstructor)
]