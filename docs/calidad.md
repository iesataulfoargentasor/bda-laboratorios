# 3.1–3.2 · Seis noches de diferencia

**¿Qué control detectaría un cambio de valor si se mantienen las veinte filas?**

[Preparación inicial](empezar.md) · [3.1 Calidad](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/calidad/) · [3.2 Volumen](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/volumen/)


## 1. Compara los dos cierres

Desde la carpeta del proyecto abre `practicas/aprobado.csv` y `practicas/candidato.csv` en un editor sin guardar cambios. Sigue la clave de la primera reserva de Laredo. Identifica el valor que cambia y comprueba la suma por hotel. Puedes ejecutar en Python este fragmento desde la raíz.


```python
import csv
from collections import Counter
for nombre in ("aprobado", "candidato"):
    with open(f"practicas/{nombre}.csv", encoding="utf-8") as f:
        filas = list(csv.DictReader(f))
    noches = Counter()
    for r in filas:
        noches[r["hotel"]] += int(r["noches"])
    print(nombre, len(filas), len({r["id_reserva"] for r in filas}), noches, sum(noches.values()))
```


## 2. Mide sin crear un histórico de 500 GB

En el equipo compara una lectura con otra que también calcula SHA-256. Usa las medianas de las cinco pasadas de cada modalidad.


=== "Windows · PowerShell"

    ```powershell
    python practicas/medir_ut3.py 8 64
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/medir_ut3.py 8 64
    ```


Estima cuántos segundos ocuparía el histórico dividiendo sus bytes entre los bytes por segundo medidos. Identifica el efecto de la caché y explica por qué hace falta una medición en el sistema real.

## Tu evidencia

Incluye recuento de filas, claves distintas, noches del grupo y por hotel, mediana, CPU y unidades.

??? success "Contrasta tu interpretación"
    La reserva 1 cambia de 3 a 9. Laredo pasa de 12 a 18 y el grupo de 62 a 68. Las dos versiones conservan veinte claves. Una medición local no incluye la red de HDFS.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
