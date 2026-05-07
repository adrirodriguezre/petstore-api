# Petstore API — Ejercicio Técnico

Proyecto en Python que interactúa con la API pública de [Petstore](https://petstore.swagger.io/) para crear usuarios, listar mascotas vendidas y analizar nombres duplicados.

---

## Estructura del proyecto

```
petstore/
├── src/
│   ├── main.py           # Punto de entrada
│   ├── petstore_api.py   # Cliente HTTP de la API
│   ├── handler.py        # Lógica de procesamiento de datos
│   └── output.py         # Gestor del output en terminal y archivo
├── tests/
│   └── test_petstore.py  # Tests unitarios
├── output.log            # Resultado de la última ejecución (se genera al ejecutar)
└── requirements.txt      # Dependencias del proyecto
```

---

## 1. Instalar Python

El proyecto requiere **Python 3.10 o superior**.

### Linux

```bash
sudo apt update
sudo apt install python3 python3-pip
```

Verifica la instalación:
```bash
python3 --version
pip3 --version
```

### Windows

1. Descarga el instalador desde [https://www.python.org/downloads](https://www.python.org/downloads)
2. Ejecuta el instalador
3. **Importante:** marca la casilla `Add Python to PATH` antes de instalar

Verifica la instalación abriendo una terminal (`cmd` o `PowerShell`):
```bash
python --version
pip --version
```

---

## 2. Descargar el proyecto

### Opción A — Con Git

**Linux:**
```bash
sudo apt install git
git clone <url-del-repositorio>
cd petstore
```

**Windows:**
1. Descarga Git desde [https://git-scm.com/download/win](https://git-scm.com/download/win)
2. Instálalo y abre `Git Bash`
3. Ejecuta:
```bash
git clone <url-del-repositorio>
cd petstore
```

### Opción B — Sin Git

Descarga el proyecto como ZIP desde el repositorio, descomprímelo y accede a la carpeta desde la terminal.

---

## 3. Instalar dependencias

Desde la raíz del proyecto:

### Linux
```bash
pip3 install -r requirements.txt
```

### Windows
```bash
pip install -r requirements.txt
```

---

## 4. Ejecutar el proyecto

### Linux
```bash
python3 src/main.py
```

### Windows
```bash
python src/main.py
```

El script imprimirá los resultados en terminal y generará un archivo `output.log` en la raíz del proyecto con los mismos resultados.

---

## 5. Ejecutar los tests unitarios

### Linux
```bash
pip3 install pytest
pytest tests/ -v
```

### Windows
```bash
pip install pytest
pytest tests/ -v
```

---

## Qué hace el script

**Punto 1 — Crear usuario y recuperar sus datos**
Crea un usuario en la API mediante `POST /user` y recupera sus datos con `GET /user/{username}`.

**Punto 2 — Listar mascotas vendidas**
Llama al endpoint `GET /pet/findByStatus?status=sold` y lista todas las mascotas vendidas en formato `{id, name}`. Las mascotas sin nombre son descartadas.

**Punto 3 — Conteo de nombres**
Procesa la lista de mascotas vendidas e identifica cuántas mascotas comparten el mismo nombre, ordenadas de mayor a menor repetición.
