#pip install streamlit
#Para ejecutar desde la terminal
#streamlit run hola.py

import streamlit as st
import pandas as pd

st.title("Pruebas Saber 11 - 2022") #Titulo Grande
st.header("Mi primer dashboard")    #Encabezado
st.subheader("Modulo de Analisis de Datos") #Sub Encabezado
st.write("Hola 😉 Está página se escribio **solo con python**.")

st.markdown("""
            Con **markdown** se puede dar formato al texto:
            - *cursiva*, **negrita**
            - listas
            - [enlaces](https://www.datos.gov.co/)
            """)

df_saber= pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo')
st.dataframe(df_saber[df_saber.municipio=='MADRID']) #Cargar df en el navegador

st.info("Los datos son del Icfes: *Resultados Unicos saber 11*, datos.gov.co") #Color azul
st.success("!Streamlit Funciona¡")      #Color verde
st.warning("Esto es una advertencia")   #Color amarillo

st.divider()        #Linea divisora
st.caption("Pie de página: Texto pequeño y color gris")    #Hacer pie de pagina