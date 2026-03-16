import csv
import random
from datetime import date, timedelta
from pathlib import Path

# ============================================================
# CONFIGURACION
# ============================================================

NUM_FILAS_ACTIVIDADES = 100
OUTPUT_DIR = Path("csv_fake_aecid")

# Semilla para resultados reproducibles
RANDOM_SEED = 42

# ============================================================
# CATALOGOS BASE
# ============================================================

AMBITOS = [
    (1, "Arquitectura patrimonio y diseño"),
    (2, "Artes escénicas y vivas"),
    (3, "Música"),
    (4, "Artes visuales y plásticas"),
    (5, "Cine y audiovisual"),
    (6, "Literatura y libro"),
    (7, "Cultura digital y tecnología"),
    (8, "Educación investigación y pensamiento"),
]

SUBAMBITOS = [
    (101, 1, "Patrimonio arquitectónico"),
    (102, 1, "Diseño contemporáneo"),
    (201, 2, "Teatro"),
    (202, 2, "Danza"),
    (301, 3, "Música clásica"),
    (302, 3, "Músicas urbanas"),
    (401, 4, "Fotografía"),
    (402, 4, "Artes plásticas"),
    (501, 5, "Documental"),
    (502, 5, "Cortometraje"),
    (601, 6, "Poesía"),
    (602, 6, "Narrativa"),
    (701, 7, "Cultura digital"),
    (702, 7, "Tecnología creativa"),
    (801, 8, "Investigación"),
    (802, 8, "Pensamiento contemporáneo"),
]

PAISES = [
    (1, "Argentina"),
    (2, "Brasil"),
    (3, "Chile"),
    (4, "Colombia"),
    (5, "México"),
    (6, "Perú"),
    (7, "Uruguay"),
    (8, "Paraguay"),
    (9, "Ecuador"),
    (10, "Bolivia"),
]

CIUDADES_POR_PAIS = {
    1: ["Buenos Aires", "Córdoba", "Rosario", "Mendoza"],
    2: ["São Paulo", "Río de Janeiro", "Brasilia", "Salvador"],
    3: ["Santiago", "Valparaíso", "Concepción", "Antofagasta"],
    4: ["Bogotá", "Medellín", "Cali", "Cartagena"],
    5: ["Ciudad de México", "Guadalajara", "Monterrey", "Puebla"],
    6: ["Lima", "Arequipa", "Cusco", "Trujillo"],
    7: ["Montevideo", "Salto", "Punta del Este", "Paysandú"],
    8: ["Asunción", "Encarnación", "Ciudad del Este", "Villarrica"],
    9: ["Quito", "Guayaquil", "Cuenca", "Loja"],
    10: ["La Paz", "Santa Cruz", "Cochabamba", "Sucre"],
}

MODALIDADES = ["Presencial", "Virtual", "Hibrida"]

ADECUACION_PRESUPUESTO_IMPACTO = [
    "MUY_INSUFICIENTE",
    "INSUFICIENTE",
    "ADECUADO",
    "ALTO_PERO_JUSTIFICADO",
    "EXCESIVO",
]

RECOMENDACION_OTROS_DESTINOS = [
    "SI_SIN_CAMBIOS",
    "SI_CON_ADAPTACIONES",
    "NO_LO_RECOMIENDO",
]

ESPACIOS_SEDE = [
    "Centro Cultural de España",
    "Museo de Arte Contemporáneo",
    "Biblioteca Nacional",
    "Auditorio Municipal",
    "Teatro Principal",
    "Centro de Innovación Cultural",
    "Casa de la Cultura",
    "Filmoteca Regional",
]

TITULOS_PLANTILLA = {
    1: [
        "Encuentro de patrimonio iberoamericano",
        "Laboratorio de diseño sostenible",
        "Seminario de arquitectura social",
    ],
    2: [
        "Muestra de teatro contemporáneo",
        "Residencia de danza y movimiento",
        "Ciclo de artes vivas",
    ],
    3: [
        "Festival de músicas iberoamericanas",
        "Concierto de nuevas sonoridades",
        "Taller de composición y escena",
    ],
    4: [
        "Exposición de fotografía documental",
        "Residencia de artes visuales",
        "Muestra de prácticas curatoriales",
    ],
    5: [
        "Ciclo de cine contemporáneo español",
        "Muestra de documental iberoamericano",
        "Encuentro de creación audiovisual",
    ],
    6: [
        "Festival de poesía y traducción",
        "Encuentro de narrativa contemporánea",
        "Feria del libro y mediación lectora",
    ],
    7: [
        "Laboratorio de cultura digital",
        "Encuentro de tecnología creativa",
        "Taller de innovación y narrativas interactivas",
    ],
    8: [
        "Seminario de pensamiento contemporáneo",
        "Jornadas de investigación y cultura",
        "Foro de educación y ciudadanía",
    ],
}

