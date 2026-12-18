def dibujarHospitales(lista):
    for hosp in lista:
        print(f"{hosp.codigo} - {hosp.nombre} - {hosp.direccion} - {hosp.telefono} - {hosp.camas}")