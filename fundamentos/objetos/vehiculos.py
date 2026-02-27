class Vehiculo:
#una clase es un molde que me permite
#crear variables(objetos). 
    #constructor
    def __init__(self,placa,marca):
        self.placa=placa
        self.marca=marca
        print("objeto instanciado")
    def verDatos(self):
        return f"placa={self.placa} marca={self.marca}"
        #return "placa=",self.placa," marca=",self.marca

class Volqueta(Vehiculo):
    def __init__(self, placa, marca, capacidad):
        super().__init__(placa, marca)#constructor del padre
        self.capacidad=capacidad
    def verCapacidad(self):
        return self.capacidad

class Parquedero:
    def __init__(self,nombre):
        self.nombre=nombre
        self.listaVolquetas=[]
    
    def guardarVolqueta(self,volqueta):
        self.listaVolquetas.append(volqueta)
    
    def armarVolqueta(self,placa,marca,cap):
        #ejemplo composicion - diamante negro
        #tiempo de vida volqueta armada, depende del tiempo de 
        #vida el objeto que la contiene
        volqueta_armada=Volqueta(placa,marca,cap)
        self.listaVolquetas.append(volqueta_armada)
        #print("armaado exitoso")
    
    def verVolquetas(self):
        return self.listaVolquetas
    
    
            
v1=Volqueta("ppp333","foton",20)
v2=Volqueta("rty678","ford",40)
v3=Volqueta("vvv555","dodge",30)

ob=Parquedero("patio 1")
#ejemplo de agragación - diamante blanco
ob.guardarVolqueta(v1)
ob.guardarVolqueta(v2)
ob.guardarVolqueta(v3)
ob.armarVolqueta("oiu890","mack",50)


for v in ob.verVolquetas():
    print(v.verDatos())

del ob #eliminar poarqueadero

print(v1.verCapacidad())
print(v2.verCapacidad())
print(v3.verCapacidad())

#instancias ->objetos
# x=Vehiculo("abc123","chevrolet") 
# y=Vehiculo("ert333","foton") 
# print(x.verDatos())
# print(v1.verDatos()) 
# print(v1.verCapacidad())