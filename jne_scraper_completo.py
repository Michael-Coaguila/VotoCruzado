"""
╔══════════════════════════════════════════════════════════════════════╗
║         JNE Voto Informado 2026 — Scraper COMPLETO v2               ║
║   Todos los endpoints descubiertos por ingeniería inversa en vivo    ║
╚══════════════════════════════════════════════════════════════════════╝

DATOS QUE DESCARGA:
  ┌─ CANDIDATOS (9,069 registros) ──────────────────────────────────────┐
  │  • Presidencial + vicepresidentes              (108)                │
  │  • Parlamento Andino                           (528)                │
  │  • Senadores Distrito Único                  (1,131)                │
  │  • Senadores Distrito Múltiple               (1,833)                │
  │  • Diputados                                 (5,469)                │
  ├─ HOJA DE VIDA (por candidato, vía DNI) ─────────────────────────────┤
  │  • Datos personales, educación, experiencia laboral                 │
  │  • Sentencias penales y civiles firmes                              │
  │  • Bienes, rentas, cargos previos                                   │
  │  • Anotaciones marginales (observaciones legales)                   │
  ├─ ORGANIZACIONES POLÍTICAS (36 partidos/alianzas) ───────────────────┤
  │  • Nombre, presidente, fecha inscripción, web oficial               │
  │  • Principios e ideario completo                                    │
  │  • Elecciones primarias 2025                                        │
  │  • Trayectoria electoral                                            │
  └─ PLANES DE GOBIERNO (por partido) ─────────────────────────────────┘
     • PDF resumen  → URL directa descargable
     • PDF completo → URL directa descargable
     • 4 Dimensiones estructuradas:
         - Dimensión Social
         - Dimensión Económica
         - Dimensión Ambiental
         - Dimensión Institucional
         (cada una con: Problema, Objetivo, Indicador, Meta)

INSTALACIÓN:
  pip install requests

USO:
  python jne_scraper_completo.py               # candidatos + organizaciones + planes
  python jne_scraper_completo.py --hv          # + hojas de vida presidenciales
  python jne_scraper_completo.py --todo        # + hojas de vida de todos (tarda ~60 min)
  python jne_scraper_completo.py --formato csv # exporta CSV en vez de JSON
  python jne_scraper_completo.py --solo-orgs   # solo organizaciones y planes
"""

import requests
import json
import time
import sys
import csv
import os
from datetime import datetime

# ─── CONFIGURACIÓN ────────────────────────────────────────────────────────────

BASE_VOTO   = "https://web.jne.gob.pe/serviciovotoinformado/api/votoinf"
BASE_PLAT   = "https://apiplataformaelectoral3.jne.gob.pe/api/v1"
FOTO_BASE   = "https://mpesije.jne.gob.pe/apidocs/"
LOGO_BASE   = "https://sroppublico.jne.gob.pe/Consulta/Simbolo/GetSimbolo/"

HEADERS = {
    "Content-Type": "application/json",
    "Accept":       "application/json",
    "Referer":      "https://votoinformado.jne.gob.pe/",
    "Origin":       "https://votoinformado.jne.gob.pe",
    "User-Agent":   "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
}

ID_PROCESO = 124  # Elecciones Generales 2026

# IDs de TipoEleccion — confirmados desde código fuente Angular
TIPOS_ELECCION = {
    "presidencial":              1,
    "parlamentoAndino":          3,
    "senadoresDistritoUnico":   20,
    "senadoresDistritoMultiple": 21,
    "diputados":                15,
}

