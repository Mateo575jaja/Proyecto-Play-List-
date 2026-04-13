from nodo import Nodo


class ListaSimple:
    def __init__(self):
        self.start = None
        self.end = None

    def is_empty(self) -> bool:
        return self.start is None

    def insertar_nodo_por_final(self, info):
        if self.is_empty():
            self.start = Nodo(info)
            self.end = self.start
        else:
            self.end.set_sig(Nodo(info))
            self.end = self.end.get_sig()

    def insertar_nodo_por_inicio(self, info):
        if self.is_empty():
            self.start = Nodo(info)
            self.end = self.start
        else:
            q = self.start
            self.start = Nodo(info)
            self.start.set_sig(q)

    def listar_nodos(self):
        if self.is_empty():
            print("La lista está vacía")
        else:
            actual = self.start
            while actual is not None:
                print(actual.get_dato())
                actual = actual.get_sig()
