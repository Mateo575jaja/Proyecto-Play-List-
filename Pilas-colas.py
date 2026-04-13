#reproducir y guardar en historial

from nodo import Nodo        # ya existe en el proyecto
from cancion import Cancion  # ya existe en el proyecto
 
 
class Pila:
 
    def __init__(self):
        self.__tope = None    # cima de la pila, al inicio vacia
        self.__tamanio = 0    # contador 
 
    def push(self, cancion: Cancion) -> str:
        nuevo_nodo = Nodo(cancion)          # crea un nodo con la cancion
        nuevo_nodo.set_sig(self.__tope)     # el nuevo nodo apunta al tope anterior
        self.__tope = nuevo_nodo            # el nuevo nodo pasa a ser el tope
        self.__tamanio += 1                 # incrementa el contador
        return f"'{cancion.get_nombre()}' agregada al historial"
 
    def pop(self) -> Cancion:
        if self.is_empty():                 # si la pila esta vacia no hay nada que sacar
            return None
        cancion = self.__tope.get_dato()    # obtiene la cancion del tope
        self.__tope = self.__tope.get_sig() # el tope avanza al siguiente nodo
        self.__tamanio -= 1                 # decrementa el contador
        return cancion
 
    def peek(self) -> Cancion:
        if self.is_empty():                 # si esta vacia no hay cima
            return None
        return self.__tope.get_dato()       # retorna la cima sin modificar la pila
 
    def is_empty(self) -> bool:
        return self.__tope is None          # si el tope es None la pila esta vacia
 
    def listar(self):
        if self.is_empty():
            print("La pila esta vacia")
            return
        actual = self.__tope               # empieza desde el tope
        print("\n── Historial (mas reciente primero) ──")
        while actual is not None:          # recorre mientras haya nodos
            print(actual.get_dato())
            actual = actual.get_sig()      # avanza al siguiente nodo
 
    def get_tamanio(self) -> int:
        return self.__tamanio
 
 
# ── Metodo que posiblemente salga en el parcial ──
 
def reproducir_siguiente(cola, historial: Pila) -> str:
    # saca la primera cancion de la cola y la guarda en el historial
    if cola.is_empty():                    # si no hay canciones en cola no hace nada
        return "No hay canciones en la lista de reproduccion"
    cancion = cola.dequeue()               # saca la primera cancion de la cola (FIFO)
    historial.push(cancion)               # la apila en el historial (LIFO)
    return f"Reproduciendo: {cancion.get_nombre()} - {cancion.get_artista()}"
 
 
# ── Prueba ──
if __name__ == "__main__":
    from cola import Cola
 
    cola = Cola()
    historial = Pila()
 
    c1 = Cancion("001", "Blinding Lights", "The Weeknd", 200, "2019")
    c2 = Cancion("002", "Bohemian Rhapsody", "Queen", 354, "1975")
    c3 = Cancion("003", "Levitating", "Dua Lipa", 203, "2020")
 
    cola.enqueue(c1)
    cola.enqueue(c2)
    cola.enqueue(c3)
 
    print(reproducir_siguiente(cola, historial))  # reproduce c1
    print(reproducir_siguiente(cola, historial))  # reproduce c2
    print(reproducir_siguiente(cola, historial))  # reproduce c3
    print(reproducir_siguiente(cola, historial))  # cola vacia
 
    historial.listar()  # muestra el historial, c3 aparece primero