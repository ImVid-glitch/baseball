from exceptions.perro_error import PerroError
class Perro:

    def __init__(self,nombre:str,color:str, onomatopeya:str):
        self.nombre = nombre
        self.color = color
        self.onomatopeya = onomatopeya

    def saludar(self) -> str:
        if self.onomatopeya != "guau":
            raise PerroError("Este perro esta fumando hierba wtf. No parece perro")
        
        return f"Hola, {self.nombre}, mucho gustito"