DESCRIPCIONES = [
    "Actividad orientada a la cooperación cultural y al intercambio profesional.",
    "Programa con enfoque en mediación, visibilidad y fortalecimiento de redes.",
    "Acción cultural con participación de agentes locales e instituciones colaboradoras.",
    "Proyecto con vocación de continuidad, documentación y proyección internacional.",
    "Actividad híbrida con componentes de exhibición, diálogo y formación de públicos.",
]

COMENTARIOS_PRESUPUESTO = [
    "Buena eficiencia general y cofinanciación local parcial.",
    "El presupuesto fue adecuado para el alcance previsto.",
    "Se optimizaron recursos mediante alianzas institucionales.",
    "Hubo margen de mejora en producción técnica y comunicación.",
    "La ejecución presupuestaria estuvo alineada con los resultados.",
]

COMENTARIOS_PROFESIONALES = [
    "Equipo artístico sólido y técnicos con alta adecuación al formato.",
    "Participación profesional diversa y coordinación eficaz entre perfiles.",
    "Buen equilibrio entre artistas invitados y agentes culturales locales.",
    "Equipo competente con margen de mejora en documentación y seguimiento.",
    "La selección de profesionales fue pertinente para los objetivos de la actividad.",
]

COMENTARIOS_RECOMENDACION = [
    "Replicable en otros destinos ajustando aforo y socios locales.",
    "Conviene adaptar el formato al contexto y reforzar la comunicación previa.",
    "La propuesta funciona bien en entornos híbridos con apoyo institucional.",
    "Recomendable solo con ajustes de presupuesto y mediación de públicos.",
    "La actividad tiene potencial de réplica si se asegura producción local.",
]

# ============================================================
# CABECERAS
# ============================================================

ACTIVIDADES_HEADER = [
    "actividad_id",
    "titulo",
    "ambito_id",
    "subambito_id",
    "pais_id",
    "ciudad",
    "modalidad",
    "fecha_inicio",
    "fecha_fin",
    "espacio_sede",
    "descripcion_breve",
]

PAISES_HEADER = [
    "pais_id",
    "nombre_pais",
]

AMBITOS_HEADER = [
    "ambito_id",
    "nombre_ambito",
]

SUBAMBITOS_HEADER = [
    "subambito_id",
    "ambito_id",
    "nombre_subambito",
]

INDICADORES_AMPLIADOS_HEADER = [
    "actividad_id",
    "hubo_presencia_medios",
    "calidad_impacto_medios_0_5",
    "numero_aproximado_menciones",
    "visualizaciones_totales",
    "interacciones_totales",
    "impacto_redes_0_5",
    "impacto_imagen_espana_embajada_0_5",
    "asistieron_lideres_autoridades_agentes_relevantes",
    "relevancia_publico_0_5",
    "num_asistentes_presenciales",
    "num_asistentes_online",
    "publico_fue_diverso",
    "diversidad_publico_0_5",
    "satisfaccion_general_0_5",
    "atraccion_segmentos_poco_habituales",
    "se_aplicaron_medidas_accesibilidad",
    "accesibilidad_0_5",
    "calidad_artistica_profesional_0_5",
    "innovacion_formato_propuesta_0_5",
    "alineacion_lineas_estrategicas",
    "coherencia_diplomacia_cultural_0_5",
    "hubo_dialogo_pertinencia_contexto_local",
    "pertinencia_local_0_5",
    "eficiencia_organizativa_0_5",
    "se_aplicaron_criterios_sostenibilidad",
    "sostenibilidad_0_5",
    "num_socios_aliados",
    "calidad_alianzas_0_5",
    "capacidad_continuidad_0_5",
    "presupuesto_aproximado_ejecutado_eur",
    "adecuacion_presupuesto_impacto",
    "relacion_presupuesto_resultados_0_5",
    "comentarios_presupuesto",
    "surgieron_contactos_colaboraciones_proyectos_posteriores",
    "impacto_posicionamiento_espana_0_5",
    "impacto_percibido_actores_clave_0_5",
    "calidad_material_generado_0_5",
    "calidad_artistica_proyecto_0_5",
    "organizacion_logistica_0_5",
    "montaje_tecnico_0_5",
    "coherencia_presupuesto_impacto_actividad_0_5",
    "actividades_complementarias_0_5",
    "trato_personal_artistas_representantes_0_5",
    "posible_continuidad_proyecto_0_5",
    "experiencia_global_0_5",
    "num_asistentes_presenciales_indicador",
    "num_espectadores_online",
    "num_apariciones_medios",
    "valor_publicitario_equivalente_ave",
    "num_publicaciones_redes",
    "num_interacciones_redes_indicador",
    "num_alianzas_institucionales",
    "presupuesto_ejecutado_eur",
    "ratio_impacto_inversion_0_5",
    "comentario_profesionales_culturales",
    "recomendacion_otros_destinos",
    "comentarios_recomendacion",
]

