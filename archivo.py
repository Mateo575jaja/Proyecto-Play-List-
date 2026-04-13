import os
import re


class Archivo:
    def __init__(self):
        self.ruta = None
        self.archivo_escritura = None
        self.archivo_lectura = None

    def escribir(self, registro: str) -> str:
        mensaje = "grabará un registro"
        try:
            self.archivo_escritura.write(registro + "\n")
        except Exception as e:
            mensaje = str(e)
        return mensaje

    def abrir_modo_lectura(self, ruta: str) -> str:
        mensaje = "El archivo está en **Modo lectura**"
        try:
            self.ruta = ruta
            self.archivo_lectura = open(ruta, "r", encoding="utf-8")
        except Exception as e:
            mensaje = str(e)
        return mensaje

    def cerrar_modo_lectura(self) -> str:
        mensaje = "¡El archivo en Modo lectura se cierra!"
        try:
            if self.archivo_lectura:
                self.archivo_lectura.close()
        except Exception as e:
            mensaje = str(e)
        return mensaje

    def abrir_modo_escritura(self, ruta: str) -> str:
        mensaje = "¡El archivo se abrirá en Modo escritura!"
        try:
            self.ruta = ruta
            self.archivo_escritura = open(ruta, "a", encoding="utf-8")
        except Exception as e:
            mensaje = str(e)
        print(f"mensaje método abrir_modo_escritura: {mensaje}")
        return mensaje

    def cerrar_modo_escritura(self) -> str:
        mensaje = "¡El archivo en **Modo escritura** se cierra!"
        try:
            if self.archivo_escritura:
                self.archivo_escritura.close()
        except Exception as e:
            mensaje = str(e)
        return mensaje

    def elimina_archivo(self, ruta: str) -> bool:
        print(f"cual es el valor de Ruta: {ruta}")
        try:
            if os.path.exists(ruta):
                os.remove(ruta)
                print("****Archivo Eliminado****")
                print(f"****: {os.path.abspath(ruta)}")
                return True
            else:
                return False
        except Exception as e:
            print(f"ERROR: {e}")
            return False

    def contador_lineas(self, arch: str) -> int:
        num_lineas = 0
        try:
            if not os.path.isfile(arch):
                return 0
            with open(arch, "r", encoding="utf-8") as f:
                for _ in f:
                    num_lineas += 1
        except IOError as e:
            print(e)
        return num_lineas

    def renombrar_archivo(self, nuevo_nombre: str):
        try:
            nombre_actual = "DatosEstudiante.txt"
            if os.path.exists(nombre_actual):
                os.rename(nombre_actual, nuevo_nombre)
                print("El archivo fue renombrado")
            else:
                print("No se puede renombrar el archivo")
        except Exception as e:
            print(f"***Error al renombrar: {e}*****")
