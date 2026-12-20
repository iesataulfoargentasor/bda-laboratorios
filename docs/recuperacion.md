# Práctica integradora · Autorizar el panel

**¿Qué ruta debe leer el panel y con qué pruebas lo defenderías?**

[Preparación inicial](empezar.md) · [Enunciado y evaluación](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/practica-integradora/)


## 1. Abre el parte

Anota en cada paso la hora, orden, ruta, resultado, interpretación y lo que queda por demostrar. Empieza por [calidad y coste](calidad.md).

## 2. Mantén una sesión manual

Usa `ut2-hadoop`. Recorre [3.3](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/checksums/), [3.5](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/mantenimiento/) y [3.6](https://iesataulfoargentasor.github.io/bda_2026_2027/ut3/migracion/) sin cambiar de perfil ni cerrar Bash. Comprueba las variables y apunta la ruta temporal.


```bash
pwd
echo "$T"
echo "$R"
```


Desde otra terminal del equipo, sustituye el ejemplo por la ruta real de `T`. Elige un destino nuevo en tu ordenador.


```text
docker compose --profile ut2-hadoop cp namenode:/tmp/ut3.XXXXXXXX ./evidencias-ut3
```


## 3. Distingue la restauración de las ampliaciones

Tras guardar la evidencia, contrasta [las réplicas efectivas](integridad.md) y [la copia entre clústeres](migracion.md). Las rutas de esas pruebas son independientes. Presenta la ruta de tu propia recuperación manual.

## Tu evidencia

Redacta para dirección una decisión breve con el hotel afectado, la diferencia, la versión autorizada y la comprobación que respalda el retorno.

??? success "Contrasta tu interpretación"
    Comprueba que has conciliado los subtotales con Finanzas, guardado ambas versiones, contrastado la huella y devuelto el candidato al factor inicial.

[Volver a la UT3](ut3.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