# ============================================================
# FUNCIONES AUXILIARES
# ============================================================

def bool_str(value: bool) -> str:
    return "true" if value else "false"


def random_date_range(start_year: int = 2024, end_year: int = 2026) -> tuple[str, str]:
    start_base = date(start_year, 1, 1)
    end_base = date(end_year, 12, 31)
    total_days = (end_base - start_base).days

    start_date = start_base + timedelta(days=random.randint(0, total_days))
    duration_days = random.randint(1, 5)
    end_date = start_date + timedelta(days=duration_days)

    return start_date.isoformat(), end_date.isoformat()


def choose_subambito_for_ambito(ambito_id: int) -> tuple[int, str]:
    candidatos = [row for row in SUBAMBITOS if row[1] == ambito_id]
    subambito_id, _, nombre = random.choice(candidatos)
    return subambito_id, nombre


def make_activity_id(index: int) -> str:
    return f"ACT-{index:04d}"


def random_title(ambito_id: int) -> str:
    return random.choice(TITULOS_PLANTILLA[ambito_id])


def random_description() -> str:
    return random.choice(DESCRIPCIONES)


def maybe_blank(value, probability_blank: float = 0.15):
    return "" if random.random() < probability_blank else value


def score_0_5(min_value: int = 0, max_value: int = 5) -> int:
    return random.randint(min_value, max_value)


def decimal_amount(min_value: int, max_value: int) -> str:
    amount = round(random.uniform(min_value, max_value), 2)
    return f"{amount:.2f}"


# ============================================================
# GENERACION DE CSV
# ============================================================

