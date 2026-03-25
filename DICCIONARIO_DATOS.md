# Diccionario de Datos — VotoCruzado 2026

Descripcion completa de todos los campos en los archivos JSON generados por el scraper.

---

## 1. Candidatos

Aplica a los archivos: `presidencial_*.json`, `parlamentoAndino_*.json`, `senadoresDistritoUnico_*.json`, `senadoresDistritoMultiple_*.json`, `diputados_*.json`

### Datos Basicos

| Campo | Tipo | Descripcion | Ejemplo |
|---|---|---|---|
| `strNombres` | string | Nombres del candidato | `"JUAN CARLOS"` |
| `strApellidoPaterno` | string | Apellido paterno | `"GARCIA"` |
| `strApellidoMaterno` | string | Apellido materno | `"PEREZ"` |
| `strDocumentoIdentidad` | string | DNI (8 digitos) — clave para cruces | `"12345678"` |
| `strSexo` | string | Genero declarado | `"MASCULINO"` / `"FEMENINO"` |
| `strFechaNacimiento` | string | Fecha de nacimiento (DD/MM/AAAA) | `"15/03/1972"` |
| `strEdad` | string | Edad calculada | `"53"` |
| `strEstadoCandidato` | string | Estado de la candidatura | `"INSCRITO"` / `"EXCLUIDO"` |

### Cargo y Eleccion

| Campo | Tipo | Descripcion | Ejemplo |
|---|---|---|---|
| `strCargo` | string | Cargo al que postula | `"PRESIDENTE"`, `"VICEPRESIDENTE"`, `"SENADOR"`, `"DIPUTADO"`, `"PARLAMENTARIO ANDINO"` |
| `intTipoEleccion` | int | ID del tipo de eleccion | `1` (presidencial), `15` (diputados), `20` (senadores DU), `21` (senadores DM), `3` (andino) |
| `intNroPosicion` | int | Posicion en la lista del partido | `1` |
| `strDepartamento` | string | Departamento por el que postula | `"LIMA"` |
| `strProvincia` | string | Provincia (si aplica) | `"LIMA"` |
| `strDistrito` | string | Distrito electoral | `"LIMA"` |

### Organizacion Politica

| Campo | Tipo | Descripcion | Ejemplo |
|---|---|---|---|
| `idOrganizacionPolitica` | int | ID unico del partido | `14` |
| `strOrganizacionPolitica` | string | Nombre del partido o alianza | `"FUERZA POPULAR"` |
| `strTipoOrganizacion` | string | Tipo de organizacion | `"PARTIDO POLITICO"` / `"ALIANZA ELECTORAL"` |
| `urlLogo` | string | URL del logo del partido | `"https://sroppublico.jne.gob.pe/..."` |

### Multimedia

| Campo | Tipo | Descripcion |
|---|---|---|
| `urlFoto` | string | URL de la foto oficial del candidato |
| `strCodExpedienteExt` | string | Codigo de expediente JNE |

### Hoja de Vida (`hojaDeVida`)

Solo disponible si se ejecuto el scraper con `--hv` o `--todo`.

#### `oDatosPersonales`

| Campo | Descripcion |
|---|---|
| `strNacionalidad` | Nacionalidad declarada |
| `strEstadoCivil` | Estado civil |
| `strGradoInstruccion` | Nivel educativo maximo alcanzado |
| `strProfesionOficio` | Profesion u oficio declarado |

#### `educacion` (lista)

| Campo | Descripcion |
|---|---|
| `strNombreInstitucion` | Nombre del centro educativo |
| `strTipoEducacion` | Basica / Superior / Postgrado |
| `strGradoObtenido` | Titulo o grado obtenido |
| `strAnioInicio` / `strAnioFin` | Periodo de estudios |
| `strPais` | Pais de la institucion |

#### `experienciaLaboral` (lista)

| Campo | Descripcion |
|---|---|
| `strInstitucion` | Nombre de la institucion o empresa |
| `strCargo` | Cargo desempeñado |
| `strAnioInicio` / `strAnioFin` | Periodo de trabajo |
| `strSectorPublicoPrivado` | `"PUBLICO"` / `"PRIVADO"` |

#### `sentenciasPenales` / `sentenciasCiviles` (listas)

| Campo | Descripcion |
|---|---|
| `strDelito` | Tipo de delito o causa |
| `strSentencia` | Descripcion de la sentencia |
| `strOrganoJurisdiccional` | Juzgado o sala emisora |
| `strFechaSentencia` | Fecha de la sentencia |

#### `bienesInmuebles` (lista)

| Campo | Descripcion |
|---|---|
| `strTipoBien` | Tipo de inmueble |
| `strUbicacion` | Ubicacion del bien |
| `strAutovaluo` | Valor declarado (S/) |
| `strCondicion` | `"PROPIETARIO"` / `"COPROPIETARIO"` |

#### `bienesVehiculos` (lista)

| Campo | Descripcion |
|---|---|
| `strMarca` | Marca del vehiculo |
| `strModelo` | Modelo |
| `strAnio` | Año de fabricacion |
| `strValorEstimado` | Valor estimado declarado (S/) |