# 36 organizaciones políticas — IDs extraídos en vivo desde la API
ORGANIZACIONES = [
    {"id": 14,   "nombre": "PARTIDO DEMOCRATICO SOMOS PERU",                                  "tipo": "PARTIDO"},
    {"id": 22,   "nombre": "RENOVACION POPULAR",                                              "tipo": "PARTIDO"},
    {"id": 1257, "nombre": "ALIANZA PARA EL PROGRESO",                                        "tipo": "PARTIDO"},
    {"id": 1264, "nombre": "JUNTOS POR EL PERU",                                              "tipo": "PARTIDO"},
    {"id": 1366, "nombre": "FUERZA POPULAR",                                                  "tipo": "PARTIDO"},
    {"id": 2173, "nombre": "AVANZA PAIS - PARTIDO DE INTEGRACION SOCIAL",                     "tipo": "PARTIDO"},
    {"id": 2218, "nombre": "PARTIDO POLITICO NACIONAL PERU LIBRE",                            "tipo": "PARTIDO"},
    {"id": 2731, "nombre": "PODEMOS PERU",                                                    "tipo": "PARTIDO"},
    {"id": 2840, "nombre": "PARTIDO MORADO",                                                  "tipo": "PARTIDO"},
    {"id": 2857, "nombre": "PARTIDO FRENTE DE LA ESPERANZA 2021",                             "tipo": "PARTIDO"},
    {"id": 2867, "nombre": "PARTIDO DEMOCRATA UNIDO PERU",                                    "tipo": "PARTIDO"},
    {"id": 2869, "nombre": "PARTIDO PATRIOTICO DEL PERU",                                     "tipo": "PARTIDO"},
    {"id": 2895, "nombre": "PARTIDO DEMOCRATA VERDE",                                         "tipo": "PARTIDO"},
    {"id": 2898, "nombre": "FE EN EL PERU",                                                   "tipo": "PARTIDO"},
    {"id": 2921, "nombre": "PARTIDO POLITICO PRIN",                                           "tipo": "PARTIDO"},
    {"id": 2924, "nombre": "PERU MODERNO",                                                    "tipo": "PARTIDO"},
    {"id": 2925, "nombre": "PARTIDO POLITICO PERU PRIMERO",                                   "tipo": "PARTIDO"},
    {"id": 2927, "nombre": "SALVEMOS AL PERU",                                                "tipo": "PARTIDO"},
    {"id": 2930, "nombre": "PARTIDO APRISTA PERUANO",                                         "tipo": "PARTIDO"},
    {"id": 2931, "nombre": "PRIMERO LA GENTE - COMUNIDAD, ECOLOGIA, LIBERTAD Y PROGRESO",    "tipo": "PARTIDO"},
    {"id": 2932, "nombre": "PARTIDO POLITICO PERU ACCION",                                    "tipo": "PARTIDO"},
    {"id": 2933, "nombre": "LIBERTAD POPULAR",                                                "tipo": "PARTIDO"},
    {"id": 2935, "nombre": "PARTIDO SICREO",                                                  "tipo": "PARTIDO"},
    {"id": 2939, "nombre": "PARTIDO DE LOS TRABAJADORES Y EMPRENDEDORES PTE-PERU",           "tipo": "PARTIDO"},
    {"id": 2941, "nombre": "PARTIDO CIVICO OBRAS",                                            "tipo": "PARTIDO"},
    {"id": 2956, "nombre": "PARTIDO PAIS PARA TODOS",                                         "tipo": "PARTIDO"},
    {"id": 2961, "nombre": "PARTIDO DEL BUEN GOBIERNO",                                       "tipo": "PARTIDO"},
    {"id": 2967, "nombre": "PROGRESEMOS",                                                     "tipo": "PARTIDO"},
    {"id": 2980, "nombre": "AHORA NACION - AN",                                               "tipo": "PARTIDO"},
    {"id": 2985, "nombre": "PARTIDO POLITICO INTEGRIDAD DEMOCRATICA",                         "tipo": "PARTIDO"},
    {"id": 2986, "nombre": "PARTIDO DEMOCRATICO FEDERAL",                                     "tipo": "PARTIDO"},
    {"id": 2995, "nombre": "PARTIDO POLITICO COOPERACION POPULAR",                            "tipo": "PARTIDO"},
    {"id": 2998, "nombre": "UN CAMINO DIFERENTE",                                             "tipo": "PARTIDO"},
    {"id": 3023, "nombre": "UNIDAD NACIONAL",                                                 "tipo": "ALIANZA"},
    {"id": 3024, "nombre": "FUERZA Y LIBERTAD",                                               "tipo": "ALIANZA"},
    {"id": 3025, "nombre": "ALIANZA ELECTORAL VENCEREMOS",                                    "tipo": "ALIANZA"},
]

