import json
listaEquiposFulbol = [
    {"Nombre": "FC Barcelona", "Pais": "España", "nivelAtaque": 92, "nivelDefensa": 85},
    {"Nombre": "Real Madrid", "Pais": "España", "nivelAtaque": 90, "nivelDefensa": 88},
    {"Nombre": "Manchester City", "Pais": "Inglaterra", "nivelAtaque": 94, "nivelDefensa": 90}
]
jsonEquiposFulbol = json.dumps(listaEquiposFulbol, indent=2)
print(jsonEquiposFulbol)
