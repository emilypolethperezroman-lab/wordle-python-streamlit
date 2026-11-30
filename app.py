import random #Modulo random  para seleccionar las palabras de manera aleatoria
#collections es un módulo de la biblioteca estándar utilizado para almacenar, organizar y contar data.
from collections import Counter # Counter es una clase del módulo collections
#Utilizamos Counter() para contar las letras de la palabra secreta que todavía están disponibles después de identificar las coincidencias verdes.

LONGITUD_PALABRA = 5 #Establecemos el limite de letras para ocupar en las validaciones y en los ciclos for
MAX_INTENTOS = 6 # Establecemos el limite de intentos por partida


# Definimos diccionario almacenando nombres de color con su codigo para
# representar visualmente los resultados
COLORES = {
    "verde": "#6aaa64",
    "amarillo": "#c9b458",
    "gris": "#787c7e"
}


# Definimos lista almacenando elementos en nuestra lista para guardar las 40
# palabras del juego que se puede seleccionar aleatoriamente
PALABRAS = [
    "PERRO", "GATOS", "LIBRO", "NUBES", "PLAYA",
    "ARBOL", "CASAS", "SALTO", "MUNDO", "CAMPO",
    "FUEGO", "SUELO", "LUNAS", "NOCHE", "VERDE",
    "DULCE", "FRUTA", "RISAS", "RELOJ", "PIANO",
    "BARCO", "RATON", "TIGRE", "QUESO", "FLORA",
    "CIELO", "MONTE", "PLATO", "ARENA", "HIELO",
    "PAPEL", "CALOR", "PERAS", "ROCAS", "LAPIZ",
    "FRESA", "BRAZO", "CLAVE", "GRANO", "NIEVE"
]

def obtener_palabra_secreta(): # Definimos una funcion llamada obtener_palabra_secreta()
    return random.choice(PALABRAS) # Selecciona una palabra que ya esta guardada en nuestra variable PALABRAS
    # Con return devolvemos esa palabra al resto del programa para usarla como
# palabra secreta

def evaluar_intento(intento, secreta):#Creamos funcione para comparar dos palabras y asigna colores a sus letras
#intento: representa la palabra escrita por el jugador.
#secreta: representa la palabra que debe adivinar.

    intento = intento.upper().strip()
    secreta = secreta.upper().strip()
     #upper=convierte las letras minusculas en mayusculas
    #.strip()= elimina espacios en blanco al incio y al final de un texto


# Ocupamos dos if condicionales para decidir si la palabra ingresada es
    # valida o invalida

    #Primer if
    if len(intento) != LONGITUD_PALABRA or not intento.isalpha():
    # len()= devuelve la longuitud de una cadena de texto.
    # not intento.isalpha()=comprueba si la entrada contiene algún
        # carácter que no sea una letra.
        raise ValueError("El intento debe tener 5 letras.") #Rechaza palabras que no cumplen los requisitos.
        #Basta que una condicion sea verdadera para activar ValueError



    #Segundo if
    if len(secreta) != LONGITUD_PALABRA or not secreta.isalpha():
        raise ValueError("La palabra secreta debe tener 5 letras.")#Rechaza palabras que no cumplen los requisitos.

    colores = ["gris"] * LONGITUD_PALABRA
    restantes = Counter()#comienzamos con un contador vacio y se va agregando letras de palabra secreta cuyas posiciones no fueron marcadas en verde

    #Ocupamos dos ciclos for:

    # Primer ciclo: Identifica las letras que estan en la posicion correcta y las marca en verde
    for i in range(LONGITUD_PALABRA):
        if intento[i] == secreta[i]:
            colores[i] = "verde"
        else:
            restantes[secreta[i]] += 1 #Aumentamos el contador de una letra

    # Segundo ciclo ya sabe cuales son verdes gracias al primer ciclo for. Su
    # trabajo es revisa las letras que todavía no son verdes para determinar si
    # existen coincidencias disponibles y marcarlas amarillas.
    for i in range(LONGITUD_PALABRA):
    # La variable i va tomando los valores del range() y permite comparar
        # las letras de ambas palabras en la misma posición.
        letra = intento[i]

        if colores[i] == "verde":
            continue #Si la letra ya fue marcada en verde, no necesito evaluarla nuevamente. Paso directamente a la siguiente posición.

        if restantes[letra] > 0:
            colores[i] = "amarillo"
            restantes[letra] -= 1 #Disminuimos el contador cuando utilizamos una coincidencia para marcar una letra amarrilla

        # Esto evita asignar mas coincidencias de las que realmente existen en la
    # palabra secreta

    return list(zip(intento, colores))
    #zip(intento,colores)= empareja cada letra con su color
    #list(zip(intento, colores))= convierte los resultados del objetivo zip en una lista
    #return=devuelve esa lista desde la función


