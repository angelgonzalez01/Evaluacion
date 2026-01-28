from django.shortcuts import render, redirect
from .models import Curso, Matricula, Instructor
from django.http import HttpResponse
from datetime import date, datetime, timedelta

from django.contrib import messages

# Create your views here.
def index(request):
    return render(request, "index.html")

def nuevoCurso(request):
    listadoInstructores = Instructor.objects.all()
    return render(request, "nuevoCurso.html", {'instructor': listadoInstructores})

def nuevoInstr(request):
    return render(request, "nuevoInstructor.html")

def nuevaMatricula(request):
    listadoCursos = Curso.objects.filter(estado = "Activo", capacidad__gt = 0)
    return render(request, "nuevaMatricula.html", {'Cursos': listadoCursos})

def verCursos(request):
    listadoCursos = Curso.objects.all()
    return render(request, "listadoCursos.html", {"Cursos": listadoCursos})

def verMatriculas(request):
    listadoMatriculas = Matricula.objects.all()
    return render(request, "listadoMatriculas.html", {"matriculas": listadoMatriculas})

def verInstructor(request):
    listadoInstructores = Instructor.objects.all()
    return render(request, "listadoInstructor.html", {"instructor": listadoInstructores})

def editarCurso(request, id):
    instructorListado = Instructor.objects.all()
    cursoEditar = Curso.objects.get(id = id)
    contexto = {
        "Cursos": cursoEditar,
        "instructor": instructorListado
    }
    return render(request, "editarCurso.html", contexto)

def editarMatricula(request, id):
    matriculaEditar = Matricula.objects.get(id = id)
    listadoCursos = Curso.objects.filter(estado = "Activo", capacidad__gt = 0).exclude(id=matriculaEditar.curso.id)

    contexto = {
        'matriculas': matriculaEditar,
        'Cursos': listadoCursos
    }
    return render(request, "editarMatricula.html", contexto)

from datetime import date, datetime, timedelta
from django.shortcuts import redirect, get_object_or_404
from django.contrib import messages
from .models import Matricula, Curso

def agregarMatricula(request):
    if request.method == "POST":
        nombre = request.POST['nombre']
        cedula = request.POST['cedula']
        fecha_str = request.POST['fecha']
        curso_id = request.POST['curso_id']

        curso = get_object_or_404(Curso, id=curso_id)

        # 🔹 Convertir fecha
        fecha = datetime.strptime(fecha_str, "%Y-%m-%d").date()
        hoy = date.today()
        limite = hoy + timedelta(days=30)

        # 🔹 Validar duplicado
        if Matricula.objects.filter(cedula=cedula, curso=curso).exists():
            messages.error(request, "Este estudiante ya está matriculado en este curso.")
            return redirect('/nuevaMatricula')

        # 🔹 Validar fecha pasada
        if fecha < hoy:
            messages.error(request, "No se permite una fecha pasada.")
            return redirect('/nuevaMatricula')

        # 🔹 Validar rango de 1 mes
        if fecha > limite:
            messages.error(request, "La fecha no puede ser mayor a un mes desde hoy.")
            return redirect('/nuevaMatricula')

        # 🔹 Validar cupos
        if curso.capacidad <= 0:
            messages.error(request, "Ya no hay cupos disponibles en este curso.")
            return redirect('/nuevaMatricula')

        # 🔹 Guardar matrícula
        Matricula.objects.create(
            nombre=nombre,
            cedula=cedula,
            fecha=fecha,
            curso=curso
        )

        # 🔹 Actualizar cupo
        curso.capacidad -= 1
        curso.save()

        messages.success(request, "✅ Se registró la matrícula correctamente.")
        return redirect('/')

def agregarInstructor(request):
    cedula = request.POST['cedula']
    apellido = request.POST['apellido']
    nombre = request.POST['nombre']
    titulacion = request.POST['titulacion']
    foto = request.FILES.get('foto')

    nuevoInstructor = Instructor.objects.create(
        cedula = cedula,
        apellido = apellido,
        nombre = nombre,
        titulacion = titulacion,
        fot = foto
    )

    messages.success(request, "Se agrego al instructor correctamente")
    return redirect('/')

