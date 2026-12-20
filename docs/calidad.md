# 3.1–3.2 · Seis noches de diferencia

**¿Qué control detectaría un cambio de valor si se mantienen las veinte filas?**

[Preparación inicial](empezar.md) · [3.1 Calidad](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/calidad/) · [3.2 Volumen](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/volumen/)


## Vídeo · Veinte reservas y seis noches de más

Finanzas ha aprobado 62 noches y el panel muestra 68. En **5 minutos y 37 segundos** verás cómo localizar la diferencia por hotel y medir el tiempo que añade calcular la huella de un fichero. Puedes hacer toda la práctica en tu equipo sin arrancar Docker.

<video controls playsinline preload="none" poster="../guia-calidad-portada.jpg" aria-label="Seis noches de diferencia y coste de la verificación" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-calidad.mp4" type="video/mp4">
  <track kind="captions" src="../guia-calidad.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-calidad.mp4) · [Transcripción con tiempos](guia-calidad.txt) · [Subtítulos](guia-calidad.es.srt)

**Dos pausas para practicar**

- **01:51** · Suma las noches de las reservas 1, 2, 11, 15 y 20 en cada versión. ¿Qué parte de la diferencia explica Laredo?
- **03:43** · Localiza la mediana de las cinco pasadas. Después, en **04:26**, sustituye la velocidad del ejemplo por la que has medido tú.

## 1. Compara los dos cierres

Desde la carpeta del proyecto abre `practicas/aprobado.csv` y `practicas/candidato.csv` en un editor sin guardar cambios. Sigue la clave de la primera reserva de Laredo. Identifica el valor que cambia y comprueba la suma por hotel.

Guarda este fragmento como `comparar.py` en la raíz de `bda-laboratorios`, junto a la carpeta `practicas`.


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

En esa misma carpeta ejecuta `python comparar.py` en Windows o `python3 comparar.py` en Ubuntu. El primer número cuenta filas de datos y el segundo, identificadores distintos. En la salida de `Counter`, compara cada hotel por nombre, ya que el orden puede cambiar. El último número es el total de noches del grupo.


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


Para cada tamaño, resta la mediana de lectura a la mediana con SHA-256. La columna `real` indica el tiempo transcurrido. Registra el tiempo de CPU por separado.

??? example "Repite el cálculo del vídeo con tus medidas"
    En la muestra de 64 MiB del vídeo, la lectura tardó 0,039540 s y la lectura con huella, 0,222909 s. Calcular la huella añadió **0,183369 s**.

    Para estimar el tiempo total de lectura con huella de 500 GB, usa la velocidad de la fila SHA-256.

    1. Convierte el tamaño a MiB. 500.000.000.000 bytes ÷ 1.048.576 bytes/MiB ≈ 476.837,16 MiB.
    2. Divide por la velocidad. 476.837,16 MiB ÷ 287,1 MiB/s ≈ 1.661 s, unos **27,7 minutos**.
    3. Repite con tu velocidad. ¿Cómo cambiaría la estimación si el rendimiento se redujese a la mitad?

Los datos recién leídos pueden seguir en caché. Explica cómo afectaría eso al tiempo y qué falta medir en HDFS, por ejemplo, el tráfico de red y la carga de los nodos.

## Tu evidencia

Incluye filas, claves distintas, reserva afectada y noches por hotel y del grupo. Para 8 y 64 MiB, guarda ambas medianas, CPU, velocidad y tiempo añadido con sus unidades. Justifica tu estimación para 500 GB y explica sus límites.

??? success "Contrasta tu interpretación"
    La reserva 1 cambia de 3 a 9. Laredo pasa de 12 a 18 y el grupo de 62 a 68. Las dos versiones conservan veinte claves. Una medición local no incluye la red de HDFS.

[Siguiente práctica · Huellas y cliente HDFS](huellas.md) · [Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