def verificar_victoria(intento, secreta):#Comprueba si el jugador adivinó la palabra secreta.
    return intento.upper().strip() == secreta.upper().strip()

# ------ INTERFAZ Y ESTADO --------
import streamlit as st  # Importa la librería Streamlit para crear la interfaz web


# BLOQUE 1: Configuración de la página
st.set_page_config(page_title="Wordle 5 Letras", page_icon="🟩", layout="centered")  # Configura el título de la pestaña, ícono y centra el diseño
st.title("🟩 Wordle Simplificado 🟨")  # Muestra el título principal en la parte superior de la app
st.write(f"Adivina la palabra oculta de **{LONGITUD_PALABRA} letras** en un máximo de **{MAX_INTENTOS} intentos**.")


# BLOQUE 2: Memoria de la aplicación (st.session_state)
if "palabra_secreta" not in st.session_state:  # Verifica si aún no hay una palabra secreta guardada en la sesión
    st.session_state.palabra_secreta = obtener_palabra_secreta()  # Asigna una palabra aleatoria llamando a la función de la primera parte
if "intentos" not in st.session_state:  # Verifica si aún no existe la lista de intentos realizados
    st.session_state.intentos = []  # Crea una lista vacía para guardar el historial de jugadas de la partida actual
if "juego_terminado" not in st.session_state:  # Verifica si existe el indicador de fin de partida
    st.session_state.juego_terminado = False  # Inicializa la partida como activa (False)
if "mensaje_final" not in st.session_state:  # Verifica si existe la variable para el mensaje de victoria o derrota
    st.session_state.mensaje_final = ""  # Inicializa el mensaje final como texto vacío

# Variables puente necesarias para graficar las estadísticas
if "historial_intentos" not in st.session_state:  # Verifica si existe la lista global de victorias
    st.session_state.historial_intentos = []  # Guarda en cuántos intentos se ganó cada partida (ej. [3, 4, 2])
if "derrotas" not in st.session_state:  # Verifica si existe el contador global de partidas perdidas
    st.session_state.derrotas = 0  # Inicia el contador de derrotas en cero

def reiniciar_juego():  # Define la función para empezar una nueva ronda sin borrar estadísticas
    st.session_state.palabra_secreta = obtener_palabra_secreta()  # Elige una nueva palabra secreta
    st.session_state.intentos = []  # Vacía los intentos del tablero
    st.session_state.juego_terminado = False  # Reactiva el estado del juego
    st.session_state.mensaje_final = ""  # Limpia el mensaje de resultado anterior


