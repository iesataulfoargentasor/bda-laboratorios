# 2.8 · Elección de un primario

**¿Puede confirmarse una reserva después del relevo del primario?**

[Preparación inicial](empezar.md) · [2.8 Réplicas](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/replicas-shards/) · [2.9 Transacciones](https://iesataulfoargentasor.github.io/bda_2026_2027/ut2/pymongo/)

## 1. En el equipo · ut2-replicas

Si vienes de otro perfil, guarda tus evidencias y ejecuta `python aula.py parar` antes de cambiar. Si ya tienes este perfil activo, continúa.

=== "Windows · PowerShell"

    ```powershell
    python aula.py iniciar ut2-replicas
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py iniciar ut2-replicas
    ```


## 2. Observa los miembros desde el equipo


```text
docker compose --profile ut2-replicas exec rs-potes mongosh --eval "rs.status()"
```


Localiza el PRIMARY y dos SECONDARY. El lanzador ya inició el conjunto hotelrs. Anota el miembro y la hora. Sigue el ejercicio de escritura mayoritaria de 2.8 antes de simular un fallo.

## 3. Ensaya un relevo controlado

Solo en tu laboratorio, con los tres miembros sanos y **si rs-laredo es el primario**, detén ese servicio desde el equipo. Si el primario es otro, usa su nombre y consulta el estado desde un miembro activo.


```text
docker compose --profile ut2-replicas stop rs-laredo
```



```text
docker compose --profile ut2-replicas exec rs-potes mongosh --eval "rs.status()"
```


Comprueba la lectura anterior y realiza la segunda escritura del apartado 2.8 en el nuevo primario. Recupera el miembro que detuviste antes de seguir.


```text
docker compose --profile ut2-replicas start rs-laredo
```


Vuelve a consultar el estado. Con el conjunto sano, ensaya la transacción de aparcamiento en una base temporal.


=== "Windows · PowerShell"

    ```powershell
    python aula.py probar ut2-replicas
    ```

=== "Ubuntu · Terminal"

    ```bash
    python3 aula.py probar ut2-replicas
    ```



## Tu evidencia

Registra el primario anterior, el elegido, el tiempo de relevo y la lectura de las dos reservas tras recuperar el miembro.

??? success "Contrasta tu interpretación"
    La mayoría es dos de tres. La prueba automática comprueba reserva, falta de cupo y reversión. El relevo y su duración se observan manualmente.

[Volver a la UT2](ut2.md) · [Ayuda y parada](empezar.md#4-guarda-las-evidencias-antes-de-cambiar-de-perfil)
