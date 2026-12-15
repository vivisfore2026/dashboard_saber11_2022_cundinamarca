import streamlit as st
import pandas as pd
import plotly.express as px


st.set_page_config(page_title='Saber 11', page_icon="📶", layout="wide")

@st.cache_data #Guarda el resultado de la funcion en cache
def cargar_datos(): #Definimos la funcion de crear el df con los datos
    df=pd.read_csv("V2_saber11_cundinamarca_limpio.csv", index_col='estu_consecutivo')
    return df

df_saber=cargar_datos()
st.title("Saber 11 - Cundinamarca 2022-2")
#Barra lateral - st.sidebar siempre va en lado izquierdo
st.sidebar.header("Filtros")

#Varias opciones, devuelve una lista
municipios = st.sidebar.multiselect("Municipio", 
                                    options=sorted(df_saber.municipio.unique()),
                                    placeholder="Todos los municipios")

#st.write(municipios) #hacer prueba de lo seleccionado

#una sola opcion
naturaleza=st.sidebar.radio("Tipo Colegio:",["Todas","OFICIAL","NO OFICIAL"])

#Lista desplegable - una sola opcion
zona=st.sidebar.selectbox("Zona", ["Todas","RURAL", "URBANO"])

#Establece un rango, min - max
edad_min, edad_max= st.sidebar.slider("Edad",min_value=14, max_value=30,value=(15,20))
#st.write(edad_min)
#st.write(edad_max)

filtrado = df_saber.copy()

if municipios:
    filtrado = filtrado[filtrado.municipio.isin(municipios)]

if zona!="Todas":
    filtrado = filtrado[filtrado.zona==zona]

if naturaleza != 'Todas':
    filtrado= filtrado[filtrado.naturaleza==naturaleza]

filtrado = filtrado[(filtrado.edad>=edad_min) & (filtrado.edad<=edad_max)]

col1, col2, col3, col4 = st.columns(4)
col1.metric("Estudiantes Evaluados:", f"{len(filtrado):,}".replace(",","."))
col2.metric("Promedio Puntaje Global: ", round(filtrado.punt_global.mean(),1))
col3.metric("Municipios:", len(filtrado.municipio.unique()))
col4.metric('Matematicas: ', round(filtrado.matematicas.mean(),1))

if filtrado.empty:
    st.warning("No hay estudiantes con estos criterios")

#Grafico 1: barras por jornada
por_jornada = filtrado.groupby('jornada')['punt_global'].agg(['count','mean']).round(1).reset_index().sort_values('mean')

grafico_1= px.bar(por_jornada,x='jornada',y='mean', hover_data=['count'],title='Promedio Global por Jornada')
grafico_1.update_layout(template="plotly_white", yaxis_range=[0,400])
#st.plotly_chart(grafico_1,use_container_width=True) #Visualiza el grafico en la pagina

#grafico 2: histograma por naturaleza
Colores={"OFICIAL":"#257de0", "NO OFICIAL":"#f47230"} #Colores de las barras
grafico_2= px.histogram(filtrado,x="punt_global", color="naturaleza", barmode="overlay",
                        color_discrete_map=Colores,
                        nbins=40,title="Distribucion de puntaje global")
grafico_2.update_layout(template='plotly_white', yaxis_title="Cantidad Estudiantes")
#st.plotly_chart(grafico_2, use_container_width=True) #Visualiza el grafico en la pagina

#Dos graficos lado a lado
col1, col2= st.columns(2)
col1.plotly_chart(grafico_1, width="stretch") #stretch: ocupa todo el ancho de la columna
col2.plotly_chart(grafico_2, width="stretch") #stretch: ocupa todo el ancho de la columna
#st.data_editor(por_jornada)
st.dataframe(filtrado)

#Grafico 3: boxplot por jornada - min, Q1, mediana, Q3, max
jornada_orden= filtrado.groupby("jornada")['punt_global'].median().sort_values()

grafico_3 = px.box(filtrado, x="jornada", y="punt_global", color="jornada", 
                   title="Puntaje Global por Jornada")
grafico_3.update_layout(template='plotly_white', showlegend=False)

with st.expander("Ver Grafico BoxPlot por Jornada"):
    st.plotly_chart(grafico_3)

st.markdown("""[Graficos Seaborn](https://colab.research.google.com/drive/1zpd1CDrAyvHUkmmAiXtVhk5jBRXE1hrx?usp=sharing)""")