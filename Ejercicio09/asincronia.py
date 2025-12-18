import asyncio
import random

async def consulta_bd_async(id):
    tiempo = random.randint(1, 5)
    print(f"Consulta {id} iniciada ({tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"Consulta {id} finalizada")

async def main():
    inicio = asyncio.get_event_loop().time()
    tareas = [
        consulta_bd_async(1),
        consulta_bd_async(2),
        consulta_bd_async(3)
    ]
    await asyncio.gather(*tareas)
    print("Tiempo total (async):",
        round(asyncio.get_event_loop().time() - inicio, 2), "s")

asyncio.run(main())
