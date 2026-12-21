"""Opiniones ficticias para el laboratorio de búsqueda semántica.

base() contiene los 24 textos que se evalúan con CASOS. Cada id identifica
una opinión, nunca a una persona. Los juicios de relevancia se han fijado
antes de consultar el buscador y se guardan fuera de los documentos.

escala() aporta otro conjunto para medir tiempos. Al no estar etiquetado,
se debe evaluar la calidad por separado, solo sobre las 24 opiniones.
"""

from datetime import date, timedelta
from itertools import product
from random import Random


_HOTELES = ("Laredo", "Santander", "Comillas", "Noja", "Potes", "Reinosa")
_CANALES = ("web", "ota", "recepcion")
_INICIO = date(2026, 1, 1)

# Se incluyen tanto quejas indirectas como coincidencias de palabras que
# responden a otra pregunta. Conserva los identificadores al reordenar filas.
_OPINIONES = (
    (1, "Laredo", "No pudimos pegar ojo en toda la noche."),
    (2, "Santander", "Las voces del pasillo nos despertaron tres veces de madrugada."),
    (3, "Comillas", "La música del bar de enfrente no me dejó dormir hasta las tres."),
    (4, "Laredo", "¡Qué maravilla de aislamiento! Oímos cada ronquido del vecino y amanecimos agotados."),
    (5, "Laredo", "Vinimos a descansar y dormimos de maravilla."),
    (6, "Noja", "El ruido del comedor era molesto durante el almuerzo."),
    (7, "Santander", "Me pareció excesivo pagar treinta euros al día por dejar el coche."),
    (8, "Noja", "El parking nos salió carísimo para lo poco que lo usamos."),
    (9, "Potes", "Cobran demasiado por guardar la moto en el garaje."),
    (10, "Comillas", "El precio del aparcamiento me pareció un abuso."),
    (11, "Santander", "El precio del aparcamiento era muy razonable."),
    (12, "Potes", "Tuvimos que dar muchas vueltas para encontrar una plaza libre."),
    (13, "Reinosa", "Había pelos de otros huéspedes en el plato de ducha."),
    (14, "Comillas", "El lavabo tenía restos de pasta de dientes cuando llegamos."),
    (15, "Noja", "La limpieza del baño dejó mucho que desear."),
    (16, "Potes", "Encontramos moho en las juntas de la bañera."),
    (17, "Laredo", "El baño estaba impecable, hasta los grifos brillaban."),
    (18, "Reinosa", "En el baño tardaba mucho en salir el agua caliente."),
    (19, "Santander", "Había migas bajo la mesa del restaurante al llegar a desayunar."),
    (20, "Comillas", "La excursión en barco fue lo mejor de la estancia."),
    (21, "Noja", "La cena me pareció cara para el tamaño de las raciones."),
    (22, "Potes", "Nos prepararon un desayuno para llevar de ruta por la montaña."),
    (23, "Reinosa", "El autobús de la estación nos dejó en la puerta."),
    (24, "Reinosa", "La conexión a internet se cortaba en la segunda planta."),
)

CASOS = [
    # Dificultad para dormir o despertar involuntario. El ruido diurno no basta.
    {"consulta": "¿Qué huéspedes tuvieron problemas para descansar?",
     "relevantes": [1, 2, 3, 4]},
    # Precio excesivo por estacionar un vehículo, no falta de plazas.
    {"consulta": "¿Quién se quejó del precio del aparcamiento?",
     "relevantes": [7, 8, 9, 10]},
    # Deficiencias de higiene en el baño, no averías ni suciedad del comedor.
    {"consulta": "¿En qué estancias hubo problemas de limpieza en el baño?",
     "relevantes": [13, 14, 15, 16]},
]


def _documento(identificador, hotel, texto, dia, canal):
    return {
        "id": identificador,
        "hotel": hotel,
        "texto": texto,
        "fecha": (_INICIO + timedelta(days=dia)).isoformat(),
        "canal": canal,
    }


def base():
    """Devuelve copias nuevas, aptas para insertar en MongoDB con PyMongo."""
    return [
        _documento(i, hotel, texto, 13 * (i - 1), _CANALES[(i - 1) % 3])
        for i, hotel, texto in _OPINIONES
    ]


_INICIOS = (
    "Viajamos en familia.", "Me alojé por trabajo.", "Era nuestra primera visita.",
    "Pasamos un fin de semana en el hotel.", "Llegamos en tren.", "Viajé en pareja.",
    "Nos quedamos tres días.", "Fuimos con amigos.", "Llegué a media tarde.",
    "Hicimos una parada de camino a casa.", "Vine a una boda.", "Volvimos este año.",
)
_DETALLES = (
    "El ascensor tardaba bastante.", "La habitación era luminosa.",
    "Las vistas desde la terraza merecen la pena.", "El colchón se hundía.",
    "La carta de vinos era muy corta.", "El desayuno tenía productos de la zona.",
    "Las bicicletas de alquiler estaban en buen estado.", "El gimnasio abre tarde.",
    "La piscina estaba cerrada por obras.", "El personal de recepción fue atento.",
    "Eché de menos una mesa de trabajo.", "La señal de wifi llegaba al jardín.",
    "La habitación olía a humedad.", "La climatización funcionaba muy bien.",
    "Apenas había enchufes junto a la cama.", "El menú infantil era variado.",
    "La caja fuerte no cerraba bien.", "Las cortinas dejaban pasar mucha luz.",
    "La entrada era accesible para sillas de ruedas.", "La ducha perdía agua.",
    "Había una cafetera en la habitación.", "El servicio de lavandería fue rápido.",
    "La calle estaba en obras.", "La terraza tenía pocas mesas a la sombra.",
)
_FINALES = (
    "Reservé con antelación.", "Me dieron un plano de la zona.",
    "Nos recomendaron una visita guiada.", "Dejé las maletas en consigna.",
    "El hotel está bien señalizado.", "Recibí la factura por correo.",
    "El edificio es antiguo.", "Estuvimos en la planta baja.",
    "Había folletos junto al mostrador.", "Nos dieron dos tarjetas de acceso.",
    "Pagamos al salir.", "El registro de entrada fue rápido.",
)


def escala(n=3000):
    """Genera n documentos desde el id 1001. Los textos se repiten tras 3456."""
    if type(n) is not int or n < 0:
        raise ValueError("n debe ser un entero no negativo")
    azar = Random(2026)
    combinaciones = list(product(_INICIOS, _DETALLES, _FINALES))
    azar.shuffle(combinaciones)
    return [
        _documento(
            1001 + i,
            _HOTELES[i % len(_HOTELES)],
            " ".join(combinaciones[i % len(combinaciones)]),
            azar.randrange(365),
            azar.choice(_CANALES),
        )
        for i in range(n)
    ]
