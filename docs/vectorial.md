# 2.10–2.11 · De una opinión a un vector

**¿Cómo encontrarías una queja sobre el descanso si el cliente escribió «No pudimos pegar ojo en toda la noche»?**

[Preparación inicial](empezar.md) · [2.10 Embeddings](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/embeddings/) · [2.11 Qdrant](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/qdrant/)

## Vídeo · ¿Quién no pudo descansar en Laredo?

Calidad ha recibido dos reseñas del mismo hotel. Una familia escribió que no pudo pegar ojo. Otra cuenta que vino a descansar y durmió de maravilla. Si buscas `descansar`, ¿qué mensaje recibirá la responsable? Prepara un índice vectorial para ensayar otra forma de búsqueda.

<video controls playsinline preload="none" poster="../guia-vectorial-portada.jpg" aria-label="Opiniones de Laredo, embeddings y Qdrant" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-vectorial.mp4" type="video/mp4">
  <track kind="captions" src="../guia-vectorial.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

<a class="md-button md-button--primary" href="../bda-vectorial.ipynb" download="bda-vectorial.ipynb">Descargar bda-vectorial.ipynb</a>

[Descargar vídeo](guia-vectorial.mp4) · [Transcripción con tiempos](guia-vectorial.txt) · [Subtítulos](guia-vectorial.es.srt)

**Guía de reproducción · 3 min 19 s**

- **00:36** · Prepara el perfil y abre JupyterLab.
- **01:15** · Sigue la opinión 1 desde MongoDB hasta su vector.
- **01:56** · Interpreta el coseno y reconoce los componentes de un punto de Qdrant.
- **02:38** · Decide qué comparar además del número de puntos.

## 1. En el equipo · ut2-vectorial

Abre la terminal en la raíz de `bda-laboratorios`. Si tienes otro perfil activo, guarda tus evidencias y ejecuta `python aula.py parar` en Windows o `python3 aula.py parar` en Ubuntu. Elige la pestaña correspondiente y espera al mensaje **Listo** antes de lanzar la segunda orden.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-vectorial
    python aula.py probar ut2-vectorial
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-vectorial
    python3 aula.py probar ut2-vectorial
    ```

La primera vez necesitas Internet para las imágenes y para el modelo, que ocupa unos 480 MB. El modelo se guarda en un volumen y se ejecuta en CPU. Si falla la descarga, conserva el primer error, comprueba la conexión y consulta el [diagnóstico de aula](ayuda.md).

Busca `Comprobación correcta ut2-vectorial`. La prueba prepara 24 opiniones ficticias y comprueba la correspondencia entre documentos y puntos. Esta colección es independiente de las seis opiniones de [PyMongo](pymongo.md).

## 2. Abre el cuaderno

En la misma terminal del equipo, consulta la sesión de Jupyter.

```text
docker compose --profile ut2-vectorial exec vectores jupyter server list
```

1. Abre [JupyterLab](http://127.0.0.1:18888). Si pide un token, copia lo que sigue a `token=` en la terminal. **Ocúltalo en las capturas y en la entrega.**
2. Abre `bda-vectorial.ipynb`. El lanzador copia el cuaderno si falta y conserva tu trabajo si ya existe. Para empezar otra copia, descarga el cuaderno de esta página y súbelo con otro nombre.
3. Ejecuta las celdas en orden con **Mayús + Intro**. Para reproducir las comprobaciones siguientes, usa celdas del mismo cuaderno.

| Desde dónde | Destino | Dirección |
|---|---|---|
| Navegador del equipo | JupyterLab | `http://127.0.0.1:18888` |
| Python en Jupyter | MongoDB | `mongodb://mongo:27017` |
| Python en Jupyter | Qdrant | `http://qdrant:6333` |

## 3. Sigue una opinión

Lee las opiniones 1 y 5. Comparten hotel. ¿Cuál corresponde a una incidencia de descanso? Anota el identificador que enviarías a Calidad antes de consultar el índice.

```python
from motor_vectorial import Laboratorio, MODELO, REVISION, codificar

lab = Laboratorio()
documentos = lab.origen()
for i in (1, 5):
    print(i, documentos[i]["hotel"], documentos[i]["texto"])

vector = codificar([documentos[1]["texto"]])[0]
print(MODELO, REVISION)
print(len(vector), vector[:5])
```

El modelo multilingüe transforma el texto en un vector de 384 valores. Esos cinco primeros números permiten inspeccionar el formato. Para comparar la dirección de los vectores mediante el coseno se utilizan las 384 componentes.

## 4. Contrasta MongoDB y Qdrant

El documento original está en `hotel.opiniones_vectoriales`. El punto de `bda_opiniones` conserva su identificador, el vector y datos asociados que Qdrant llama *payload*. Comprueba el texto y el hotel, fíjate en la dimensión y compara los identificadores de los dos conjuntos.

```python
punto = lab.q.retrieve(lab.nombre, ids=[1], with_vectors=True)[0]
print(punto.id, punto.payload["hotel"], punto.payload["texto"])
print("Dimensión del punto", len(punto.vector))
print("Mismos identificadores", set(documentos) == set(lab.puntos()))
print(lab.auditar())
```

**Pausa.** Si desaparece el punto 1 y aparece el 25, ¿cuántos puntos quedan? ¿Cuál de los controles lo detecta? Razona sobre el ejemplo sin alterar la colección.

??? success "Contrasta tu interpretación"
    Seguirían siendo 24. La comparación de identificadores fallaría. La auditoría señalaría que falta el 1 y sobra el 25. En la colección de partida, las listas `faltan`, `sobran` y `desactualizados` deben estar vacías. La auditoría contrasta identificadores y datos asociados. La calidad de la búsqueda se comprobará con consultas.

## Tu evidencia

**Ampliación del RA2 · a y d.** Guarda el cuaderno con sus salidas y descárgalo desde JupyterLab. Muestra la opinión elegida, el modelo y su revisión, la dimensión, el punto y la auditoría. Explica qué permite reutilizar MongoDB y qué aporta Qdrant para responder a una pregunta nueva.

[Siguiente práctica · Evaluar el retrieval](retrieval.md) · [Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
