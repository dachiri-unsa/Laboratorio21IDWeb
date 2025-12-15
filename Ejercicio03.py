import math
class Figura:
    def perimetro():
        pass
    def area():
        pass
    def __str__(self):
        return f"\n-Area:{round(self.perimetro(),2)}\n-Perimetro:{round(self.area(),2)}"
class Rectangulo(Figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
    def perimetro(self):
        return 2*(self.ancho+self.alto)
    def area(self):
        return self.ancho*self.alto
    def __str__(self):
        return "Rectangulo" + super().__str__()
class Triangulo(Figura):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura
    def perimetro(self):
        # Tomamos un triangulo isosceles
        lado = math.sqrt((self.base / 2) ** 2 + self.altura ** 2)
        return self.base + 2 * lado
    def area(self):
        return self.base * self.altura / 2
    def __str__(self):
        return "Triangulo" + super().__str__()
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
    def perimetro(self):
        return math.pi * self.radio * 2
    def area(self):
        return math.pi * self.radio ** 2
    def __str__(self):
        return "Circulo" + super().__str__()
figuras = [
    Rectangulo(4,3),
    Triangulo(4,3),
    Circulo(4)
]
for figura in figuras:
    print(figura,"\n")
