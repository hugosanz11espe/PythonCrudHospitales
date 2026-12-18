import oracledb
from models.hospital import Hospital

class ServiceHospitalesOracledb:
    def __init__(self):
        self.connection = oracledb.connect(user="system", password="oracle"
                , dsn="localhost/xe")


    def getHospitales(self):
        sql = "select * from HOSPITAL"
        cursor = self.connection.cursor()
        cursor.execute(sql)
        lista = []
        for row in cursor:
            hosp = Hospital()
            hosp.codigo = row[0]
            hosp.nombre = row[1]
            hosp.direccion = row[2]
            hosp.telefono = row[3]
            hosp.camas = row[4]
            lista.append(hosp)
        cursor.close()
        return lista 

    def buscarHospital(self, idhosp):
        sql = "select * from HOSPITAL where HOSPITAL_COD=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (idhosp, ))
        row = cursor.fetchone()
        hosp = Hospital()
        hosp.codigo = row[0]
        hosp.nombre = row[1]
        hosp.direccion = row[2]
        hosp.telefono = row[3]
        hosp.camas = row[4]
        cursor.close()
        return hosp 

    def insertarHospital(self, id, nombre, direccion, telefono, camas):
        sql = "insert into HOSPITAL values (:id, :nombre, :direccion, :telefono, :camas)"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, nombre, direccion, telefono, camas, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def eliminarHospital(self, id):
        sql = "delete from HOSPITAL where HOSPITAL_COD=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (id, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros

    def modificarDepartamento(self, id, nnombre, ndireccion, ntelefono, ncamas):
        sql = "update HOSPITAL set NOMBRE=:nombre, DIRECCION=:direcion, TELEFONO=:telefono, NUM_CAMA=:camas where HOSPITAL_COD=:id"
        cursor = self.connection.cursor()
        cursor.execute(sql, (nnombre, ndireccion, ntelefono, ncamas, id, ))
        registros = cursor.rowcount
        self.connection.commit()
        cursor.close()
        return registros