#### `anotacionesMarginal` (lista)

Anotaciones en el DNI del candidato (arrestos, antecedentes, etc.)

| Campo | Descripcion |
|---|---|
| `strDescripcion` | Descripcion de la anotacion |
| `strFecha` | Fecha de la anotacion |

---

## 2. Organizaciones Politicas

Archivo: `organizaciones_politicas_*.json`

| Campo | Tipo | Descripcion | Ejemplo |
|---|---|---|---|
| `idOrganizacionPolitica` | int | ID unico del partido | `14` |
| `nombreOrg` | string | Nombre oficial del partido | `"FUERZA POPULAR"` |
| `presidente_org` | string | Nombre del presidente del partido | `"KEIKO SOFIA FUJIMORI HIGUCHI"` |
| `fechaInscripcion` | string | Fecha de inscripcion ante el JNE | `"15/04/2010"` |
| `principioS_IDEARIO_ORG` | string | Declaracion de principios e ideario (texto largo) | |
| `modalidadElecciones` | string | Como eligio a sus candidatos | `"Delegados"` / `"Afiliados"` |
| `nrO_ELECTORES_AFILIADOS` | int | Numero de afiliados habilitados para votar en primarias | |
| `porcentajE_PRIMARIAS` | float | Porcentaje de participacion en elecciones internas | |
| `procesoS_PARTICIPO` | string | Procesos electorales anteriores en los que participo | |
| `autoriadeS_ELECTAS` | string | Autoridades elegidas en procesos anteriores | |
| `weB_OFICIAL` | string | URL del sitio web oficial del partido | |
| `logO_URL` | string | URL del logo oficial | |

---

## 3. Planes de Gobierno

Archivo: `planes_de_gobierno_*.json`

### Metadata del Plan

| Campo | Tipo | Descripcion |
|---|---|---|
| `idOrganizacionPolitica` | int | ID del partido |
| `nombre` | string | Nombre del partido |
| `tipo` | string | `"PARTIDO"` / `"ALIANZA"` |
| `idPlanGobierno` | int | ID unico del plan registrado |
| `estado` | string | Estado del plan (`"PRESENTADA"`) |
| `urlPdfCompleto` | string | URL de descarga del plan completo en PDF |
| `urlPdfResumen` | string | URL de descarga del resumen ejecutivo en PDF |

### Dimensiones del Plan (estructura identica para las 4)

Cada dimension (`dimensionSocial`, `dimensionEconomica`, `dimensionAmbiental`, `dimensionInstitucional`) es una lista de objetos con:

| Campo | Tipo | Descripcion |
|---|---|---|
| `txPgProblema` | string | Descripcion del problema identificado |
| `txPgObjetivo` | string | Objetivo que se propone alcanzar |
| `txPgIndicador` | string | Indicador para medir el exito |
| `txPgMeta` | string | Meta cuantificable y con plazo |

---

## 4. Dataset Completo

Archivo: `voto_informado_2026_COMPLETO_*.json`

Contiene todas las colecciones unificadas en un solo objeto JSON:

```json
{
  "metadata": {
    "fecha_extraccion": "2026-03-24T19:43:...",
    "proceso_electoral": 124,
    "total_candidatos": 9069
  },
  "candidatos": {
    "presidencial": [ ... ],
    "parlamentoAndino": [ ... ],
    "senadoresDistritoUnico": [ ... ],
    "senadoresDistritoMultiple": [ ... ],
    "diputados": [ ... ]
  },
  "organizaciones_politicas": [ ... ],
  "planes_de_gobierno": [ ... ]
}
```

---

## Tipos de Cargo (valores posibles de `strCargo`)

| Valor | Descripcion |
|---|---|
| `PRESIDENTE` | Candidato a Presidente de la Republica |
| `VICEPRESIDENTE` | Candidato a Primer o Segundo Vicepresidente |
| `SENADOR` | Candidato al Senado (DU o DM) |
| `DIPUTADO` | Candidato a la Camara de Diputados |
| `PARLAMENTARIO ANDINO` | Candidato al Parlamento Andino |

## Estados del Candidato (valores posibles de `strEstadoCandidato`)

| Valor | Descripcion |
|---|---|
| `INSCRITO` | Candidatura vigente y aceptada |
| `EXCLUIDO` | Candidatura excluida por el JNE |
| `IMPROCEDENTE` | Candidatura declarada improcedente |
| `RENUNCIA` | El candidato renuncio a la candidatura |

---

## Configuracion del Scraper

| Constante | Valor | Descripcion |
|---|---|---|
| `ID_PROCESO` | `124` | ID del proceso electoral 2026 |
| Presidencial | `1` | ID tipo de eleccion |
| Parlamento Andino | `3` | ID tipo de eleccion |
| Senadores DU | `20` | ID tipo de eleccion |
| Senadores DM | `21` | ID tipo de eleccion |
| Diputados | `15` | ID tipo de eleccion |
