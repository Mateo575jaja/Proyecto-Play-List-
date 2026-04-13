class Nodo:
    def __init__(self, dato=None, ant=None, sig=None):
        self.dato = dato
        self.sig = sig
        self.ant = ant

    def get_dato(self): return self.dato
    def set_dato(self, dato): self.dato = dato

    def get_ant(self): return self.ant
    def set_ant(self, ant): self.ant = ant

    def get_sig(self): return self.sig
    def set_sig(self, sig): self.sig = sig
