class CuentaAhorros:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    def depositar(self, dinero):
        self.__saldo += dinero

    def mostrar_saldo(self):
        print(f"Saldo actual: {self.__saldo}")

cuenta1 = CuentaAhorros("Laura", 500)

cuenta1.depositar(200)
cuenta1.mostrar_saldo()