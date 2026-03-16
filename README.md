# aecid_ml

Este proyecto contiene scripts y datos para la generación de archivos CSV de ejemplo relacionados con AECID (Agencia Española de Cooperación Internacional para el Desarrollo).

## Estructura del proyecto

- **generar_csv_fake_aecid.py**: Script principal para generar archivos CSV de ejemplo.
- **csv_fake_aecid/**: Carpeta que contiene los archivos CSV generados.
    - `actividades.csv`
    - `ambitos.csv`
    - `indicadores_ampliados.csv`
    - `paises.csv`
    - `subambitos.csv`


## Configuración de entorno virtual

### Instalación de venv

Si no tienes el módulo `venv` instalado, sigue estas instrucciones:

#### Linux/MacOS

```bash
sudo apt-get update && sudo apt-get install python3-venv
```
O en sistemas basados en RedHat:
```bash
sudo dnf install python3-venv
```
O en MacOS (con Homebrew):
```bash
brew install python@3
```

#### Windows

El módulo `venv` suele estar incluido por defecto en las instalaciones de Python 3 en Windows. Si recibes un error, asegúrate de haber instalado Python desde la página oficial y de haber marcado la opción "Add Python to PATH" durante la instalación.


Se recomienda utilizar un entorno virtual para gestionar las dependencias de Python y evitar conflictos con otros proyectos.

### Linux/MacOS

```bash
python3 -m venv venv
source venv/bin/activate
```

### Windows

```bat
python -m venv venv
venv\Scripts\activate
```

Para instalar dependencias adicionales, utiliza:

```bash
pip install -r requirements.txt
```

## Uso


1. Asegúrate de tener Python instalado en tu sistema.
2. Si deseas cambiar el número de actividades generadas, edita la variable `NUM_FILAS_ACTIVIDADES` al inicio del archivo `generar_csv_fake_aecid.py` y asigna el valor deseado.

    Por ejemplo:
    ```python
    NUM_FILAS_ACTIVIDADES = 20
    ```

3. Ejecuta el script para generar o actualizar los archivos CSV:

    ```bash
    python generar_csv_fake_aecid.py
    ```

4. Los archivos CSV se encontrarán en la carpeta `csv_fake_aecid/`.

## Descripción de los archivos CSV

- **actividades.csv**: Contiene información de actividades.
- **ambitos.csv**: Lista de ámbitos temáticos.
- **indicadores_ampliados.csv**: Indicadores detallados para análisis.
- **paises.csv**: Relación de países.
- **subambitos.csv**: Subdivisiones de los ámbitos.

## Autor

- Anselmo

## Licencia

Este proyecto se distribuye bajo la licencia MIT.
