#CRUD cancion 

from archivo import Archivo
from cancion import Cancion

ruta_archivo = "canciones.txt"
separador = "|"
"""
Manejo las caciones desde un archivo de texto
y Cada línea del archivo representa una canción con el formato:
id|nombre|artista|duracion|anioPublicacion"""


class CRUDcancion:
    def __init__(self):
        self.archivo = Archivo()

#--------------------------------
#      Agregar canciones
#--------------------------------

def crear(self, cancion: Cancion) -> str: #Toma el objeto cancio y retorna un mensaje 
    if self.buscar_id(cancion.get_id()) is not None:  #Miro si ya existe la cancion
        return f"Ya existe una cancion con ese ID {cancion.get_id}" 
    registro = (        #Si no existe arma la informacion que se va a guardar
        f"{cancion.get_id()}{separador}"
            f"{cancion.get_nombre()}{separador}"
            f"{cancion.get_artista()}{separador}"
            f"{cancion.get_duracion()}{separador}"
            f"{cancion.get_anio_publicacion()}"
    )
    self.archivo.abrir_modo_escritura(ruta_archivo) #Abre el archivo
    mensaje = self.archivo.escribir(registro) #Escribe en el final del archivo
    self.archivo.cerrar_modo_escritura() #Cierra archivo
    return f"Cancion guardada. {mensaje}"


#-----------------------------------
#       Leer
#-----------------------------------
def leer_todos(self) -> list[Cancion]:     # retorna una lista con las canciones del archivo
        

        canciones = [] #Una lista para guardar las canciones

        try:  #Por si el archivo no se deja abrir pase a except                                 
            self.archivo.abrir_modo_lectura(ruta_archivo)   #Abrir en modo lectura  

            for linea in self.archivo.archivo_lectura:   #Recorre el archivo        
                linea = linea.strip() #Borra los espacios                            
                if linea: #Mira si la linea esta vacia                                       
                    cancion = self._linea_a_cancion(linea) #El texto lo pasa a objeto 
                    if cancion:                                  
                        canciones.append(cancion)  #Mete el objeto a la lista             
            self.archivo.cerrar_modo_lectura()  #Cierra el archivo despues de leer            
        except Exception as e:  #Por si hay un error en el try               
            print(f"Error al leer: {e}")       
        return canciones                       
 
def buscar_por_id(self, id_buscar: str) -> Cancion | None:  #Busca por ID y si no existe no le da valor 
        for cancion in self.leer_todos(): #Reocorre las canciones del archivo         
            if cancion.get_id() == id_buscar: #Busca la cancion en los ID que ya estan 
                return cancion #Si lo encuentra retorna el objeto cancion                    
        return None  #Si no lo encuentra retorna None                              

#-----------------------------
#    Actualizar
#-----------------------------
def actualizar(self, id_buscar: str, cancion_nueva: Cancion) -> str: #recibe el ID buscado y la cancion nueva
     canciones = self.leer_todos() #Lee y guarda las caciones del archivo

     encontrado = False #Una bandera si encuntra la cancion

     nuevas_lineas = [] #Lista que guarda las lineas nuevas

     for c in canciones: #recorre las canciones de la memoria
          if c.get_id() == id_buscar: #Mira si el ID es el mismo que busca
               nuevas_lineas.append(
                     # si coincide, arma la linea con los datos nuevos
                    f"{cancion_nueva.get_id()}{separador}"
                    f"{cancion_nueva.get_nombre()}{separador}"
                    f"{cancion_nueva.get_artista()}{separador}"
                    f"{cancion_nueva.get_duracion()}{separador}"
                    f"{cancion_nueva.get_anio_publicacion()}"
                )
               encontrado = True #Dice q se encontro y reemplazo la cancion
          else: #Si el ID no coincide
               nuevas_lineas.append(# guarda la linea tal como estaba, sin modificar
                    f"{c.get_id()}{separador}{c.get_nombre()}{separador}"
                    f"{c.get_artista()}{separador}{c.get_duracion()}{separador}"
                    f"{c.get_anio_publicacion()}"
                    )
               if not encontrado: #Si no encuentra el ID
                    return f"No se encontro {id_buscar}"
               
               self._reescribir_archivo(nuevas_lineas) #sobreescribe el archivo con las lineas modificadas
               return f"Cancion con ID {id_buscar} actualizada"

#------------------
# Eliminar
#------------------
def eliminar(self, id_buscar: str) -> str: #Recibe la cancion a eliminar
     canciones = self.leer_todo() #Lee las cacnciones 
     encontrado = False #Bandera de que encontro la cacion que va a eliminar
     nuevas_lineas = [] #Lista vacia qye gaurda las lineas q se conservan 

     for c in canciones: #recorre las caciones de la lista
          if c.get_id() == id_buscar: #Mira si es el ID que busca
               encontrado = True #Encontro pero no la agrega a lista
          else: #Si no esta
               nuevas_lineas.append( #conservga las lineas como estaban 
                    f"{c.get_id()}{separador}{c.get_nombre()}{separador}"
                    f"{c.get_artista()}{separador}{c.get_duracion()}{separador}"
                    f"{c.get_anio_publicacion()}"
               )
          if not encontrado: #No se encontro
               return f"No se encontro cancion {id_buscar}"
          self._reescribir_archivo(nuevas_lineas)
          return f"Cancion con ID {id_buscar}, eliminada"