def generate_catalog_csvs() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with (OUTPUT_DIR / "paises.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(PAISES_HEADER)
        writer.writerows(PAISES)

    with (OUTPUT_DIR / "ambitos.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(AMBITOS_HEADER)
        writer.writerows(AMBITOS)

    with (OUTPUT_DIR / "subambitos.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(SUBAMBITOS_HEADER)
        writer.writerows(SUBAMBITOS)


def generate_activities_and_indicators() -> None:
    actividades_rows = []
    indicadores_rows = []

    for i in range(1, NUM_FILAS_ACTIVIDADES + 1):
        actividad_id = make_activity_id(i)

        ambito_id, _ambito_nombre = random.choice(AMBITOS)
        subambito_id, _subambito_nombre = choose_subambito_for_ambito(ambito_id)

        pais_id, _pais_nombre = random.choice(PAISES)
        ciudad = random.choice(CIUDADES_POR_PAIS[pais_id])

        modalidad = random.choice(MODALIDADES)
        fecha_inicio, fecha_fin = random_date_range()

        espacio_sede = random.choice(ESPACIOS_SEDE) if modalidad in ("Presencial", "Hibrida") else ""

        titulo = random_title(ambito_id)
        descripcion_breve = maybe_blank(random_description(), probability_blank=0.10)

        actividades_rows.append([
            actividad_id,
            titulo,
            ambito_id,
            subambito_id,
            pais_id,
            ciudad,
            modalidad,
            fecha_inicio,
            fecha_fin,
            espacio_sede,
            descripcion_breve,
        ])

        hubo_presencia_medios = random.choice([True, False])
        calidad_impacto_medios = score_0_5(2, 5) if hubo_presencia_medios else ""
        numero_aproximado_menciones = random.randint(1, 30) if hubo_presencia_medios else 0
        num_apariciones_medios = numero_aproximado_menciones

        visualizaciones_totales = random.randint(500, 50000)
        interacciones_totales = random.randint(50, 5000)
        impacto_redes = score_0_5(1, 5)

        asistieron_lideres = random.choice([True, False])
        relevancia_publico = score_0_5(2, 5)

        if modalidad == "Presencial":
            num_asistentes_presenciales = random.randint(30, 500)
            num_asistentes_online = 0
        elif modalidad == "Virtual":
            num_asistentes_presenciales = 0
            num_asistentes_online = random.randint(50, 1500)
        else:
            num_asistentes_presenciales = random.randint(20, 300)
            num_asistentes_online = random.randint(30, 1000)

        publico_diverso = random.choice([True, False])
        atraccion_segmentos = random.choice([True, False])
        medidas_accesibilidad = random.choice([True, False])
        alineacion_lineas = random.choice([True, False])
        hubo_dialogo_local = random.choice([True, False])
        criterios_sostenibilidad = random.choice([True, False])
        surgieron_proyectos = random.choice([True, False])

        presupuesto = decimal_amount(2000, 50000)
        ave = decimal_amount(1000, 30000)
        num_socios = random.randint(0, 10)
        num_publicaciones_redes = random.randint(2, 60)
        num_alianzas_institucionales = random.randint(0, 8)

        indicadores_rows.append([
            actividad_id,
            bool_str(hubo_presencia_medios),
            calidad_impacto_medios,
            numero_aproximado_menciones,
            visualizaciones_totales,
            interacciones_totales,
            impacto_redes,
            score_0_5(2, 5),
            bool_str(asistieron_lideres),
            relevancia_publico,
            num_asistentes_presenciales,
            num_asistentes_online,
            bool_str(publico_diverso),
            score_0_5(2, 5),
            score_0_5(2, 5),
            bool_str(atraccion_segmentos),
            bool_str(medidas_accesibilidad),
            score_0_5(1, 5),
            score_0_5(2, 5),
            score_0_5(1, 5),
            bool_str(alineacion_lineas),
            score_0_5(2, 5),
            bool_str(hubo_dialogo_local),
            score_0_5(2, 5),
            score_0_5(2, 5),
            bool_str(criterios_sostenibilidad),
            score_0_5(1, 5),
            num_socios,
            score_0_5(1, 5),
            score_0_5(1, 5),
            presupuesto,
            random.choice(ADECUACION_PRESUPUESTO_IMPACTO),
            score_0_5(1, 5),
            maybe_blank(random.choice(COMENTARIOS_PRESUPUESTO), probability_blank=0.25),
            bool_str(surgieron_proyectos),
            score_0_5(1, 5),
            score_0_5(1, 5),
            score_0_5(1, 5),
            score_0_5(2, 5),
            score_0_5(2, 5),
            score_0_5(2, 5),
            score_0_5(1, 5),
            maybe_blank(score_0_5(0, 5), probability_blank=0.20),
            score_0_5(2, 5),
            score_0_5(1, 5),
            score_0_5(2, 5),
            num_asistentes_presenciales,
            num_asistentes_online,
            num_apariciones_medios,
            ave,
            num_publicaciones_redes,
            interacciones_totales,
            num_alianzas_institucionales,
            presupuesto,
            score_0_5(1, 5),
            maybe_blank(random.choice(COMENTARIOS_PROFESIONALES), probability_blank=0.20),
            random.choice(RECOMENDACION_OTROS_DESTINOS),
            maybe_blank(random.choice(COMENTARIOS_RECOMENDACION), probability_blank=0.20),
        ])

    with (OUTPUT_DIR / "actividades.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(ACTIVIDADES_HEADER)
        writer.writerows(actividades_rows)

    with (OUTPUT_DIR / "indicadores_ampliados.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(INDICADORES_AMPLIADOS_HEADER)
        writer.writerows(indicadores_rows)


def main() -> None:
    random.seed(RANDOM_SEED)
    generate_catalog_csvs()
    generate_activities_and_indicators()

    print(f"CSV generados correctamente en: {OUTPUT_DIR.resolve()}")
    print(f"Numero de actividades generadas: {NUM_FILAS_ACTIVIDADES}")


if __name__ == "__main__":
    main()