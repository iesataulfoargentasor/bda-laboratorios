# 2.12 · Recuperación semántica de opiniones

**¿Le sirven a Calidad los tres primeros resultados?**

[Preparación inicial](empezar.md) · [2.12 Retrieval](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/retrieval/) · [Laboratorio de embeddings y Qdrant](vectorial.md)

## Vídeo · ¿Nos sirven las tres primeras opiniones?

«¿Qué huéspedes tuvieron problemas para descansar?» La responsable de Calidad necesita localizar las reseñas que explican el problema. Compara una búsqueda por palabra con una consulta por significado y decide qué resultados conviene revisar.

<video controls playsinline preload="none" poster="../guia-retrieval-portada.jpg" aria-label="Comparar la búsqueda literal y la recuperación semántica con Qdrant" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-retrieval.mp4" type="video/mp4">
  <track kind="captions" src="../guia-retrieval.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

<a class="md-button md-button--primary" href="../bda-retrieval.ipynb" download="bda-retrieval.ipynb">Descargar bda-retrieval.ipynb</a>

[Descargar vídeo](guia-retrieval.mp4) · [Transcripción con tiempos](guia-retrieval.txt) · [Subtítulos](guia-retrieval.es.srt)

**Guía de reproducción · 3 min 21 s**

- **00:37** · Decide qué quejas incluirías antes de mirar los resultados.
- **01:15** · Recupera tres opiniones y lee su contenido.
- **01:54** · Calcula la precisión y la cobertura con tus propios aciertos.
- **02:17** · Aplica el filtro de Laredo y revisa el denominador.
- **02:37** · Separa la evaluación de calidad de la medición de tiempos.

## 1. En el equipo · ut2-retrieval

Entra en la raíz de `bda-laboratorios`. Guarda el trabajo del perfil anterior y páralo con `python aula.py parar` en Windows o `python3 aula.py parar` en Ubuntu. El perfil de búsqueda reutiliza las colecciones del [laboratorio anterior](vectorial.md). Si empiezas aquí, el lanzador y la prueba preparan también los datos necesarios.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-retrieval
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-retrieval
    ```

Espera al mensaje **Listo**. Si es tu primer arranque, necesitas Internet para descargar las imágenes y el modelo. Consulta el token en la terminal y abre [JupyterLab](http://127.0.0.1:18888). Oculta el token en tu entrega.

```text
docker compose --profile ut2-retrieval exec vectores jupyter server list
```

Abre `bda-retrieval.ipynb`. Si prefieres conservar una copia sin cambios, descarga el fichero de esta página y súbelo con otro nombre. Trabaja en Jupyter con **Mayús + Intro** y guarda las salidas.

## 2. Decide qué significa relevante

Antes de lanzar la prueba automática, lee la muestra con esta celda. Haz una lista de las opiniones que incluirías para cada pregunta. Así evitarás cambiar tu criterio en función del orden que devuelva el buscador.

```python
from datos_opiniones import base, CASOS

for d in base():
    print(d["id"], d["hotel"], d["texto"])
```

| Pregunta de Calidad | Criterio de referencia | Palabra para la consulta literal |
|---|---|---|
| ¿Qué huéspedes tuvieron problemas para descansar? | No pudieron dormir o se despertaron involuntariamente. | `descansar` |
| ¿Quién se quejó del precio del aparcamiento? | Consideraron excesivo el coste de estacionar. | `aparcamiento` |
| ¿En qué estancias hubo problemas de limpieza en el baño? | Detectaron una deficiencia de higiene en el baño. | `limpieza` |

**Pausa.** ¿Incluirías la queja por el ruido durante el almuerzo? ¿Y una reseña que dice que el aparcamiento tenía un precio razonable? Contrasta tus decisiones con `CASOS` y conserva las etiquetas de referencia para comparar los dos métodos.

## 3. Compara los resultados

Vuelve a la terminal del equipo y lanza la prueba. Guarda las seis filas del informe y busca `Comprobación correcta ut2-retrieval`. Esta comprobación técnica permite que los métodos obtengan puntuaciones distintas.

=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-retrieval
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-retrieval
    ```

En el cuaderno, revisa los tres primeros puntos de la primera consulta. El programa codifica la pregunta con el mismo modelo de las opiniones y Qdrant compara los vectores mediante el coseno. La puntuación mide similitud. Para decidir si una respuesta es pertinente, lee el texto.

```python
from motor_vectorial import Laboratorio, metricas

lab = Laboratorio()
caso = CASOS[0]
resultados = lab.buscar(caso["consulta"], k=3)
for p in resultados:
    print(p.id, round(p.score, 3), p.payload["hotel"], p.payload["texto"])

for fila in lab.evaluar():
    print(fila)
```

La búsqueda literal busca una subcadena en cada texto en minúsculas y toma hasta tres coincidencias por orden de identificador. En la primera pregunta, encuentra `descansar` en la opinión 5. ¿Se quejaba esa familia? Busca un ejemplo en el que el método vectorial acierte o se equivoque y explica la diferencia.

