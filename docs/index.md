---
hide:
  - toc
  - navigation
  - title
title: Laboratorios de Big Data Aplicado
---
<div class="portada" markdown>

<small>IES Ataúlfo Argenta · Big Data Aplicado · 2026/27</small>

## ¿Qué cifra llevarías a dirección a las ocho?

Finanzas cerró el día con **62 noches**. El panel del grupo hotelero muestra **68**. Sigue una reserva desde la recepción hasta el informe y comprueba qué ocurrió antes de autorizar su publicación.

[Preparar mi equipo :material-arrow-right:](empezar.md){ .md-button }

</div>

## ¿Es tu primera vez en el laboratorio?

En **3 minutos y 15 segundos** descubrirás cómo preparar el equipo, abrir tu primera práctica y demostrar por qué cinco reservas de Laredo suman doce noches.

<video controls playsinline preload="none" poster="laboratorios-portada.jpg" aria-label="Guía de inicio de los laboratorios de Big Data Aplicado" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="laboratorios.mp4" type="video/mp4">
  <track kind="captions" src="laboratorios.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](laboratorios.mp4) · [Leer la transcripción](laboratorios.txt) · [Subtítulos](laboratorios.es.srt)

**Tu primer reto** · [Prepara el equipo](empezar.md) y abre [Hadoop y HDFS](hadoop.md). Guarda el resultado y explica qué estás contando en cada caso.

## Elige la unidad de hoy

<div class="grid cards" markdown>

-   :material-server-network:{ .lg } **UT2 · Del fichero al clúster**

    ---

    Calcula las noches de cada hotel, reparte el trabajo con YARN y estudia cómo MongoDB organiza las reservas y las opiniones.

    [:material-arrow-right: Prácticas 2.1 a 2.12](ut2.md)

-   :material-shield-check-outline:{ .lg } **UT3 · El cierre bajo sospecha**

    ---

    Localiza la reserva que cambió, contrasta sus huellas, observa las réplicas y restaura el informe desde otro clúster.

    [:material-arrow-right: Prácticas 3.1 a 3.7 y EMR](ut3.md)

</div>

## Ampliación opcional · ¿Quién no pudo dormir?

«No pudimos pegar ojo en toda la noche». El equipo de calidad quiere localizar opiniones sobre problemas para descansar. ¿Encontraría esta queja buscando solo la palabra *descansar*?

1. [2.10–2.11 · Embeddings y Qdrant](vectorial.md). Convierte las opiniones en vectores y conserva el vínculo con cada documento de MongoDB.
2. [2.12 · Recuperación semántica](retrieval.md). Compara las búsquedas literal y semántica y evalúa los tres primeros resultados.
3. [3.7 · Integridad vectorial](integridad-vectorial.md). Investiga qué pasa cuando cambia una opinión y el buscador sigue mostrando su versión anterior.

Estas prácticas usan **24 opiniones ficticias** de seis hoteles. Son independientes de las muestras de reservas del cierre.

¿Ya tienes una copia del laboratorio? Guarda los cuadernos y abre la carpeta del repositorio en la terminal. Si trabajas en `main` y `git status` indica que no tienes cambios pendientes, ejecuta `git pull --ff-only`. Si tienes modificaciones, consérvalas y sigue las [instrucciones de descarga](empezar.md) en una carpeta nueva. Cada perfil incluye su cuaderno y una videoguía.

??? example "Plan de trabajo orientativo · seis sesiones de dos horas"
    | Sesión | Encargo del grupo hotelero | Evidencia |
    |---|---|---|
    | 1 | Retoma la [ingesta de la UT1](https://iesataulfoargentasor.github.io/bda_2026_2027/ut1/ingesta/). Comprueba los campos de las reseñas y define qué es una queja. | Lista de identificadores y motivo de inclusión. |
    | 2 | Compara «pegar ojo» y «descansar» con el modelo multilingüe. | Tres puntuaciones comentadas. |
    | 3 | Comprueba cómo se relacionan los documentos de MongoDB con los puntos de Qdrant. | Identificador, modelo, revisión, dimensión y campos de un punto. |
    | 4 | Enfrenta el método literal y el vectorial. Repite la búsqueda solo para Laredo. | Seis filas con precisión y cobertura, más la consulta filtrada. |
    | 5 | Investiga el desfase entre la recepción y el buscador. | Diagnóstico y comparación de reparación y reconstrucción. |
    | 6 | Presenta a Calidad las pruebas y resuelve el [reto final](integridad-vectorial.md#reto-final). | Recomendación argumentada y defensa individual. |

## ¿Qué datos tienes delante?

| Muestra | Reservas | Noches | Pregunta |
| --- | ---: | ---: | --- |
| Hadoop · CSV | 20 | 62 | ¿Cuánto suma cada hotel? |
| MongoDB · JSONL | 15 | 46 | ¿Cómo consultamos documentos y opiniones? |
| UT3 · candidato | 20 | 68 | ¿Qué cambió respecto al CSV aprobado? |

El JSONL es una muestra independiente. Para investigar las seis noches de diferencia compara únicamente los dos CSV de la UT3.

[Resolver un problema de arranque](ayuda.md) · [Código y materiales](https://github.com/iesataulfoargentasor/bda-laboratorios) · [Volver a los apuntes](https://iesataulfoargentasor.github.io/bda_2026_2027/)