# BLOQUE 3: Renderizado del tablero (6x5)
st.subheader("Tablero")  # Muestra el subtítulo de la sección del tablero
for fila in range(MAX_INTENTOS):  # Recorre cada una de las 6 filas (intentos permitidos)
    cols = st.columns(LONGITUD_PALABRA)  # Divide la fila actual en 5 columnas iguales
    for col in range(LONGITUD_PALABRA):  # Recorre cada una de las 5 casillas de la fila
        if fila < len(st.session_state.intentos):  # Comprueba si esta fila ya fue jugada por el usuario
            letra, nombre_color = st.session_state.intentos[fila][col]  # Extrae la letra y el nombre del color ('verde', 'amarillo' o 'gris')
            bg_color = COLORES[nombre_color]  # Obtiene el código hexadecimal del color desde el diccionario previamente creado
            border_color = bg_color  # Iguala el color del borde al del fondo
            text_color = "white"  # Define el color de la letra en blanco
        else:  # Si la fila aún no se ha jugado (casilla pendiente)
            letra = ""  # Deja la casilla sin letra
            bg_color = "#121213"  # Asigna un fondo oscuro neutro
            border_color = "#3a3a3c"  # Asigna un borde gris tenue
            text_color = "white"  # Mantiene el color de texto por defecto

        cols[col].markdown(  # Inserta código HTML personalizado dentro de la columna actual
            f"""
            <div style="
                background-color: {bg_color};
                border: 2px solid {border_color};
                color: {text_color};
                font-size: 28px;
                font-weight: bold;
                text-align: center;
                line-height: 55px;
                height: 55px;
                border-radius: 6px;
                margin-bottom: 6px;
            ">
                {letra}
            </div>
            """,  # Estiliza cada celda como un cuadro tipo Wordle con la letra centrada
            unsafe_allow_html=True  # Autoriza a Streamlit a renderizar las etiquetas HTML
        )

st.divider()  # Dibuja una línea horizontal separadora


# BLOQUE 4: Entrada de datos y control de turnos
if not st.session_state.juego_terminado:  # Muestra el formulario solo mientras la partida siga en curso
    with st.form(key="form_intento", clear_on_submit=True):  # Crea un formulario que limpia el campo de texto al enviarse
        palabra_usuario = st.text_input(  # Crea la caja de texto donde el jugador escribe su palabra
            "Escribe una palabra de 5 letras (sin tildes):",  # Etiqueta visible encima del cuadro de texto
            max_chars=LONGITUD_PALABRA  # Limita físicamente la entrada a un máximo de 5 caracteres
        )
        enviar = st.form_submit_button("Probar palabra", use_container_width=True)  # Crea el botón de envío ajustado al ancho del contenedor

        if enviar:  # Se ejecuta cuando el usuario presiona el botón o da Enter
            try:  # Inicia un bloque protegido para capturar errores de validación
                resultado_fila = evaluar_intento(palabra_usuario, st.session_state.palabra_secreta)  # Evalúa las letras y obtiene sus colores
                st.session_state.intentos.append(resultado_fila)  # Guarda el resultado de la fila en el historial de la partida

                if verificar_victoria(palabra_usuario, st.session_state.palabra_secreta):  # Verifica si el usuario acertó la palabra completa
                    st.session_state.juego_terminado = True  # Marca la partida como finalizada
                    num_intentos = len(st.session_state.intentos)  # Cuenta cuántos intentos le tomó ganar
                    st.session_state.mensaje_final = f"🎉 ¡Felicidades! Adivinaste la palabra **{st.session_state.palabra_secreta}** en {num_intentos} intento(s)."  # Prepara el mensaje de victoria
                    st.session_state.historial_intentos.append(num_intentos)  # Registra el número de intentos en el historial para Carlos
                elif len(st.session_state.intentos) >= MAX_INTENTOS:  # Comprueba si ya se usaron los 6 intentos sin acertar
                    st.session_state.juego_terminado = True  # Marca la partida como finalizada
                    st.session_state.mensaje_final = f"❌ ¡Se acabaron los intentos! La palabra secreta era **{st.session_state.palabra_secreta}**."  # Prepara el mensaje de derrota revelando la palabra
                    st.session_state.derrotas += 1  # Suma 1 al contador de derrotas para Carlos

                st.rerun()  # Fuerza a Streamlit a recargar la interfaz inmediatamente para pintar la nueva fila

            except ValueError as error:  # Captura el error si la palabra no tiene 5 letras o tiene números/símbolos
                st.warning(f"⚠️ {error}")  # Muestra una alerta amarilla en pantalla con el mensaje del error


# BLOQUE 5: Pantalla de fin de partida y reinicio
if st.session_state.juego_terminado:  # Se ejecuta únicamente cuando la partida ya terminó
    if "🎉" in st.session_state.mensaje_final:  # Comprueba si el resultado fue una victoria
        st.success(st.session_state.mensaje_final)  # Muestra un recuadro verde de éxito
    else:  # Si el resultado fue una derrota
        st.error(st.session_state.mensaje_final)  # Muestra un recuadro rojo de error

    if st.button("🔄 Jugar otra vez", use_container_width=True):  # Muestra el botón para iniciar una nueva ronda
        reiniciar_juego()  # Llama a la función que limpia las variables de la partida
        st.rerun()  # Recarga la pantalla para mostrar el tablero vacío nuevamente

