import threading
import time
import random
def consulta_bd(id):
    tiempo = random.randint(1, 5)
    print(f"Consulta {id} iniciada ({tiempo}s)")
    time.sleep(tiempo)
    print(f"Consulta {id} finalizada")
inicio = time.time()
hilos = []
for i in range(3):
    hilo = threading.Thread(target=consulta_bd, args=(i+1,))
    hilos.append(hilo)
    hilo.start()
for hilo in hilos:
    hilo.join()
print("Tiempo total (hilos):", round(time.time() - inicio, 2), "s")
