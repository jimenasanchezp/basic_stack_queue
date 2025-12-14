import sys

class PilaLineal:
    # Definimos la constante de tamaño máximo
    TAMPILA = 10 

    def __init__(self):
        """Constructor: Inicializa la pila como vacía"""
        self.cima = -1
        # Simulamos el array fijo
        self.listaPila = [None] * self.TAMPILA

    # -----------------------------------------------------------
    # Métodos de Estado
    # -----------------------------------------------------------
    def pilaVacia(self):
        return self.cima == -1

    def pilaLlena(self):
        return self.cima == self.TAMPILA - 1

    def limpiarPila(self):
        self.cima = -1
        print(">> La pila ha sido limpiada.")

    # -----------------------------------------------------------
    # Operaciones
    # -----------------------------------------------------------
    def insertar(self, elemento):
        if self.pilaLlena():
            # Aquí se lanza el error si está llena
            raise Exception("¡LA PILA ESTÁ LLENA! No se pueden agregar más elementos.")
        
        self.cima += 1
        self.listaPila[self.cima] = elemento

    def quitar(self):
        if self.pilaVacia():
            raise Exception("Pila vacía, no se puede extraer.")
        
        aux = self.listaPila[self.cima]
        self.cima -= 1
        return aux

    def cimaPila(self):
        if self.pilaVacia():
            raise Exception("Pila vacía, no hay elementos.")
        
        return self.listaPila[self.cima]

# -----------------------------------------------------------
# MENÚ INTERACTIVO
# -----------------------------------------------------------
def menu():
    mi_pila = PilaLineal()
    
    while True:
        print("\n" + "="*30)
        print("    MENÚ DE PILA LINEAL")
        print("="*30)
        print("1. Insertar elemento (Push)")
        print("2. Quitar elemento (Pop)")
        print("3. Mostrar cima (Top)")
        print("4. Limpiar pila")
        print("5. Verificar estado (Vacía/Llena)")
        print("6. Salir")
        
        opcion = input("\nSeleccione una opción: ")

        try:
            if opcion == "1":
                valor = input("Ingrese el valor a insertar: ")
                # Intentamos insertar. Si está llena, saltará al 'except'
                mi_pila.insertar(valor) 
                print(f"Elemento '{valor}' insertado correctamente.")

            elif opcion == "2":
                valor = mi_pila.quitar()
                print(f">> Elemento retirado: {valor}")

            elif opcion == "3":
                valor = mi_pila.cimaPila()
                print(f">> Elemento en la cima: {valor}")

            elif opcion == "4":
                mi_pila.limpiarPila()

            elif opcion == "5":
                if mi_pila.pilaVacia():
                    print(">> Estado: La pila está VACÍA.")
                elif mi_pila.pilaLlena():
                    print(">> Estado: La pila está LLENA.")
                else:
                    print(f">> Estado: La pila tiene elementos (Cima en índice {mi_pila.cima}).")

            elif opcion == "6":
                print("Saliendo del programa...")
                break
            
            else:
                print("Opción no válida. Intente de nuevo.")

        except Exception as e:
            # Aquí capturamos el error de Pila Llena o Pila Vacía
            print(f"\n[ERROR]: {e}")

if __name__ == "__main__":
    menu()