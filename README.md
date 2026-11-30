# SauceDemo Automation Testing — Page Object Model (POM)

Suite de pruebas end-to-end (E2E) automatizadas sobre [SauceDemo](https://www.saucedemo.com/) implementada en **Python**, **Selenium WebDriver** y **pytest** siguiendo el patrón de diseño **Page Object Model (POM)**.

---

## 🎯 Propósito del Proyecto

Automatizar y validar de forma modular y mantenible los principales flujos de SauceDemo:

- **Autenticación (Login):** usuarios válidos, credenciales inválidas, usuario bloqueado y pruebas parametrizadas.
- **Catálogo / Inventario:** validación de título, URL, listado de productos, precios y elementos de interfaz (menú, filtro, carrito).
- **Carrito de compras:** verificación de estado inicial, agregado de productos (primer producto y productos específicos parametrizados) y validación de contenido.
- **Flujo completo End-to-End (E2E):** login → catálogo → agregado y eliminación de productos en carrito → regreso al catálogo → cierre de sesión.

---

## 🗂️ Estructura del Proyecto

```text
pre-entrega-automation-testing-ana-lubari/
├── pages/
│   ├── __init__.py
│   ├── login_page.py        # Page Object de la pantalla de login
│   ├── inventory_page.py    # Page Object del catálogo de productos
│   └── cart_page.py         # Page Object del carrito de compras
├── tests/
│   ├── __init__.py
│   ├── test_login.py        # Tests de login y escenarios parametrizados
│   ├── test_catalog.py      # Tests de verificación del catálogo
│   ├── test_cart.py         # Tests de interacción con el carrito
│   └── test_e2e.py          # Test de flujo completo end-to-end
├── conftest.py              # Fixtures globales (driver, credenciales, usuario_logueado)
├── pytest.ini               # Configuración de pytest y marcadores personalizados
├── requirements.txt         # Dependencias del proyecto
├── .gitignore
└── README.md
```

---

## 🛠️ Tecnologías Utilizadas

- **[Python 3](https://www.python.org/):** lenguaje principal del proyecto.
- **[Selenium WebDriver 4+](https://www.selenium.dev/):** automatización de navegador, locators centralizados y esperas explícitas (`WebDriverWait` + `expected_conditions`).
- **[pytest](https://docs.pytest.org/):** framework de pruebas, fixtures con scope apropiado, parametrización y marcadores.
- **[pytest-html](https://pytest-html.readthedocs.io/):** generación de reportes HTML autocontenidos.
- **Google Chrome + Selenium Manager:** ejecución automatizada en Chrome (Selenium Manager descarga y gestiona ChromeDriver automáticamente).

---

## ⚙️ Instalación y Configuración

### 1. Requisitos previos
Asegurate de tener instalado **Python 3.10+** y **Google Chrome**.

### 2. Clonar el repositorio
```bash
git clone https://github.com/lubari/pre-entrega-automation-testing-ana-lubari.git
cd pre-entrega-automation-testing-ana-lubari
```

### 3. Crear entorno virtual (recomendado)
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 4. Instalar dependencias
```bash
pip install -r requirements.txt
```
*(Si instalás a nivel de sistema en Linux sin entorno virtual, agregá `--break-system-packages`).*

> **Modo headless:** para correr Chrome sin interfaz gráfica, descomentá las opciones `--headless=new` y `--window-size=1920,1080` dentro de `conftest.py`.

---

## 🚀 Ejecución de Tests

### Ejecutar toda la suite
```bash
pytest -v
```

### Ejecutar por archivo o test individual
```bash
# Por archivo
pytest tests/test_login.py -v
pytest tests/test_catalog.py -v
pytest tests/test_cart.py -v
pytest tests/test_e2e.py -v

# Test individual
pytest tests/test_login.py::test_login_exitoso_credenciales_validas -v
```

### Ejecutar por marcadores
```bash
# Ver todos los marcadores configurados
pytest --markers

# Tests críticos (smoke)
pytest -m smoke -v

# Suite de regresión
pytest -m regression -v

# Por módulo funcional
pytest -m login -v
pytest -m catalog -v
pytest -m cart -v
pytest -m e2e -v
```

---

## 📊 Reporte HTML

Para ejecutar la suite completa y generar un reporte HTML autocontenido:

```bash
pytest --html=reporte_pom.html --self-contained-html -v
```

Para abrirlo en el navegador (Linux):
```bash
xdg-open reporte_pom.html
```

---

## 🧩 Fixtures y Marcadores

### Fixtures principales (`conftest.py`)
- `driver` (`scope="function"`): instancia limpia de Chrome optimizada por test con cierre garantizado (`try/finally`).
- `usuario_logueado` (`scope="function"`): inicia sesión con `standard_user` y retorna el `driver` en la página de inventario.
- `credenciales_validas` (`scope="session"`): usuarios válidos parametrizados de SauceDemo.
- `credenciales_invalidas` (`scope="session"`): combinaciones inválidas para validar mensajes de error.
- `usuario_bloqueado` (`scope="session"`): credenciales de `locked_out_user`.

### Marcadores (`pytest.ini`)
- `smoke`: tests críticos de verificación rápida.
- `regression`: tests completos de regresión.
- `login`: pruebas de autenticación.
- `catalog`: pruebas del catálogo de productos.
- `cart`: pruebas del carrito de compras.
- `e2e`: flujos completos end-to-end.

---

## 👤 Autor

**Ana Victoria Lubari**

Proyecto desarrollado para el curso de Automatización de Testing utilizando Page Object Model (POM) sobre SauceDemo.
