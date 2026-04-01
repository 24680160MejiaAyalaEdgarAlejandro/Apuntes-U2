# 📦 Unidad 2: Componentes y Librerías 🚀
## 📱 Desarrollo Multiplataforma (Web & Android) | Flet & Python

---

### 🛠️ Tecnologías y Entorno de Desarrollo
![Python](https://img.shields.io/badge/Python_3.12-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flet](https://img.shields.io/badge/Flet_Framework-0052FF?style=for-the-badge&logo=flutter&logoColor=white)
![Netlify](https://img.shields.io/badge/Netlify_Deploy-00C7B7?style=for-the-badge&logo=netlify&logoColor=white)
![Android](https://img.shields.io/badge/Android_App-3DDC84?style=for-the-badge&logo=android&logoColor=white)

* **Lenguaje Core:** Python 🐍
* **UI Framework:** Flet (Basado en la arquitectura de componentes de Flutter) 🎨
* **Distribución:** Web (Netlify) y APK Nativa (Android) 🌐📱
* **Paradigma:** Programación Orientada a Objetos y Modularización.

---

> [!IMPORTANT]
> **RESUMEN DE LA UNIDAD:** En esta sección se documenta la transición hacia el desarrollo modular. Aprendimos a utilizar librerías externas para crear componentes reutilizables que funcionan tanto en entornos web como móviles con un solo código base.

![](https://raw.githubusercontent.com/andreasbm/readme/master/assets/lines/rainbow.png)

<div align="center">
  <h2> ⚙️ 2.1 Definición de Componentes, Paquetes y Librerías </h2>
</div>

Para construir software escalable, dividimos el código en tres niveles:
1. **Librerías:** Herramientas externas que importamos (ej. `flet`).
2. **Paquetes:** Conjuntos de módulos organizados.
3. **Componentes:** Piezas individuales de la interfaz que nosotros mismos diseñamos para ser reutilizadas.

En el desarrollo de software moderno, la eficiencia no se logra escribiendo todo desde cero, sino organizando el código en unidades lógicas:

Componentes: Es la unidad básica de reutilización. En tu proyecto de Flet, la clase ProductoCard es un componente visual. Un componente encapsula datos (nombre, precio) y comportamiento (clics, diseño) en un solo bloque.

Paquetes: Es una carpeta que contiene varios módulos de Python (archivos .py) y un archivo especial llamado __init__.py. Sirve para organizar funciones relacionadas. Por ejemplo, podrías tener un paquete llamado ui_utils que contenga todos tus componentes.

Librerías (Bibliotecas): Es una colección de paquetes diseñados para resolver un problema general. Flet es una librería porque te da todas las herramientas para hacer interfaces sin que tú tengas que programar cómo se dibuja un botón a nivel de píxeles.

---

<div align="center">
  <h2> 📚 2.2 Uso de Librerías Proporcionadas por el Lenguaje </h2>
</div>

En nuestros proyectos de la Unidad 2, explotamos el poder de las librerías:
* **`flet`:** Para la creación de la interfaz gráfica profesional.
* **`random`:** Utilizada en el juego "Piedra, Papel o Tijera" para generar la respuesta de la CPU.
* **`os` / `time`:** Para la gestión de recursos del sistema y pausas en la ejecución.

Python es famoso por su filosofía "Batteries Included" (Baterías Incluidas), lo que significa que ya viene con muchas librerías potentes de fábrica. En tus trabajos de la Unidad 2 usamos:

Librerías Estándar (Built-in):

random: Fundamental en tu juego de Piedra, Papel o Tijera. Se usó random.choice() para que la computadora tomara una decisión impredecible, simulando inteligencia.

math: Proporciona funciones matemáticas. En graficación se usa para convertir ángulos a coordenadas para posicionar elementos.

os / pathlib: Crucial para que tus imágenes se vean tanto en Windows como en Android, ya que gestionan las rutas de los archivos de forma inteligente.

Librerías Externas (Frameworks):

flet: No viene con Python por defecto, pero es la columna vertebral de tu proyecto. Permite que el mismo código de main.py genere una página web en Netlify y una App en tu teléfono.

---

<div align="center">
  <h2> 🎨 2.3 Creación de Componentes Visuales y No Visuales </h2>
</div>

### 🕹️ Caso de Estudio: Piedra, Papel o Tijera (PPT)
A diferencia de un código plano, aquí dividimos el programa en **componentes esenciales**:

#### A. Componentes No Visuales (Lógica)
Es el "cerebro" que no ve el usuario. Se encarga de procesar quién gana.
# Parte esencial: Lógica de comparación

```
opciones = ["Piedra", "Papel", "Tijera"]
cpu = random.choice(opciones)

if usuario == cpu:
    resultado = "Empate"
elif (usuario == "Piedra" and cpu == "Tijera") or ...:
    resultado = "¡Ganaste!"
```

B. Componentes Visuales (UI)
Son los botones y textos que interactúan con el usuario. En el proyecto usamos ft.ElevatedButton y ft.Text.

```
<div align="center">
<table>
<tr>
<td><b>Captura Android (App)</b></td>
<td><b>Captura Web (Netlify)</b></td>
</tr>
<tr>
<td><img src="1000001081.png" width="250"></td>
<td><img src="1000001082.png" width="400"></td>
</tr>
</table>
</div>
```

<div align="center">
<h2> 📦 2.4 Creación y Uso de Librerías del Usuario </h2>
</div>

Para nuestro Proyecto Integrador de Hardware, creamos nuestra propia "librería de componentes" mediante la clase ProductoCard.

Esto nos permitió invocar una tarjeta completa con solo una línea de código, pasando un diccionario como parámetro:

```
# Clase reutilizable definida por el usuario
class ProductoCard(ft.Container):
    def __init__(self, producto):
        super().__init__(
            content=ft.Column([
                ft.Image(src=producto['img']), # Gestión de Assets
                ft.Text(producto['nombre'], size=18, weight="bold"),
                ft.Text(f"${producto['precio']}", color="blue")
            ]),
            border_radius=15,
            shadow=ft.BoxShadow(blur_radius=10)
        )

```
<div align="center">
<h2> 🏁 Conclusión de la Unidad </h2>
</div>

La Unidad 2 nos permitió entender que no necesitamos escribir código diferente para cada dispositivo. Al dominar la creación de componentes personalizados en Python, logramos llevar una misma idea desde un navegador web hasta un dispositivo Android sin perder la esencia del diseño.

<div align="center">
<h2> 📚 Bibliografía (APA) </h2>
</div>

### 📚 Bibliografía y Referencias (APA 7ma Edición)

* **Python Software Foundation.** (2024). *The Python Standard Library: Random and OS modules*. Recuperado de https://docs.python.org/3/library/
* **Flet Framework.** (2024). *Controls and Component-Based UI in Flet*. Recuperado de https://flet.dev/docs/controls/
* **Sommerville, I.** (2011). *Ingeniería de Software* (9na ed.). Pearson Educación. (Sección sobre reutilización de componentes).
* **Van Rossum, G.** (2020). *The Python Language Reference*. Python Software Foundation.
