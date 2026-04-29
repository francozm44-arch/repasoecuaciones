import streamlit as st
import random
from streamlit_extras.let_it_rain import rain

st.set_page_config(page_title='Repaso de Ecuaciones', page_icon='➗')

st.title('➗ Repaso de Ecuaciones de Primer Grado')
st.write('Resuelve ecuaciones donde **x** es un entero entre 1 y 10.')

# Inicializar estado
if 'solucion' not in st.session_state:
    st.session_state.solucion = None
if 'ecuacion' not in st.session_state:
    st.session_state.ecuacion = ''
if 'respondido' not in st.session_state:
    st.session_state.respondido = False


def nueva_ecuacion():
    x = random.randint(1, 10)
    a = random.randint(1, 5)
    b = random.randint(0, 10)
    c = a * x + b
    st.session_state.solucion = x
    st.session_state.ecuacion = f'{a}x + {b} = {c}'
    st.session_state.respondido = False

# Crear primera ecuación
if st.session_state.solucion is None:
    nueva_ecuacion()

st.subheader(f"Resuelve: {st.session_state.ecuacion}")

respuesta = st.number_input('Ingresa el valor de x:', min_value=1, max_value=10, step=1)

col1, col2 = st.columns(2)
with col1:
    if st.button('Verificar respuesta'):
        st.session_state.respondido = True
        if int(respuesta) == st.session_state.solucion:
            st.success('¡Correcto! 🎉')
            st.snow()
        else:
            st.error(f'Incorrecto. Intenta otra vez.')

with col2:
    if st.button('Nuevo ejercicio'):
        nueva_ecuacion()
        st.rerun()

if st.session_state.respondido:
    st.caption('Tip: despeja x aislando el término con x.')
