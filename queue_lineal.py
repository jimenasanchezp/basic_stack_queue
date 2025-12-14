class ColaLineal:
    # Reduje esto a 5 para que puedas probar el error de "lleno" rápidamente
    MAXTAMQ = 5 

    def __init__(self):
        self.frente = 0
        self.final = -1
        self.lista_cola = [None] * self.MAXTAMQ 

    def insertar(self, elemento):
        # Aquí está la lógica de la excepción que pediste
        if not self.cola_llena():
            self.final += 1
            self.lista_cola[self.final] = elemento
        else:
            # ESTO LANZA LA EXCEPCIÓN CUANDO SE LLENA
            raise Exception("Overflow en la cola: No caben más elementos.")

    def quitar(self):
        if not self.cola_vacia():
            valor = self.lista_cola[self.frente]
            self.frente += 1
            return valor
        else:
            raise Exception("Cola vacía")

    def frente_cola(self):
        if not self.cola_vacia():
            return self.lista_cola[self.frente]
        else:
            raise Exception("Cola vacía")

    def borrar_cola(self):
        self.frente = 0
        self.final = -1
        print("Cola reiniciada.")

    def cola_vacia(self):
        return self.frente > self.final

    def cola_llena(self):
        return self.final == self.MAXTAMQ - 1

# --- Menú Principal ---
def menu():
    cola = ColaLineal()
    while True:
        print("\n1. Insertar | 2. Quitar | 3. Ver Frente | 4. Salir")
        opc = input("Opción: ")

        try:
            if opc == "1":
                num = int(input("Número a insertar: "))
                cola.insertar(num)
                print(f"Insertado: {num}")
            
            elif opc == "2":
                print(f"Salio: {cola.quitar()}")
            
            elif opc == "3":
                print(f"Frente: {cola.frente_cola()}")
            
            elif opc == "4":
                break
                
        except Exception as error:
            # Aquí capturamos y mostramos la excepción de "Overflow"
            print(f"\n*** ¡CUIDADO!: {error} ***")

if __name__ == "__main__":
    menu()