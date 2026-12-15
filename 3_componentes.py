import streamlit as st
import pandas as pd

st.set_page_config(page_title='Saber 11', page_icon="📶", layout="wide")

@st.cache_data #Guarda el resultado de la funcion en cache
def cargar_datos(): #Definimos la funcion de crear el df con los datos
    df=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo')
    return df

df_saber=cargar_datos()

#Barra lateral - st.sidebar siempre va en lado izquierdo
st.sidebar.title("Saber 11")
st.sidebar.write("Cundinamarca - Periodo 2022-2")
st.sidebar.caption("Fuente: ICFES - datos.gov.co")

st.title("Saber 11 - Cundinamarca 2022-2")

#Columnas: dividen el ancho de la pagina
col1, col2, col3, col4 = st.columns(4)
col1.metric("Estudiantes Evaluados:", f"{len(df_saber):,}".replace(",","."))
col2.metric("Promedio Puntaje Global: ", df_saber.punt_global.mean().round(1))
col3.metric("Municipios:", len(df_saber.municipio.unique()))
col4.metric('Matematicas: ', df_saber.matematicas.mean().round(1))

#Pestañas: contenido separado que el usuario elige
p1, p2, p3=st.tabs(["Por Jornada","Por Tipo", "Por Zona"])

with p1:
    st.subheader("Promedio por Jornada")
    jornada=df_saber.groupby('jornada')['punt_global'].mean().round(1).sort_values(ascending=False)
    st.dataframe(jornada)

with p2:
    st.subheader("Promedio por Tipo")
    tipo=df_saber.groupby('naturaleza')['punt_global'].mean().round(1).sort_values(ascending=False)
    st.dataframe(tipo)
with p3:
    st:subheader("Promedio por Zona")
    zona=df_saber.groupby("zona")['punt_global'].mean().round(1).sort_values(ascending=False)
    col1_z, col2_z= st.columns(2)
    col1_z.dataframe(zona)
    dif_z=zona.loc['RURAL']-zona.loc['URBANO']
    col2_z.metric("Diferencia: ", round(dif_z,1))

#Acordeon: el contenido se abre-cierra al hacer clic
with st.expander("Ver Primeras filas"):
    st.dataframe(df_saber.head(50))

