# Talento Tech - Automatización QA

## Propósito del Proyecto

Framework de automatización de pruebas desarrollado como Proyecto Final Integrador del curso de Automation Testing (Talento Tech). Combina pruebas de interfaz web (UI) sobre [SauceDemo](https://www.saucedemo.com) aplicando el patrón **Page Object Model (POM)** y lectura de datos externos (`CSV`/`JSON`), junto con pruebas automatizadas de API REST sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com).

## Tecnologías Utilizadas

- `Python` como lenguaje principal
- `Pytest` como framework de testing y parametrización
- `Selenium WebDriver` para automatización de pruebas UI 
- `Requests` para automatización de pruebas de API REST
- `pytest-html` para generación de reportes HTML con capturas embebidas
- `logging` (módulo estándar de Python) para registro de ejecución paso a paso
- `Git` y `GitHub` para control de versiones

## Instrucciones para utilizar este repositorio

### Clonar repositorio

```bash
git clone https://github.com/matias-ac/talento-tech-automation-testing.git
cd talento-tech-automation-testing
```

### Crear entorno virtual

```bash
python -m venv venv
```

### Activar el entorno virtual

**Windows:**
```bash
.\venv\Scripts\activate
```

**MacOS/Linux:**
```bash
source venv/bin/activate
```

### Instalar dependencias

```bash
pip install -r requirements.txt
```

## Comandos para ejecución de pruebas

- `pytest`: ejecuta la suite completa (pruebas UI + pruebas de API)  
- `pytest tests/`: ejecuta únicamente las pruebas de UI (login, catálogo y carrito)
- `pytest tests_api/`: ejecuta únicamente las pruebas de API (`GET`, `POST`, `DELETE`)
- `pytest -k "login"`: filtra y ejecuta solo los tests cuyo nombre contenga `"login"`
- `pytest -m only`: solo ejecuta tests marcados como only

## Cómo interpretar los reportes y logs generados

- **Reporte HTML (`reports/reporte.html`):** al abrirlo en un navegador muestra el resumen general de tests ejecutados, su estado (`PASSED` / `FAILED`), la duración de cada prueba y el detalle del error (`traceback`) cuando falla.
- **Capturas de pantalla automáticas (`reports/screenshots/`):** si falla una prueba de UI, el hook configurado en `conftest.py` guarda automáticamente un `.png` con el nombre del test y fecha/hora, y lo embebe directamente dentro de la fila del fallo en `reports/reporte.html`.
- **Logs de ejecución (`logs/log_YYYYMMDD_HHMMSS.log`):** cada ejecución genera un archivo cronológico con nivel `INFO+`, timestamps, pasos clave realizados por cada test y el detalle completo (`logger.exception`) si ocurre un error.

## Estructura del Proyecto

```text
talento-tech-automation-testing/
|-- data/
|   |-- login.csv                  # Datos parametrizados para casos de login
|   |-- products.json              # Datos esperados de productos del catálogo/carrito
|-- docs/                          # Consignas y casos de prueba documentados
|-- logs/                          # Logs generados en cada ejecución
|-- pages/                         # Page Object Model (LoginPage, InventoryPage, CartPage)
|-- reports/                       # Reporte HTML y capturas de fallos (screenshots/)
|-- tests/                         # Pruebas automatizadas de UI (Selenium)
|-- tests_api/                     # Pruebas automatizadas de API (Requests)
|-- utils/                         # Lector de datos (reader.py) y logger (logger.py)
|-- .gitignore
|-- conftest.py                    # Fixture de navegador y hook de capturas en fallos
|-- pytest.ini                     # Configuración global de Pytest y reporte HTML
|-- README.md
|-- requirements.txt
```
