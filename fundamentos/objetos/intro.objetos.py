#self esta clase
#explicar mas adelante los guiones en python
class Persona:
    #método constructor
    def __init__(self,nombre,documento):
        #print("Se activa el contructor")
        self.nombre=nombre
        self.documento=documento
    
    def verDatos(self):
        print(self.nombre," ", self.documento)
              
a=Persona("Maria",12345)
a.verDatos()
b=Persona("Jose",56765)
b.verDatos()




# v1=1
# v2=45
# lista=[1,45,78,3,"hola"]
# print(type(lista))