def agregarCurso(request):
    nombre = request.POST['nombre']
    area = request.POST['area']
    duracion = request.POST ['duracion']
    cupos = request.POST['cupos']
    estado = request.POST['estado']
    Instructorid = request.POST.get('instructor_id')
    instructor = Instructor.objects.get(id=Instructorid)

    nuevoCurso = Curso.objects.create(
        nombre = nombre,
        area = area,
        duracion = duracion,
        capacidad = cupos,
        estado = estado,
        instructor = instructor
    )

    messages.success(request, "Se agrego el curso correctamente")
    return redirect('/')

def actualizarCurso(request):
    id = request.POST['id']
    nombre = request.POST['nombre']
    area = request.POST['area']
    duracion = request.POST ['duracion']
    cupos = request.POST['cupos']
    estado = request.POST['estado']
    Instructorid = request.POST.get('instructor_id')
    instructor = Instructor.objects.get(id=Instructorid)

    cursoEditar = Curso.objects.get(id = id)

    cursoEditar.nombre = nombre
    cursoEditar.area = area
    cursoEditar.duracion = duracion
    cursoEditar.capacidad = cupos
    cursoEditar.estado = estado
    cursoEditar.instructor = instructor

    cursoEditar.save()
    listadoCursos = Curso.objects.all()

    messages.success(request, "Se actualizo el curso correctamente")
    return render(request, "listadoCursos.html", {"Cursos": listadoCursos})

def actualizarMatricula(request):
    id = request.POST['id']
    cursoId = request.POST['curso_id']
    nombre = request.POST['nombre']
    cedula = request.POST['cedula']
    fecha = request.POST['fecha']
    curso = Curso.objects.get(id = cursoId)
    
    matriculaEditar = Matricula.objects.get(id=id)

    # curso anterior
    curso_anterior = matriculaEditar.curso

    # nuevo curso
    curso_nuevo = Curso.objects.get(id=cursoId)

    # Si cambió el curso
    if curso_anterior.id != curso_nuevo.id:

        # validar cupos del nuevo
        if curso_nuevo.capacidad <= 0:
            return HttpResponse("No hay cupos en el nuevo curso")

        # devolver cupo al curso anterior
        curso_anterior.capacidad += 1
        curso_anterior.save()

        # quitar cupo al nuevo curso
        curso_nuevo.capacidad -= 1
        curso_nuevo.save()

        matriculaEditar.curso = curso_nuevo

    # actualizar datos
    matriculaEditar.nombre = nombre
    matriculaEditar.cedula = cedula
    matriculaEditar.fecha = fecha
    matriculaEditar.save()

    messages.success(request, "Se actualizo la matricula correctamente")
    return redirect('/')

def eliminarCurso(request, id):

    cursoEliminar = Curso.objects.get(id = id)
    cursoEliminar.delete()

    listadoCursos = Curso.objects.all()

    messages.success(request, "Se elimino el curso correctamente")
    return render(request, "listadoCursos.html", {"Cursos": listadoCursos})

def eliminarInstructor(request, id):
    instructorEliminar = Instructor.objects.get(id = id)
    instructorEliminar.delete()

    listadoInstructores = Instructor.objects.all()

    messages.success(request, "Se elimino al instructor correctamente")
    return render(request, "listadoInstructor.html", {"instructor": listadoInstructores})

def eliminarMatricula(request, id):
    matriculaEliminar = Matricula.objects.get(id = id)
    cursoId = matriculaEliminar.curso.id

    editar = Curso. objects.get( id = cursoId)
    editar.capacidad = editar.capacidad + 1
    editar.save()

    matriculaEliminar.delete()

    listadoMatriculas = Matricula.objects.all()
    messages.success(request, "Se elimino la matricula correctamente")
    return render(request, "listadoMatriculas.html", {"matriculas": listadoMatriculas})