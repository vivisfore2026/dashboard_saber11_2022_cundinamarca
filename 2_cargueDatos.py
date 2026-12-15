import streamlit as st
import pandas as pd

st.title("Saber 11 - Cundinamarca 2022-2")

@st.cache_data #Guarda el resultado de la funcion en cache
def cargar_datos(): #Definimos la funcion de crear el df con los datos
    df=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo')
    return df

df_saber=cargar_datos()

#Metricas (KPI): Muestra numero en texto grande
st.metric("Estudiantes Evaluados:", f"{len(df_saber):,}".replace(",","."))
st.metric("Promedio Puntaje Global: ", df_saber.punt_global.mean().round(1))
st.metric("Municipios:", len(df_saber.municipio.unique()))
st.metric('Matematicas: ', df_saber.matematicas.mean().round(1))

#Tabla con las primeras 100 filas
st.subheader("Primeras 100 filas")
st.dataframe(df_saber.head(100))

#Tabla Resumen
st.subheader("Promedio por Jornada")
resumen=df_saber.groupby('jornada')['punt_global'].agg(['count','mean']).round(1).sort_values('mean', ascending=False)
st.dataframe(resumen)

st.subheader('Numero de estudiantes por zona')
zona=df_saber.groupby('zona')['genero'].count()
st.dataframe(zona)

#ejercicio:
#Agregar metrica con promedio matematicas
#Tabla con numero de estudiantes por zona

