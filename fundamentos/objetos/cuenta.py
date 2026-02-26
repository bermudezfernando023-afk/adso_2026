class Cuenta:
    def __init__(self,nombre,documento,saldo):
        self.nombre=nombre
        self.documento=documento
        self.saldo=saldo
    def consultarSaldo(self):
        return self.saldo
    def consignar(self,monto):
        self.saldo+=monto
    def retirar(self, monto):
        if monto>self.saldo:
            return "fondos insuficientes"            
        else:
            self.saldo-=monto
            return "transaccion exitosa"

c1=Cuenta('Ana',111,500000)
print(c1.consultarSaldo())
c1.consignar(100000)
print(c1.consultarSaldo())
print(c1.retirar(100000))
print(c1.consultarSaldo())