# ------ ESTADÍSTICAS Y GRÁFICOS --------
from streamlit_bokeh import streamlit_bokeh
import pandas as pd  # Importa pandas para organizar los datos del historial en tablas (DataFrames)
import hvplot.pandas  # Activa el método .hvplot sobre los DataFrames de pandas
import holoviews as hv  # Importa HoloViews para convertir el gráfico de hvPlot a formato Bokeh compatible con Streamlit


# BLOQUE 6: Cálculo de métricas de la sesión
st.divider()  # Dibuja una línea separadora entre el tablero y la zona de estadísticas
st.subheader("📊 Estadísticas de la Sesión")  # Muestra el subtítulo de la sección de estadísticas

victorias = len(st.session_state.historial_intentos)  # Cuenta cuántas partidas se han ganado midiendo el largo de la lista
derrotas = st.session_state.derrotas  # Recupera el total de derrotas acumuladas
partidas_jugadas = victorias + derrotas  # Suma victorias y derrotas para obtener el total de partidas

# Evita división por cero si todavía no se ha terminado ninguna partida
porcentaje_victorias = (victorias / partidas_jugadas * 100) if partidas_jugadas > 0 else 0.0
promedio_intentos = (sum(st.session_state.historial_intentos) / victorias) if victorias > 0 else 0.0

# Muestra las 4 métricas principales en una fila de 4 columnas
col1, col2, col3, col4 = st.columns(4)
col1.metric("Jugadas", partidas_jugadas)  # Total de partidas finalizadas
col2.metric("Victorias", victorias)  # Total de palabras adivinadas
col3.metric("% Éxito", f"{porcentaje_victorias:.0f}%")  # Porcentaje de victorias sin decimales
col4.metric("Promedio", f"{promedio_intentos:.1f}")  # Promedio de intentos por victoria con 1 decimal


# BLOQUE 7: Histograma de intentos con hvPlot
if victorias > 0:  # Solo genera el gráfico si existe al menos una partida ganada
    # Convierte la lista de intentos en un DataFrame de pandas con una columna llamada "Intentos"
    df_historial = pd.DataFrame({"Intentos": st.session_state.historial_intentos})

    # Define los bordes de las barras (0.5 a 6.5) para que cada barra quede centrada en los enteros 1, 2, 3, 4, 5 y 6
    bordes_bins = [i + 0.5 for i in range(MAX_INTENTOS + 1)]

    # Crea el histograma interactivo usando hvPlot
    histograma = df_historial.hvplot.hist(
        y="Intentos",  # Columna que se va a graficar
        bins=bordes_bins,  # Agrupa exactamente por cada número de intento (del 1 al 6)
        color=COLORES["verde"],  # Usa el mismo verde de Wordle definido en la primera parte
        line_color="white",  # Agrega un borde blanco para separar visualmente las barras
        title="Distribución de Intentos por Victoria",  # Título superior del gráfico
        xlabel="Número de intentos",  # Etiqueta del eje X
        ylabel="Partidas ganadas",  # Etiqueta del eje Y
        xticks=list(range(1, MAX_INTENTOS + 1)),  # Fuerza a mostrar solo números enteros del 1 al 6 en el eje X
        height=320,  # Altura del gráfico en píxeles
        responsive=True  # Ajusta el ancho automáticamente al contenedor
    )

    # Convierte el objeto de hvPlot a una figura de Bokeh y la renderiza dentro de Streamlit
    figura_bokeh = hv.render(histograma, backend="bokeh")
    streamlit_bokeh(figura_bokeh, use_container_width=True)
else:
    # Mensaje informativo mientras aún no haya datos suficientes para graficar
    st.info("Aún no hay victorias registradas. ¡Gana tu primera partida para ver el histograma de intentos!")
