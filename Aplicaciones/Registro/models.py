from django.db import models

class Instructor(models.Model):
    id = models.AutoField(primary_key=True)
    cedula = models.CharField(max_length=50)
    apellido = models.CharField(max_length=50)
    nombre = models.CharField(max_length=50)
    titulacion = models.CharField(max_length=50)
    fot = models.FileField(upload_to = "instructor", null=True, blank=True)


# Create your models here.
class Curso(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=50)
    area = models.CharField(max_length=50)
    duracion = models.IntegerField()
    capacidad = models.IntegerField()

    estados = [
        ('ACTIVO', 'Activo'),
        ('INACTIVO', 'Inactivo')
    ]

    estado = models.CharField(max_length=10, choices = estados, default = 'ACTIVO')

    instructor = models.ForeignKey(
        Instructor, on_delete = models.CASCADE, 
        related_name = "instructo",
        null=True, blank=True
    )

class Matricula(models.Model):
    id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    cedula = models.CharField(max_length=10)
    fecha = models.DateField()

    curso = models.ForeignKey(
        Curso, on_delete = models.CASCADE,
        related_name = "matriculas"
    )

    class Meta:
        unique_together = ('cedula', 'curso')