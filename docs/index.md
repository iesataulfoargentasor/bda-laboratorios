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

    [:material-arrow-right: Prácticas 2.1 a 2.9](ut2.md)

-   :material-shield-check-outline:{ .lg } **UT3 · El cierre bajo sospecha**

    ---

    Localiza la reserva que cambió, contrasta sus huellas, observa las réplicas y restaura el informe desde otro clúster.

    [:material-arrow-right: Prácticas 3.1 a 3.6 y EMR](ut3.md)

</div>

## ¿Qué datos tienes delante?

| Muestra | Reservas | Noches | Pregunta |
| --- | ---: | ---: | --- |
| Hadoop · CSV | 20 | 62 | ¿Cuánto suma cada hotel? |
| MongoDB · JSONL | 15 | 46 | ¿Cómo consultamos documentos y opiniones? |
| UT3 · candidato | 20 | 68 | ¿Qué cambió respecto al CSV aprobado? |

El JSONL es una muestra independiente. Para investigar las seis noches de diferencia compara únicamente los dos CSV de la UT3.

[Resolver un problema de arranque](ayuda.md) · [Código y materiales](https://github.com/iesataulfoargentasor/bda-laboratorios) · [Volver a los apuntes](https://iesataulfoargentasor.github.io/bda_2026_2027/)
