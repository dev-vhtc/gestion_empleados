class Empleado:
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo

    # Calcular salario con bonificación
    def calcular_salario(self):
        if self.cargo == "Gerente":
            return self.salario + 1000
        elif self.cargo == "Desarrollador":
            return self.salario + 500
        else:
            return self.salario

    # Guardar empleado en archivo
    def guardar_empleado(self):
        with open("empleados.txt", "a") as archivo:
            archivo.write(f"{self.nombre},{self.salario},{self.cargo}\n")

    # Generar reporte
    def generar_reporte(self):
        print("===== REPORTE DE EMPLEADO =====")
        print("Nombre:", self.nombre)
        print("Salario:", self.salario)
        print("Cargo:", self.cargo)
        print(f"Salario final: {self.calcular_salario():.2f} $US")

class Notificador:
    def enviar_notificacion(self, empleado, tipo):
        if tipo == "correo":
            print(f"Enviando correo a {empleado.nombre}")
        elif tipo == "sms":
            print(f"Enviando SMS a {empleado.nombre}")
        elif tipo == "whatsapp":
            print(f"Enviando WhatsApp a {empleado.nombre}")


class SistemaEmpleados:
    def __init__(self):
        self.empleados = []
        self.notificador = Notificador()

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        empleado.guardar_empleado()

    def mostrar_empleados(self):
        self.generar_reporte()

    def generar_reporte(self):
        for empleado in self.empleados:
            empleado.generar_reporte()
        total_salarios = sum(
            empleado.calcular_salario() for empleado in self.empleados
        )
        print(f"Total pagado en salarios: {total_salarios:.2f} $US")

    def notificar_empleado(self, empleado):
        self.notificador.enviar_notificacion(empleado, "correo")


# Programa principal
sistema = SistemaEmpleados()

empleado1 = Empleado("Juan Perez", 3000, "Gerente")

empleado2 = Empleado("Maria Lopez", 2500, "Desarrollador")

sistema.agregar_empleado(empleado1)
sistema.agregar_empleado(empleado2)

sistema.mostrar_empleados()

sistema.notificar_empleado(empleado1)
sistema.notificar_empleado(empleado2)
