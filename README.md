# Wordle Simplificado

Juego interactivo de palabras desarrollado con Python y Streamlit. Proyecto de Programación — Quiz 3.

## Integrantes
- Emily Perez
- Carlos Polit
- Wimpper Yagual

## Funcionamiento
Adivina una palabra de cinco letras en seis intentos. El algoritmo utiliza dos recorridos y `Counter` para asignar colores respetando las letras repetidas. La aplicación conserva el estado y presenta estadísticas de la sesión.

## Ejecución local

```bash
pip install -r requirements.txt
streamlit run app.py
```

Abre la dirección que muestra Streamlit (normalmente `http://localhost:8501`).

## Código original
[Notebook de Google Colab](https://colab.research.google.com/drive/1eLQQv5sk55G2gQbnTV0h5521TQ4mSluO).

Las estadísticas son de sesión, no se almacenan permanentemente.