# ─── HELPERS HTTP ──────────────────────────────────────────────────────────────

def _get(url, params=None, retries=3, delay=1.5):
    for i in range(retries):
        try:
            r = requests.get(url, headers=HEADERS, params=params, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            if i == retries - 1:
                print(f"    ⚠️  GET {url} → {e}")
                return {}
            time.sleep(delay)

def _post(url, body, retries=3, delay=1.5):
    for i in range(retries):
        try:
            r = requests.post(url, headers=HEADERS, json=body, timeout=30)
            r.raise_for_status()
            return r.json()
        except Exception as e:
            if i == retries - 1:
                print(f"    ⚠️  POST {url} → {e}")
                return {}
            time.sleep(delay)

# ─── CANDIDATOS ───────────────────────────────────────────────────────────────

def listar_candidatos(id_tipo_eleccion, departamento=""):
    """Lista de candidatos por tipo de elección."""
    data = _post(f"{BASE_VOTO}/listarCanditatos", {
        "idProcesoElectoral": ID_PROCESO,
        "idTipoEleccion":     id_tipo_eleccion,
        "strDepartamento":    departamento,
    })
    candidatos = data.get("data", [])
    for c in candidatos:
        guid = c.get("strGuidFoto", "")
        c["urlFoto"] = f"{FOTO_BASE}{guid}.jpg" if guid else None
        c["urlLogo"] = f"{LOGO_BASE}{c['idOrganizacionPolitica']}" if c.get("idOrganizacionPolitica") else None
    return candidatos

# ─── HOJA DE VIDA ─────────────────────────────────────────────────────────────

def obtener_hoja_vida(dni, id_org_politica):
    """
    Hoja de vida consolidada por DNI.
    Retorna objeto con: datosPersonales, educacion, experienciaLaboral,
    sentenciasPenales, sentenciasNoPenales, bienes, cargos, etc.
    Requiere también idOrganizacionPolitica (descubierto en vivo).
    """
    data = _post(f"{BASE_VOTO}/HVConsolidado", {
        "idProcesoElectoral":     ID_PROCESO,
        "strDocumentoIdentidad":  dni,
        "idOrganizacionPolitica": str(id_org_politica),
    })
    return data.get("data", data)

def obtener_hoja_vida_detalle(id_hoja_vida):
    """
    Detalle complementario de hoja de vida por idHojaVida
    (obtenido desde la respuesta de HVConsolidado).
    """
    return _get(f"{BASE_VOTO}/hojavida", params={"idHojaVida": id_hoja_vida})

def obtener_anotaciones_marginales(id_hoja_vida):
    """
    Anotaciones marginales del expediente del candidato.
    Endpoint en apiplataformaelectoral3.jne.gob.pe
    """
    return _get(
        f"{BASE_PLAT}/candidato/anotacion-marginal",
        params={"IdHojaVida": id_hoja_vida}
    )

# ─── ORGANIZACIONES POLÍTICAS ─────────────────────────────────────────────────

def obtener_detalle_org(id_org):
    """
    Detalle de una organización política:
    nombre, presidente, principios, elecciones primarias, trayectoria.
    """
    data = _get(f"{BASE_VOTO}/orgpoliticasdetalle", params={"idorg": id_org})
    items = data.get("data", [])
    if items:
        org = items[0]
        org["idOrganizacionPolitica"] = id_org
        org["urlLogo"] = f"{LOGO_BASE}{id_org}"
        return org
    return {"idOrganizacionPolitica": id_org, "error": "sin datos"}

def obtener_todas_organizaciones(delay=0.4):
    """Descarga el detalle de las 36 organizaciones."""
    orgs = []
    for o in ORGANIZACIONES:
        detalle = obtener_detalle_org(o["id"])
        detalle["tipoOrg"] = o["tipo"]
        orgs.append(detalle)
        time.sleep(delay)
    return orgs

# ─── PLANES DE GOBIERNO ───────────────────────────────────────────────────────

def obtener_plan_gobierno(id_org_politica, id_tipo_eleccion=1):
    """
    Retorna el plan de gobierno de una organización con:
      - idPlanGobierno   → ID para consultar las 4 dimensiones
      - txRutaCompleto   → URL directa al PDF completo
      - txRutaResumen    → URL directa al PDF resumen
      - txEstadoLista    → estado (PRESENTADA, etc.)
    """
    data = _post(f"{BASE_VOTO}/plangobierno", {
        "filter": {
            "idJuradoElectoral":     "0",
            "idOrganizacionPolitica": str(id_org_politica),
            "idProcesoElectoral":    ID_PROCESO,
            "idTipoEleccion":        str(id_tipo_eleccion),
            "txDatoCandidato":       ""
        },
        "pageSize": 10,
        "skip": 1
    })
    items = data.get("data", [])
    return items[0] if items else None

def obtener_detalle_plan(id_plan_gobierno):
    """
    Detalle completo del plan de gobierno dividido en 4 dimensiones.
    Estructura de respuesta:
      datoGeneral        → metadata + URLs de PDFs
      dimensionSocial    → list[{txPgProblema, txPgObjetivo, txPgIndicador, txPgMeta}]
      dimensionEconomica → ídem
      dimensionAmbiental → ídem
      dimensionInstitucional → ídem
      dimensionPropuesta → propuestas adicionales
    """
    return _get(
        f"{BASE_VOTO}/detalle-plangobierno",
        params={"IdPlanGobierno": id_plan_gobierno}
    )

def obtener_planes_todas_organizaciones(delay=0.4):
    """Descarga planes de gobierno de las 36 organizaciones."""
    planes = []
    for o in ORGANIZACIONES:
        plan_meta = obtener_plan_gobierno(o["id"])
        if not plan_meta:
            planes.append({"idOrganizacionPolitica": o["id"], "nombre": o["nombre"], "error": "sin plan"})
            time.sleep(delay)
            continue

        id_plan = plan_meta.get("idPlanGobierno")
        resultado = {
            "idOrganizacionPolitica": o["id"],
            "nombre":                 o["nombre"],
            "tipo":                   o["tipo"],
            "idPlanGobierno":         id_plan,
            "urlPdfCompleto":         plan_meta.get("txRutaCompleto"),
            "urlPdfResumen":          plan_meta.get("txRutaResumen"),
            "estado":                 plan_meta.get("txEstadoLista"),
            "codigoExpediente":       plan_meta.get("txCodigoExpediente"),
        }

        # Dimensiones estructuradas
        if id_plan:
            time.sleep(delay)
            detalle = obtener_detalle_plan(id_plan)
            resultado["dimensionSocial"]        = detalle.get("dimensionSocial", [])
            resultado["dimensionEconomica"]     = detalle.get("dimensionEconomica", [])
            resultado["dimensionAmbiental"]     = detalle.get("dimensionAmbiental", [])
            resultado["dimensionInstitucional"] = detalle.get("dimensionInstitucional", [])
            resultado["dimensionPropuesta"]     = detalle.get("dimensionPropuesta", [])

        planes.append(resultado)
        time.sleep(delay)

    return planes

# ─── EXPORTACIÓN ──────────────────────────────────────────────────────────────

def guardar_json(datos, nombre):
    with open(nombre, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    print(f"   💾 {nombre}")

def guardar_csv_candidatos(candidatos, nombre):
    if not candidatos:
        return
    campos = [
        "strApellidoPaterno", "strApellidoMaterno", "strNombres",
        "strDocumentoIdentidad", "strCargo", "strOrganizacionPolitica",
        "strDepartamento", "strSexo", "strFechaNacimiento",
        "strEstadoCandidato", "strEsNativo", "intPosicion",
        "urlFoto", "urlLogo", "strCodExpedienteExt",
    ]
    with open(nombre, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(candidatos)
    print(f"   💾 {nombre}")

def guardar_csv_planes(planes, nombre):
    if not planes:
        return
    campos = [
        "idOrganizacionPolitica", "nombre", "tipo", "idPlanGobierno",
        "urlPdfCompleto", "urlPdfResumen", "estado", "codigoExpediente",
    ]
    with open(nombre, "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=campos, extrasaction="ignore")
        w.writeheader()
        w.writerows(planes)
    print(f"   💾 {nombre}")

# ─── MAIN ──────────────────────────────────────────────────────────────────────

def main():
    args       = sys.argv[1:]
    incluir_hv = "--hv"   in args or "--todo" in args
    hv_todos   = "--todo" in args
    fmt_csv    = "--formato" in args and args[args.index("--formato")+1] == "csv"
    solo_orgs  = "--solo-orgs" in args

    ts = datetime.now().strftime("%Y%m%d_%H%M")
    os.makedirs("datos_jne", exist_ok=True)

    sep = "═" * 62
    print(f"\n{sep}")
    print("  JNE Voto Informado 2026 — Scraper Completo v2")
    print(f"  {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
    print(sep)

    resultados = {}
    resumen    = {}

    # ── CANDIDATOS ────────────────────────────────────────────────────
    if not solo_orgs:
        for nombre, id_tipo in TIPOS_ELECCION.items():
            print(f"\n📥  {nombre}")
            candidatos = listar_candidatos(id_tipo)
            resultados[nombre] = candidatos
            resumen[nombre]    = len(candidatos)
            print(f"    ✅ {len(candidatos):,} candidatos")
            time.sleep(0.4)

    # ── HOJAS DE VIDA ─────────────────────────────────────────────────
    if incluir_hv and not solo_orgs:
        if hv_todos:
            objetivo = [c for v in resultados.values() for c in v]
            label = "TODOS"
        else:
            objetivo = resultados.get("presidencial", [])
            label = "presidencial"

        print(f"\n📥  Hojas de vida [{label}] — {len(objetivo)} candidatos")
        for i, c in enumerate(objetivo, 1):
            dni    = c.get("strDocumentoIdentidad")
            id_org = c.get("idOrganizacionPolitica")
            if not dni:
                continue
            hv = obtener_hoja_vida(dni, id_org)
            c["hojaDeVida"] = hv

            # Si la HV tiene idHojaVida, descargar detalle y anotaciones
            id_hv = None
            if isinstance(hv, dict):
                id_hv = hv.get("idHojaVida") or hv.get("data", {}).get("idHojaVida")
            if id_hv:
                c["hojaDeVidaDetalle"]     = obtener_hoja_vida_detalle(id_hv)
                c["anotacionesMargionales"] = obtener_anotaciones_marginales(id_hv)
                time.sleep(0.2)

            if i % 10 == 0 or i == len(objetivo):
                print(f"    {i}/{len(objetivo)} HV descargadas...")
            time.sleep(0.35)
        print(f"    ✅ Hojas de vida adjuntadas")

    # ── ORGANIZACIONES POLÍTICAS ──────────────────────────────────────
    print(f"\n📥  Organizaciones políticas ({len(ORGANIZACIONES)})")
    orgs = obtener_todas_organizaciones(delay=0.4)
    resultados["organizaciones_politicas"] = orgs
    resumen["organizaciones_politicas"]    = len(orgs)
    print(f"    ✅ {len(orgs)} organizaciones")

    # ── PLANES DE GOBIERNO ────────────────────────────────────────────
    print(f"\n📥  Planes de gobierno ({len(ORGANIZACIONES)} partidos)")
    planes = obtener_planes_todas_organizaciones(delay=0.4)
    resultados["planes_de_gobierno"] = planes
    resumen["planes_de_gobierno"]    = len([p for p in planes if not p.get("error")])
    print(f"    ✅ {resumen['planes_de_gobierno']} planes descargados")

    # ── GUARDAR ───────────────────────────────────────────────────────
    print(f"\n{sep}")
    print("  Guardando archivos...")

    if fmt_csv:
        for nombre in TIPOS_ELECCION:
            if nombre in resultados:
                guardar_csv_candidatos(
                    resultados[nombre],
                    f"datos_jne/{nombre}_{ts}.csv"
                )
        guardar_csv_planes(
            resultados.get("planes_de_gobierno", []),
            f"datos_jne/planes_de_gobierno_{ts}.csv"
        )
    else:
        guardar_json(resultados, f"datos_jne/voto_informado_2026_COMPLETO_{ts}.json")
        for nombre, datos in resultados.items():
            guardar_json(datos, f"datos_jne/{nombre}_{ts}.json")

    # ── RESUMEN ───────────────────────────────────────────────────────
    total_cand = sum(v for k, v in resumen.items()
                     if k not in ("organizaciones_politicas", "planes_de_gobierno"))
    print(f"\n{sep}")
    print("  RESUMEN FINAL")
    print(sep)
    for k, v in resumen.items():
        print(f"  {k:<36} {v:>6} registros")
    print(f"  {'─'*46}")
    print(f"  {'TOTAL CANDIDATOS':<36} {total_cand:>6} registros")
    print(f"  Carpeta de salida: datos_jne/")
    print(sep + "\n")

    # ── GUÍA DE CAMPOS CLAVE ──────────────────────────────────────────
    print("  CAMPOS IMPORTANTES EN CADA ARCHIVO")
    print(sep)
    print("""
  presidencial.json / diputados.json / etc.
    strNombres, strApellidoPaterno, strApellidoMaterno
    strDocumentoIdentidad   → DNI (llave para hoja de vida)
    idOrganizacionPolitica  → ID del partido
    strOrganizacionPolitica → nombre del partido
    strCargo, strDepartamento, strSexo, strFechaNacimiento
    strEstadoCandidato      → INSCRITO / EXCLUIDO
    urlFoto                 → URL directa a la foto del candidato
    urlLogo                 → URL directa al logo del partido
    strCodExpedienteExt     → código expediente JNE
    [hojaDeVida]            → si se usó --hv o --todo

  organizaciones_politicas.json
    nombreOrg, presidente_org, fechaInscripcion
    principioS_IDEARIO_ORG  → texto completo de ideario
    weB_OFICIAL, modalidadElecciones
    nrO_ELECTORES_AFILIADOS, porcentajE_PRIMARIAS
    procesoS_PARTICIPO, autoriadeS_ELECTAS
    urlLogo

  planes_de_gobierno.json
    nombre, tipo (PARTIDO/ALIANZA)
    urlPdfCompleto  → descarga directa del PDF completo
    urlPdfResumen   → descarga directa del PDF resumen
    estado          → PRESENTADA / etc.
    dimensionSocial[].txPgProblema     → diagnóstico del problema
    dimensionSocial[].txPgObjetivo     → objetivo propuesto
    dimensionSocial[].txPgIndicador    → indicadores de seguimiento
    dimensionSocial[].txPgMeta         → metas concretas
    (ídem para dimensionEconomica, dimensionAmbiental, dimensionInstitucional)
""")


if __name__ == "__main__":
    main()