## 4. Calcula la precisión y la cobertura

Para cada pregunta, compara los identificadores recuperados con la referencia. Conserva las tres posiciones incluso si el método literal devuelve menos resultados. Cada plaza vacía aporta cero aciertos.

| Medida | Cálculo para los tres primeros | Ejemplo con 2 aciertos y 4 relevantes |
|---|---|---|
| Precisión · P@3 | Aciertos ÷ 3 | 2 ÷ 3 ≈ 66,7 % |
| Cobertura · R@3 | Aciertos ÷ relevantes de la referencia | 2 ÷ 4 = 50 % |

El ejemplo ilustra el cálculo. Usa tus cifras y revisa los valores `P@k` y `R@k` de la prueba, donde `k` vale 3. Con cuatro opiniones relevantes, ¿cuál es la cobertura máxima que pueden ofrecer tres posiciones?

??? success "Comprueba el límite"
    Incluso con tres aciertos solo recuperarías tres de las cuatro opiniones relevantes. La cobertura máxima sería del 75 % y la precisión del 100 %.

??? example "Después de calcular tus resultados · Una ejecución real en Docker"
    En la [prueba del laboratorio](https://github.com/iesataulfoargentasor/bda-laboratorios/actions/runs/50904827382/job/157134209987), la consulta de descanso devolvió estos identificadores.

    | Método | ID en orden | Aciertos | P@3 | R@3 |
    |---|---|---:|---:|---:|
    | Literal | 5 | 0 | 0 % | 0 % |
    | Vectorial | 5, 3, 4 | 2 | 66,7 % | 50 % |

    La opinión 5 habla de descansar, pero sus huéspedes durmieron de maravilla. Si Calidad lee solo el primer resultado, pierde las dos quejas que aparecen después. Además, la opinión 1, «No pudimos pegar ojo», queda fuera de las tres primeras. Prueba «¿Quién no pudo dormir por la noche?» y explica qué cambia. Mantén las etiquetas originales para comparar ambas preguntas. El orden de esta ejecución sirve para razonar sobre los errores, no es una lista que tengas que reproducir de memoria.

## 5. Limita la consulta a Laredo

Aplica el filtro de hotel en la propia búsqueda. Si filtras después de recuperar solo tres resultados globales, puedes perder opiniones de Laredo que quedaron fuera de los tres primeros puestos.

```python
filtrados = lab.buscar(caso["consulta"], hotel="Laredo", k=3)
referencia = [d["id"] for d in base()
              if d["hotel"] == "Laredo" and d["id"] in caso["relevantes"]]
for p in filtrados:
    print(p.id, p.payload["hotel"], p.payload["texto"])
print("Referencia de Laredo", referencia)
print(metricas([p.id for p in filtrados], referencia, k=3))
```

En Laredo son relevantes las opiniones 1 y 4. Si recuperas ambas, puedes cubrir el 100 % de las quejas aunque la tercera opinión no sea relevante. ¿Cómo variaría la precisión si pidieras dos resultados?

## 6. Opcional · Compara la latencia con 3.000 opiniones

En el apartado 5 del cuaderno cambia `ejecutar_escala` a `True` o usa la celda siguiente. La primera carga puede tardar varios minutos en CPU. El conjunto sintético utiliza otra colección y carece de juicios de relevancia. Resérvalo para comparar tiempos.

```python
grande = Laboratorio("escala")
informe = grande.preparar(n=3000)
print("Puntos indexados", len(informe["indexados"]), "Segundos", informe["segundos"])
for indice in (lab, grande):
    print(indice.nombre, indice.medir(repeticiones=5))
```

Para cada tamaño se prepara el vector de la pregunta y se hace una consulta de calentamiento. Después se cronometran cinco consultas a Qdrant desde el cliente, incluida la recepción de los resultados. Anota `puntos`, las cinco medidas `ms` y `mediana_ms`. El tiempo de generar el vector y la preparación del índice quedan fuera de esas cinco mediciones.

| Colección | Puntos observados | Cinco pasadas en ms | Mediana en ms |
|---|---|---|---|
| `bda_opiniones` | | | |
| `bda_opiniones_escala` | | | |

Mantén la misma pregunta, equipo y número de resultados. Si la mediana apenas varía, repite el ensayo y comenta cómo pueden influir la caché y la carga del equipo. Evita extrapolar la latencia del aula a un servicio en producción.

## Tu evidencia

**Ampliación del RA2 · a y d.** Guarda el cuaderno y entrega las seis comparaciones con sus identificadores, precisión y cobertura. Explica un acierto o una omisión, el efecto del filtro y qué método recomendarías para cada necesidad. Si hiciste la ampliación, añade las medianas y explica qué parte has medido.

[Siguiente práctica · Integridad vectorial](integridad-vectorial.md) · [Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
