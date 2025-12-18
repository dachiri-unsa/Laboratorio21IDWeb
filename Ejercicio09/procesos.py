from multiprocessing import Process
import time
import random
def consulta_bd(id):
    tiempo = random.randint(1, 5)
    print(f"Consulta {id} iniciada ({tiempo}s)")
    time.sleep(tiempo)
    print(f"Consulta {id} finalizada")

inicio = time.time()
procesos = []
for i in range(3):
    p = Process(target=consulta_bd, args=(i+1,))
    procesos.append(p)
    p.start()
for p in procesos:
    p.join()

print("Tiempo total (procesos):", round(time.time() - inicio, 2), "s")
