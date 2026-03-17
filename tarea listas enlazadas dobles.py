class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.siguiente = None
        self.anterior = None


class ListaEnlazadaDoble:
    def __init__(self):
        self.cabeza = None

    # 1. Insertar al inicio
    def insertar_inicio(self, dato):
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            nuevo.siguiente = self.cabeza
            self.cabeza.anterior = nuevo
            self.cabeza = nuevo

    # 2. Eliminar nodos
    def eliminar(self, dato):
        aux = self.cabeza

        while aux is not None:
            if aux.dato == dato:
                break
            aux = aux.siguiente

        if aux is None:
            print("Dato no encontrado")
        else:
            if aux.anterior is not None:
                aux.anterior.siguiente = aux.siguiente
            else:
                self.cabeza = aux.siguiente

            if aux.siguiente is not None:
                aux.siguiente.anterior = aux.anterior

    # 3. Mostrar de forma inversa
    def mostrar_inverso(self):
        if self.cabeza is None:
            print("Lista vacía")
        else:
            aux = self.cabeza

            while aux.siguiente is not None:
                aux = aux.siguiente

            while aux is not None:
                print(aux.dato, end=" <-> ")
                aux = aux.anterior
            print("None")

    # 4. Insertar en una posición
    def insertar_posicion(self, pos, dato):
        nuevo = Nodo(dato)

        if pos == 0:
            self.insertar_inicio(dato)
            return

        aux = self.cabeza
        contador = 0

        while aux is not None and contador < pos - 1:
            aux = aux.siguiente
            contador += 1

        if aux is None:
            print("Posición inválida")
        else:
            nuevo.siguiente = aux.siguiente
            nuevo.anterior = aux

            if aux.siguiente is not None:
                aux.siguiente.anterior = nuevo

            aux.siguiente = nuevo

    # 5. Modificar posición
    def modificar_posicion(self, pos, nuevo_dato):
        aux = self.cabeza
        contador = 0

        while aux is not None:
            if contador == pos:
                aux.dato = nuevo_dato
                return
            aux = aux.siguiente
            contador += 1

        print("Posición inválida")

    # 6. Ordenar de mayor a menor
    def ordenar_mayor_menor(self):
        aux = self.cabeza

        while aux is not None:
            aux2 = aux.siguiente

            while aux2 is not None:
                if aux.dato < aux2.dato:
                    aux.dato, aux2.dato = aux2.dato, aux.dato
                aux2 = aux2.siguiente

            aux = aux.siguiente

    # 7. Ordenar de menor a mayor
    def ordenar_menor_mayor(self):
        aux = self.cabeza

        while aux is not None:
            aux2 = aux.siguiente

            while aux2 is not None:
                if aux.dato > aux2.dato:
                    aux.dato, aux2.dato = aux2.dato, aux.dato
                aux2 = aux2.siguiente

            aux = aux.siguiente

    # 8. Suma de todos los nodos
    def suma_nodos(self):
        aux = self.cabeza
        suma = 0

        while aux is not None:
            suma += aux.dato
            aux = aux.siguiente

        print("Suma total:", suma)

    # 9. Insertar al final
    def insertar_final(self, dato):
        nuevo = Nodo(dato)

        if self.cabeza is None:
            self.cabeza = nuevo
        else:
            aux = self.cabeza

            while aux.siguiente is not None:
                aux = aux.siguiente

            aux.siguiente = nuevo
            nuevo.anterior = aux

    # 10. Mostrar normal
    def mostrar(self):
        aux = self.cabeza

        while aux is not None:
            print(aux.dato, end=" <-> ")
            aux = aux.siguiente
        print("None")

    # 11. Insertar después de un elemento buscado
    def insertar_despues(self, buscado, dato):
        aux = self.cabeza

        while aux is not None:
            if aux.dato == buscado:
                break
            aux = aux.siguiente

        if aux is None:
            print("Elemento no encontrado")
        else:
            nuevo = Nodo(dato)

            nuevo.siguiente = aux.siguiente
            nuevo.anterior = aux

            if aux.siguiente is not None:
                aux.siguiente.anterior = nuevo

            aux.siguiente = nuevo


# ejemplo de prueba
lista = ListaEnlazadaDoble()

lista.insertar_inicio(5)
lista.mostrar()

lista.insertar_final(40)
lista.mostrar()

lista.insertar_despues(40,25)
lista.mostrar()

lista.insertar_posicion(2,15)
lista.mostrar()

lista.modificar_posicion(1,50)
lista.mostrar()

lista.mostrar_inverso()


lista.ordenar_menor_mayor()
lista.mostrar()

lista.ordenar_mayor_menor()
lista.mostrar()

lista.suma_nodos()

lista.eliminar(15)
lista.mostrar()