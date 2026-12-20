# Práctica integradora · Cierre de las 8:00

**¿Cómo demostrarás que ampliar capacidad mantiene el cierre correcto?**

[Preparación inicial](empezar.md) · [Enunciado y evaluación](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/practica-integradora/)


## 1. Ensaya con datos reducidos en el equipo


=== "Windows · PowerShell"

    ```powershell
    python practicas/generar_cierre.py --perfil prueba --salida evidencias/ensayo
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/generar_cierre.py --perfil prueba --salida evidencias/ensayo
    ```


## 2. Prepara la entrada de evaluación

El perfil de prueba contiene 3.000 reservas. La entrega usa el perfil aula con tres millones. Reserva espacio para los ficheros antes de ejecutar la siguiente orden. Usa una carpeta nueva y mantén el bruto fuera de Git.


=== "Windows · PowerShell"

    ```powershell
    python practicas/generar_cierre.py --perfil aula --salida evidencias/bruto --comprobar practicas/totales_esperados.json
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 practicas/generar_cierre.py --perfil aula --salida evidencias/bruto --comprobar practicas/totales_esperados.json
    ```


## 3. Decide qué medir

Sigue la plantilla del enunciado. Traslada las evidencias del [ensayo A/B](distribuido.md) y del [reparto por rangos](sharding.md) según las condiciones del RA2. El cierre tiene otras columnas. Adapta el procesamiento al contrato de evaluación antes de ejecutarlo.

## Tu evidencia

Incluye entrada, periodo, recursos, subtotales, tiempos y limitaciones. Usa la estructura de entrega de Moodle.

??? success "Contrasta tu interpretación"
    El contrato del cierre determina el resultado. Los ejemplos de 62 y 46 noches sirven para controles de aula con otros datos.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
