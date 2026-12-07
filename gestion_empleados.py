# Representa los datos del empleado
class Empleado:
    def __init__(self, nombre, salario, cargo):
        self.nombre = nombre
        self.salario = salario
        self.cargo = cargo


# Responsabilidad: calcular salarios
class CalculadoraSalario:
    def calcular(self, empleado):
        if empleado.cargo == "Gerente":
            return empleado.salario + 1000
        elif empleado.cargo == "Desarrollador":
            return empleado.salario + 500
        else:
            return empleado.salario


# Responsabilidad: guardar empleados
class RepositorioEmpleado:
    def guardar(self, empleado):
        with open("empleados.txt", "a") as archivo:
            archivo.write(
                f"{empleado.nombre},{empleado.salario},"
                f"{empleado.cargo}\n"
            )


# Responsabilidad: generar reportes
class GeneradorReporte:
    def __init__(self):
        self.calculadora = CalculadoraSalario()

    def generar(self, empleado):
        print("===== REPORTE DE EMPLEADO =====")
        print("Nombre:", empleado.nombre)
        print("Salario:", empleado.salario)
        print("Cargo:", empleado.cargo)
        print(
            "Salario final:",
            self.calculadora.calcular(empleado)
        )


# Responsabilidad: enviar notificaciones
class Notificador:
    def enviar_notificacion(self, empleado, tipo):
        if tipo == "correo":
            print(f"Enviando correo a {empleado.nombre}")
        elif tipo == "sms":
            print(f"Enviando SMS a {empleado.nombre}")
        elif tipo == "whatsapp":
            print(f"Enviando WhatsApp a {empleado.nombre}")


# Responsabilidad: coordinar el sistema
class SistemaEmpleados:
    def __init__(self):
        self.empleados = []
        self.repositorio = RepositorioEmpleado()
        self.reporte = GeneradorReporte()
        self.notificador = Notificador()

    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        self.repositorio.guardar(empleado)

    def mostrar_empleados(self):
        for empleado in self.empleados:
            self.reporte.generar(empleado)

    def notificar_empleado(self, empleado):
        self.notificador.enviar_notificacion(
            empleado, "correo"
        )


# Programa principal
sistema = SistemaEmpleados()

empleado1 = Empleado("Juan Perez", 3000, "Gerente")
empleado2 = Empleado("Maria Lopez", 2500, "Desarrollador")

sistema.agregar_empleado(empleado1)
sistema.agregar_empleado(empleado2)

sistema.mostrar_empleados()

sistema.notificar_empleado(empleado1)
sistema.notificar_empleado(empleado2)
