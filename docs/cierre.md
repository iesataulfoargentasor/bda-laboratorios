# Práctica integradora · Cierre de las 8:00

**¿Cómo demostrarás que ampliar capacidad mantiene el cierre correcto?**

[Preparación inicial](empezar.md) · [Enunciado y evaluación](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/practica-integradora/)


## Vídeo · ¿Publicamos el cierre de las ocho?

Finanzas cierra el lote a las 23:00. A las 23:10, recepción modifica una reserva. ¿Qué versión debería ver gerencia a las ocho de la mañana? Sigue el recorrido de una reserva desde el CSV hasta el panel y decide qué pruebas necesitas para defender el resultado.

<video controls playsinline preload="none" poster="../guia-cierre-portada.jpg" aria-label="Práctica integradora de la UT2 y cierre de las ocho" style="display:block;width:100%;max-width:900px;margin:1rem auto;border-radius:12px">
  <source src="../guia-cierre.mp4" type="video/mp4">
  <track kind="captions" src="../guia-cierre.es.vtt" srclang="es" label="Español">
  Puedes descargar el vídeo en el enlace siguiente.
</video>

[Descargar vídeo](guia-cierre.mp4) · [Transcripción con tiempos](guia-cierre.txt) · [Subtítulos](guia-cierre.es.srt)

**Para volver a un paso** · 00:42 Ensayo · 01:04 Reservas y cobros · 02:18 Lote de evaluación · 03:05 Rendimiento · 03:49 Fallos · 04:39 Consulta nueva · 05:20 Evidencias y entrega

## 1. Ensaya con datos reducidos en el equipo

Abre la terminal en la raíz de `bda-laboratorios`. Usa una carpeta de salida nueva.


=== "Windows · PowerShell"

    ```powershell
    python practicas/generar_cierre.py --perfil prueba --salida evidencias/ensayo
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/generar_cierre.py --perfil prueba --salida evidencias/ensayo
    ```


Abre `reservas.csv` y `cobros.csv` en `evidencias/ensayo/`. ¿Cuánto se cobró por la primera reserva de Santander? ¿A qué reserva corresponde el tercer cobro?

??? success "Comprueba el cruce"
    La primera reserva indica 1.048,50 €, pero se cobraron 712,80 €. La reserva 3 se canceló y el cobro 3 corresponde a la reserva 4. Relaciona los ficheros por `id_reserva`. Si emparejas las filas por posición, acabarás asignando ingresos al hotel equivocado.

## 2. Prepara la entrada de evaluación

El ensayo contiene 3.000 reservas. La entrega usa tres millones. **Genera el lote una sola vez**, aquí o en la plantilla del enunciado. Si eliges este laboratorio, reserva algo más de 1 GB para los cuatro CSV y espacio adicional para las copias. Usa una carpeta nueva.

Ejecuta la primera orden y espera a que termine. La segunda, con `--comprobar`, lee los ficheros existentes y contrasta sus totales con la referencia. Después tendrás que comprobar también los resultados que produzcan tus programas.


=== "Windows · PowerShell"

    ```powershell
    python practicas/generar_cierre.py --perfil aula --salida evidencias/bruto
    python practicas/generar_cierre.py --perfil aula --salida evidencias/bruto --comprobar practicas/totales_esperados.json
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/generar_cierre.py --perfil aula --salida evidencias/bruto
    python3 practicas/generar_cierre.py --perfil aula --salida evidencias/bruto --comprobar practicas/totales_esperados.json
    ```


Si has generado el lote aquí, copia los cuatro CSV de `evidencias/bruto/` a `datos/bruto/` de la plantilla en tu equipo. Mantén los datos brutos fuera de Git.

## 3. Decide qué medir

| Pregunta | Operación | Desglose |
|---|---|---|
| ¿Cuántas noches se confirmaron? | Suma las noches de las reservas confirmadas. | Hotel |
| ¿Cuánto se cobró? | Cruza por `id_reserva` y suma `cobrado`. | Hotel |
| ¿Cuántas reservas se cancelaron? | Cuenta las canceladas antes de cruzar con los cobros. | Canal |
| ¿Cuántas lecturas llegaron? | Cuenta las filas de sensores. | Hotel |

Sigue la plantilla del enunciado. Traslada las evidencias del [ensayo A/B](distribuido.md) y del [reparto por rangos](sharding.md) según las condiciones del RA2. El cierre tiene otras columnas. Adapta el procesamiento al contrato de evaluación antes de ejecutarlo.

## Tu evidencia

Para cada bloque, anota tu previsión, la operación, la salida obtenida y cómo la interpretas.

1. Distingue el histórico del sistema de recepción y mide el espacio de cada uno.
2. Contrasta los subtotales locales y distribuidos. Repite una pregunta con un segundo motor. Para comparar uno y dos trabajadores, haz un calentamiento y tres mediciones por configuración. Compara las medianas.
3. Prueba un fallo en el histórico, registra el efecto y restaura el servicio.
4. Repite la prueba en recepción y comprueba qué sucede con las [réplicas](replicas.md).
5. Añade el módulo previsto y repite la consulta con los mismos datos.
6. Responde a una pregunta nueva y explica qué podrías recuperar si una modificación errónea se propagase a las réplicas.

Documenta los recursos, el periodo, las limitaciones y las ayudas utilizadas. Entrega en Moodle la URL del repositorio y el identificador completo del commit según el enunciado.

??? success "Contrasta tu interpretación"
    El contrato del cierre determina el resultado. Los ejemplos de 62 y 46 noches sirven para controles de aula con otros datos.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
