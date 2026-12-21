# 3.7 · Integridad y recuperación del índice vectorial

**¿Por qué sigue apareciendo una queja de Laredo si recepción ya corrigió la opinión?**

[Preparación inicial](empezar.md) · [3.7 Integridad y recuperación del índice vectorial](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/integridad-vectorial/) · [Repasar la búsqueda de la UT2](retrieval.md)

## Vídeo · ¿Qué versión devuelve el buscador?

La opinión 1 decía «No pudimos pegar ojo en toda la noche». Ahora dice «Dormimos de maravilla, pero el aparcamiento nos salió carísimo». En MongoDB hay 24 documentos y en Qdrant, 24 puntos. Averigua si el buscador ha incorporado la corrección y deja una prueba que pueda repetir el siguiente turno.

<video controls playsinline preload="none" poster="../guia-integridad-vectorial-portada.jpg" aria-label="Cómo comprobar y reparar el índice de opiniones del hotel de Laredo" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-integridad-vectorial.mp4" type="video/mp4">
  <track kind="captions" src="../guia-integridad-vectorial.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

<a class="md-button md-button--primary" href="../bda-integridad-vectorial.ipynb" download="bda-integridad-vectorial.ipynb">Descargar bda-integridad-vectorial.ipynb</a>

[Descargar vídeo](guia-integridad-vectorial.mp4) · [Transcripción con tiempos](guia-integridad-vectorial.txt) · [Subtítulos](guia-integridad-vectorial.es.srt)

**Pausas para practicar**

- **00:20** · Prepara el perfil y abre el cuaderno.
- **01:01** · Predice qué dejaría pasar un simple recuento.
- **01:24** · Contrasta la huella, el modelo y su revisión.
- **01:46** · Identifica qué puntos faltan o sobran antes de reparar.
- **02:07** · Repite la sincronización. ¿Qué trabajo queda pendiente?
- **02:31** · Compara la colección reparada con una reconstruida desde MongoDB.
- **02:54** · Lee el texto y decide si responde a la pregunta.
- **03:16** · Cierra el parte con las pruebas y los tiempos.

!!! tip "Ampliación optativa del RA3"
    Si vienes del [cierre de las ocho](recuperacion.md), termina la recuperación manual y copia las evidencias antes de cambiar de perfil. Esta actividad complementa las pruebas de HDFS. La huella que vas a comparar aquí la calcula la aplicación sobre el texto de cada opinión.

## 1. Inicia el perfil en el equipo

Abre la terminal en la raíz de `bda-laboratorios`. Si tienes otro perfil activo, guarda el trabajo, sal de las consolas internas y ejecuta `python aula.py parar` en Windows o `python3 aula.py parar` en Ubuntu. Si ya está activo `ut3-vectorial`, continúa con la prueba.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut3-vectorial
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut3-vectorial
    ```

Espera al mensaje **Listo**. La primera descarga del modelo necesita Internet y ocupa unos 480 MB. El cálculo se realiza en CPU.

## 2. Ejecuta la prueba y abre JupyterLab

La primera orden simula la incidencia, la repara y reconstruye el índice en otra colección. La segunda muestra cómo entrar en JupyterLab.

=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut3-vectorial
    docker compose --profile ut3-vectorial exec vectores jupyter server list
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut3-vectorial
    docker compose --profile ut3-vectorial exec vectores jupyter server list
    ```

Busca **`Comprobación correcta ut3-vectorial`**. Si falta, conserva el primer error y consulta el [diagnóstico de aula](ayuda.md).

