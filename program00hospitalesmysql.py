from services.servicehospitalesoracle import ServiceHospitalesOracledb
from utils.drawhospitales import dibujarHospitales
print("Program Hospitales MYSQL")
service = ServiceHospitalesOracledb()
print("1.- Mostrar todos los hospitales")
print("2.- Buscar hospital")
print("3.- Insertar nuevo hospital")
print("4.- Eliminar hospital")
print("5.- Modificar hospital")
print("Seleccione una opcion")
opcion = int(input())
if (opcion == 1):
    lista = service.getHospitales()
    dibujarHospitales(lista)
elif (opcion == 2):
    id = int(input("Introduzca id hospital: "))
    hosp = service.buscarHospital(id)
    print(f"{hosp.codigo} - {hosp.nombre} - {hosp.direccion} - {hosp.telefono} - {hosp.camas}")
elif (opcion == 3):
    id = int(input("Id del hospital: "))
    nombre = input("Nombre: ")
    direccion = input("Direccion: ")
    telefono = input("Telefono: ")
    camas = int(input("Numero de camas: "))
    respuesta = service.insertarHospital(id, nombre, direccion, telefono, camas)
    print(f"Hospitales insertados: {respuesta}")
elif (opcion == 4):
    id = int(input("Id del hospital a eliminar: "))
    respuesta = service.eliminarHospital(id)
    print(f"Hospitales eliminados: {respuesta}")
elif (opcion == 5):
    id = int(input("Id del hospital a modificar: "))
    nom = input("Nuevo nombre: ")
    dir = input("Nueva direccion: ")
    tel = input("Nuevo telefono: ")
    cam = int(input("Nuevo numero de camas: ")) 
    respuesta = service.modificarDepartamento(id, nom, dir,tel, cam)
    print(f"Hospitales modificados: {respuesta}")
print("Fin de programa")