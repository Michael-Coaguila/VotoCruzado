# VotoCruzado — Datos Electorales Abiertos Peru 2026

[![Licencia MIT](https://img.shields.io/badge/Licencia-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8%2B-yellow.svg)](https://www.python.org/)
[![Elecciones](https://img.shields.io/badge/Elecciones-Peru%202026-red.svg)](https://votoinformado.jne.gob.pe)
[![Datos](https://img.shields.io/badge/Candidatos-9%2C069-green.svg)](datos_jne/)

Datos electorales completos de las **Elecciones Generales Peru 2026** extraidos del portal "Voto Informado" del JNE, estructurados para cruce de informacion con otras entidades del Estado.

## Por que existe este proyecto

El JNE publica el portal [Voto Informado](https://votoinformado.jne.gob.pe) con informacion sobre candidatos, pero la presentacion esta diseñada para mostrar lo que cada candidato quiere mostrar. Este proyecto extrae los mismos datos publicos y los expone en formato abierto (JSON/CSV) para que cualquier ciudadano o desarrollador pueda:

- **Cruzar informacion** con SUNAT, Poder Judicial, Contraloria, SUNARP, RENIEC, etc.
- **Analizar** antecedentes, bienes declarados, sentencias, y trayectoria politica
- **Construir herramientas** de voto informado independientes
- **Investigar periodisticamente** con datos estructurados y descargables

> Los datos son publicos segun la normativa electoral peruana. Este proyecto no modifica, inventa ni extrae datos privados. Solo reorganiza informacion ya disponible en plataformas del Estado.

---

## Datos Disponibles

Datos recolectados el **24 de marzo de 2026** (Proceso Electoral ID: 124).

| Tipo de Eleccion | Candidatos | Archivo |
|---|---|---|
| Presidencial (incluye vicepresidentes) | 108 | `presidencial_*.json` |
| Parlamento Andino | 528 | `parlamentoAndino_*.json` |
| Senadores Distrito Unico | 1,131 | `senadoresDistritoUnico_*.json` |
| Senadores Distrito Multiple | 1,833 | `senadoresDistritoMultiple_*.json` |
| Diputados | 5,469 | `diputados_*.json` |
| **Total candidatos** | **9,069** | |
| Organizaciones politicas | 36 | `organizaciones_politicas_*.json` |
| Planes de gobierno (estructurados) | 36 | `planes_de_gobierno_*.json` |
| Dataset completo (todo unificado) | — | `voto_informado_2026_COMPLETO_*.json` |

---

## Estructura del Repositorio

```
VotoCruzado/
├── jne_scraper_completo.py          # Scraper principal
├── requirements.txt                 # Dependencias Python
├── .gitattributes                   # Configuracion Git LFS para JSONs grandes
├── DICCIONARIO_DATOS.md             # Descripcion de todos los campos
├── LICENSE                          # Licencia MIT
└── datos_jne/                       # Datos extraidos (Git LFS)
    ├── presidencial_*.json
    ├── parlamentoAndino_*.json
    ├── senadoresDistritoUnico_*.json
    ├── senadoresDistritoMultiple_*.json
    ├── diputados_*.json
    ├── organizaciones_politicas_*.json
    ├── planes_de_gobierno_*.json
    └── voto_informado_2026_COMPLETO_*.json   # 15 MB — dataset unificado
```

> Los archivos JSON estan almacenados con **Git LFS** por su tamaño (28 MB total).

---

## Instalacion y Uso

### Requisitos

- Python 3.8+
- Git LFS (para clonar los datos)

### Clonar con datos

```bash
# Instalar Git LFS primero (si no lo tienes)
git lfs install

# Clonar el repositorio (descarga automaticamente los JSONs via LFS)
git clone https://github.com/Michael-Coaguila/VotoCruzado.git
cd VotoCruzado
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

### Ejecutar el scraper

```bash
# Recolectar candidatos + organizaciones + planes de gobierno
python jne_scraper_completo.py

# Incluir hojas de vida de candidatos presidenciales
python jne_scraper_completo.py --hv

# Incluir hojas de vida de TODOS los candidatos (~60 minutos)
python jne_scraper_completo.py --todo

# Exportar como CSV en lugar de JSON
python jne_scraper_completo.py --formato csv

# Solo organizaciones politicas y planes de gobierno
python jne_scraper_completo.py --solo-orgs
```

Los datos se guardan en `datos_jne/` con timestamp en el nombre de archivo.

---

## Cruces de Informacion Posibles

El campo clave para cruce es el **DNI** (`strDocumentoIdentidad`). Con el se puede consultar:

| Entidad | Que se puede cruzar | URL / API |
|---|---|---|
| SUNAT | RUC activo, condicion de contribuyente, deudas tributarias | sunat.gob.pe |
| Poder Judicial | Expedientes judiciales, sentencias penales y civiles | pj.gob.pe |
| Contraloria | Inhabilitaciones para ejercer funcion publica | contraloria.gob.pe |
| SUNARP | Propiedades inmuebles registradas | sunarp.gob.pe |
| RENIEC | Validacion de datos personales, direccion | reniec.gob.pe |
| SBS | Deudas en el sistema financiero | sbs.gob.pe |
| Ministerio de Trabajo | Planillas, aportes AFP/ONP | sunat.gob.pe/a-plataforma |

> **Nota**: Algunas de estas consultas tienen APIs publicas o portales de acceso libre. Otras requieren convenio o acceso ciudadano autenticado.

### Ejemplo de cruce con Python

```python
import json

# Cargar candidatos presidenciales
with open("datos_jne/presidencial_20260324_1943.json") as f:
    candidatos = json.load(f)

# Extraer DNIs y nombres
for c in candidatos:
    dni = c["strDocumentoIdentidad"]
    nombre = f"{c['strNombres']} {c['strApellidoPaterno']} {c['strApellidoMaterno']}"
    partido = c["strOrganizacionPolitica"]
    print(f"{dni} | {nombre} | {partido}")
```

---

## Estructura de los Datos JSON

### Candidato (campos principales)

```json
{
  "strNombres": "NOMBRE",
  "strApellidoPaterno": "APELLIDO1",
  "strApellidoMaterno": "APELLIDO2",
  "strDocumentoIdentidad": "12345678",
  "strOrganizacionPolitica": "PARTIDO XYZ",
  "strCargo": "PRESIDENTE | VICEPRESIDENTE | SENADOR | DIPUTADO",
  "strDepartamento": "LIMA",
  "strSexo": "MASCULINO | FEMENINO",
  "strFechaNacimiento": "DD/MM/AAAA",
  "strEstadoCandidato": "INSCRITO | EXCLUIDO",
  "urlFoto": "https://...",
  "urlLogo": "https://...",
  "strCodExpedienteExt": "JNE-XXXX",
  "hojaDeVida": { ... }
}
```

### Hoja de Vida (dentro de candidato)

```json
{
  "oDatosPersonales": { ... },
  "educacion": [ ... ],
  "experienciaLaboral": [ ... ],
  "sentenciasPenales": [ ... ],
  "sentenciasCiviles": [ ... ],
  "bienesInmuebles": [ ... ],
  "bienesVehiculos": [ ... ],
  "anotacionesMarginal": [ ... ]
}
```

### Plan de Gobierno (por dimension)

```json
{
  "dimensionSocial": [
    {
      "txPgProblema": "Descripcion del problema",
      "txPgObjetivo": "Objetivo a alcanzar",
      "txPgIndicador": "Indicador de exito",
      "txPgMeta": "Meta cuantificable"
    }
  ],
  "dimensionEconomica": [ ... ],
  "dimensionAmbiental": [ ... ],
  "dimensionInstitucional": [ ... ]
}
```

Ver [DICCIONARIO_DATOS.md](DICCIONARIO_DATOS.md) para la descripcion completa de todos los campos.

---

## APIs Descubiertas

El scraper utiliza las siguientes APIs publicas del JNE (reverse-engineered):

| Endpoint | Descripcion |
|---|---|
| `https://web.jne.gob.pe/serviciovotoinformado/api/votoinf/listarCanditatos` | Listado de candidatos por tipo de eleccion |
| `https://web.jne.gob.pe/serviciovotoinformado/api/votoinf/HVConsolidado` | Hoja de vida consolidada por DNI |
| `https://apiplataformaelectoral3.jne.gob.pe/api/v1/orgpoliticasdetalle` | Detalle de organizacion politica |
| `https://apiplataformaelectoral3.jne.gob.pe/api/v1/plangobierno` | Plan de gobierno por partido |
| `https://apiplataformaelectoral3.jne.gob.pe/api/v1/detalle-plangobierno` | Dimensiones del plan de gobierno |
| `https://mpesije.jne.gob.pe/apidocs/` | Fotos de candidatos |
| `https://sroppublico.jne.gob.pe/Consulta/Simbolo/GetSimbolo/` | Logos de partidos |

---

## Como Contribuir

1. Fork del repositorio
2. Crea una rama: `git checkout -b feature/mi-aporte`
3. Haz tus cambios y commits: `git commit -m "Agrego cruce con SUNAT"`
4. Push: `git push origin feature/mi-aporte`
5. Abre un Pull Request

### Ideas de contribucion

- Scripts de cruce con otras entidades del Estado
- Visualizaciones de datos (mapas, graficos)
- Actualizacion de datos a medida que el JNE actualice su portal
- Exportadores a otros formatos (SQLite, Parquet, CSV plano)
- Interfaz web simple para consultar candidatos

---

## Aviso Legal

Los datos contenidos en este repositorio son **informacion publica** obtenida del portal oficial del Jurado Nacional de Elecciones (JNE) de Peru. Su extraccion y redistribucion se realiza con fines educativos, periodisticos y de responsabilidad ciudadana, en concordancia con:

- La Ley N° 27806 — Ley de Transparencia y Acceso a la Informacion Publica
- La normativa electoral que obliga a los candidatos a declarar su informacion

Este proyecto **no modifica, falsifica ni extrae datos privados**. Toda la informacion fue declarada voluntariamente por los candidatos ante el JNE.

---

## Licencia

[MIT](LICENSE) — Michael Coaguila, 2026