1. Entra en [JupyterLab](http://127.0.0.1:18888). Si te pide un token, copia el valor que sigue a `token=`. **Déjalo fuera de las capturas y de la entrega.**
2. Abre `bda-integridad-vectorial.ipynb`. Al iniciar, el programa copia el cuaderno si todavía no existe. Si quieres conservar tus anotaciones, trabaja en un duplicado.
3. Ejecuta las celdas en orden con **Mayús + Intro**. La prueba automática ya dejó el índice reparado. Reproduce la incidencia en el cuaderno antes de recoger las evidencias del fallo.

| Sistema | Colección de trabajo | Función |
|---|---|---|
| MongoDB | `hotel.opiniones_vectoriales_incidencia` | Conserva los 24 documentos, incluida la corrección de Laredo. |
| Qdrant | `bda_opiniones_incidencia` | Permite detectar y reparar las diferencias. |
| Qdrant | `bda_opiniones_reconstruccion` | Recibe los vectores recalculados desde la fuente corregida. |

Las tres colecciones están separadas de las que usaste en la UT2. El perfil comparte los datos de trabajo entre la prueba y el cuaderno. Evita lanzar `probar` mientras estás investigando el fallo.

## 3. Diagnostica antes de reparar

Puedes repetir los siguientes controles en celdas de Python. La llamada a `simular()` prepara de nuevo la incidencia en la copia de aula. Guarda antes cualquier resultado que quieras conservar.

```python
from hashlib import sha256
from motor_vectorial import Laboratorio

incidente = Laboratorio("incidencia")
diferencias = incidente.simular()
origen = incidente.origen()
puntos = incidente.puntos()
print(len(origen), len(puntos), diferencias)
print("MongoDB", origen[1]["texto"])
print("Qdrant", puntos[1]["texto"])
print("Huella actual", sha256(origen[1]["texto"].encode("utf-8")).hexdigest())
print("Huella registrada", puntos[1]["huella"])
print(puntos[1]["modelo"], puntos[1]["revision"])
```

Antes de abrir la solución, identifica qué documento falta, qué punto sobra y cuál representa un texto antiguo. ¿Cómo pueden coincidir los dos recuentos?

??? success "Contrasta el diagnóstico"
    La salida esperada es `{'faltan': [2], 'sobran': [99], 'desactualizados': [1]}`. El 99 compensa en el recuento la ausencia del 2. En la opinión 1, cambiar el texto mantiene el identificador, pero altera su huella. Compara los 64 caracteres de cada SHA-256.

## 4. Repara y comprueba la segunda pasada

Confirma que el punto 99 pertenece a la simulación y que el origen está completo. En este ejercicio, `retirar=True` permite quitar exclusivamente ese punto sobrante de la colección de incidencias.

```python
primera = incidente.sincronizar(retirar=True)
print("Reparación", primera)
print("Auditoría", incidente.auditar())
print("Segunda pasada", incidente.sincronizar())
```

Anota los identificadores recalculados y el tiempo de la primera pasada. Si nada ha vuelto a cambiar, la auditoría debe devolver tres listas vacías y la segunda pasada debe mostrar `indexados: []`. Explica por qué revisar una colección al día también requiere tiempo.

## 5. Reconstruye y compara

Regenera los vectores a partir de los documentos conservados en MongoDB. El programa utiliza otra colección para que puedas seguir consultando la reparada.

```python
from datos_opiniones import CASOS

reconstruido = Laboratorio("reconstruccion")
print("Reconstrucción", reconstruido.reconstruir())
print("Mismos datos asociados", incidente.puntos() == reconstruido.puntos())
for caso in CASOS:
    print(caso["consulta"])
    for coleccion in (incidente, reconstruido):
        print(coleccion.nombre)
        for punto in coleccion.buscar(caso["consulta"]):
            print(punto.id, round(punto.score, 6), punto.payload["texto"])
```

`puntos()` devuelve los identificadores y sus datos asociados. Para contrastar el comportamiento de los vectores, compara además los tres resultados de cada consulta, sus puntuaciones y sus textos. Si cambia el orden, revisa posibles empates. Si la opinión corregida aparece al preguntar por problemas de descanso, lee la frase completa antes de decidir si es relevante.

Vuelve a la sección 5 del cuaderno. Conserva las etiquetas de la UT2 y revisa una copia para el lote corregido. La opinión 1 deja de ser una queja por el descanso y pasa a ser una queja por el precio del aparcamiento. Justifica qué cambia al calcular la precisión y la exhaustividad con la nueva referencia.

!!! question "¿Qué has recuperado?"
    Has recalculado los vectores a partir de una fuente conservada. ¿Qué tendrías que guardar para poder repetir esta operación si perdieras también MongoDB? Distingue esta prueba de la restauración de una instantánea.

## Tu evidencia

| Momento | Qué guardar | Qué debes explicar |
|---|---|---|
| Incidencia | Recuentos, identificadores, huellas y versiones. | Qué error habría pasado inadvertido al contar. |
| Reparación | Cambios, segundos y auditoría posterior. | Por qué la segunda pasada ya no debería indexar puntos. |
| Reconstrucción | Tiempo, datos asociados y consultas comparadas. | Qué permite afirmar la coincidencia y qué sigue sin demostrarse. |

Relaciona el efecto sobre la búsqueda con la calidad del dato **(a)**, el trabajo necesario al aumentar el volumen con el riesgo y el coste **(b)** y la huella de aplicación con las sumas por tramos de HDFS **(c)**. Conserva las pruebas de la [práctica integradora de HDFS](recuperacion.md) para demostrar el funcionamiento del sistema de ficheros.

Guarda el cuaderno con sus salidas y descarga una copia al equipo antes de parar.

=== "Windows · PowerShell"

    ```powershell
    python aula.py parar
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py parar
    ```

## Reto final

**¿Recomendarías el buscador al resto de hoteles?** Entrega el cuaderno y una página para la responsable de Calidad. Muestra una consulta en la que el resultado sea útil y otra en la que haya que leer el texto con cuidado. Prueba una reformulación de la pregunta sin cambiar las etiquetas. Indica qué comprobarías mañana si recepción corrige otra reseña.

| Criterio de la ampliación | Evidencia que puedes defender | Puntos |
|---|---|---:|
| Procedencia | Sigue una reseña desde MongoDB hasta su punto de Qdrant. Explica qué modelo y qué texto utilizaste. | 2 |
| Recuperación | Compara los métodos con los mismos juicios de relevancia. Calcula precisión y cobertura y explica el filtro. | 2 |
| Diagnóstico | Explica las tres anomalías con identificadores y huellas, aunque los totales coincidan. | 2 |
| Mantenimiento | Contrasta las dos estrategias, el coste observado y las consultas posteriores. | 2 |
| Defensa individual | Justifica una recomendación con un acierto y una limitación. Explica qué pasos repetirías ante otra corrección. | 2 |

Esta rúbrica orienta la corrección de la ampliación. Las prácticas integradoras de HDFS mantienen sus propias evidencias y criterios.

!!! question "Del hotel a DocIA+"
    Imagina que, en lugar de una opinión, tienes un fragmento del reglamento del centro. ¿Qué guardarías para llevar al lector hasta el documento, la página y la versión vigente? Si cambia un artículo, explica cómo localizarías y actualizarías sus fragmentos. En esta práctica el resultado son las fuentes recuperadas. Un asistente que redacte una respuesta a partir de ellas sería una fase posterior.

[Volver a la recuperación semántica](retrieval.md) · [Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
