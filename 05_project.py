#!/usr/bin/env python
# coding: utf-8

# ¡Hola, Oscar!
# 
# Mi nombre es Tonatiuh Cruz. Me complace revisar tu proyecto hoy.
# 
# Al identificar cualquier error inicialmente, simplemente los destacaré. Te animo a localizar y abordar los problemas de forma independiente como parte de tu preparación para un rol como data-scientist. En un entorno profesional, tu líder de equipo seguiría un enfoque similar. Si encuentras la tarea desafiante, proporcionaré una pista más específica en la próxima iteración.
# 
# Encontrarás mis comentarios a continuación - **por favor no los muevas, modifiques o elimines**.
# 
# Puedes encontrar mis comentarios en cajas verdes, amarillas o rojas como esta:
# 
# <div class="alert alert-block alert-success">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Éxito. Todo está hecho correctamente.
# </div>
# 
# <div class="alert alert-block alert-warning">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Observaciones. Algunas recomendaciones.
# </div>
# 
# <div class="alert alert-block alert-danger">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Necesita corrección. El bloque requiere algunas correcciones. El trabajo no puede ser aceptado con comentarios en rojo.
# </div>
# 
# Puedes responderme utilizando esto:
# 
# <div class="alert alert-block alert-info">

# <div class="alert alert-block alert-success">
# <b>Resumen de la revisión 1</b> <a class="tocSkip"></a>
# 
# Hola Oscar! Has hecho un excelente trabajo con los ajustes, cada vez más cercas de convertirte en un analista de datos. Realizaste la carga de bases, su análisis inicial, sus ajustes, un análisis de algunos variables conmplementado con gráficas y el desarrollo de las pruebas d ehipótesis. Solamente te dejo algunos comentarios para complementar el análisis. 
# 
# Sigue con el excelente trabajo!
# </div>

# # ¿Cuál es la mejor tarifa?
# 
# Trabajas como analista para el operador de telecomunicaciones Megaline. La empresa ofrece a sus clientes dos tarifas de prepago, Surf y Ultimate. El departamento comercial quiere saber cuál de las tarifas genera más ingresos para poder ajustar el presupuesto de publicidad.
# 
# Vas a realizar un análisis preliminar de las tarifas basado en una selección de clientes relativamente pequeña. Tendrás los datos de 500 clientes de Megaline: quiénes son los clientes, de dónde son, qué tarifa usan, así como la cantidad de llamadas que hicieron y los mensajes de texto que enviaron en 2018. Tu trabajo es analizar el comportamiento de los clientes y determinar qué tarifa de prepago genera más ingresos.

# Como plan de acción inicial del presente proyecto, se pretende:
# •	Importar las bases de datos
# •	Analizar la información desde el proceso de importación, los formatos, contenidos, tipos de datos y relación entre bases.
# •	Ubicar la información relevante.
# •	Determinar información que haga falta en medida de lo posible.
# •	Explicar conclusiones, comentarios o sugerencias.

# ## Inicialización

# In[1]:


# Cargar todas las librerías
import pandas as pd
import numpy as np
from matplotlib import pyplot as plt
from math import factorial
from scipy import stats as st
import math as mt
import seaborn as sns


# <div class="alert alert-block alert-success">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# Muy buen trabajo cargando la libreria de math para el redondeo de las variables

# ## Cargar datos

# In[2]:


# Carga los archivos de datos en diferentes DataFrames
users=pd.read_csv('/datasets/megaline_users.csv')
calls=pd.read_csv('/datasets/megaline_calls.csv')
messages=pd.read_csv('/datasets/megaline_messages.csv')
internet=pd.read_csv('/datasets/megaline_internet.csv')
plans=pd.read_csv('/datasets/megaline_plans.csv')


# ## Preparar los datos

# Todas las tablas cumplen con las siguientes condiciones en los títulos de columna:
# •	Separado por comas
# •	Snake_case
# •	Sin espacios iniciales y finales
# 
# Se observa que las tablas de users y plans son listados o catálogos de la compañía, no contemplan registros de actividades.
# Por otro lado, calls, messages e internet reflejan el registro de las actividades por parte de los usuarios. Justo por lo mismo, estás se ligan con la tabla users según el user_id y esta última se liga a su vez con la tabla plans con el dato plan y plan_name.
# 

# ## Tarifas

# In[3]:


# Imprime la información general/resumida sobre el DataFrame de las tarifas
plans.info()


# In[4]:


# Imprime una muestra de los datos para las tarifas
plans.head()


# Se hace mención de que el consumo de internet está valorado y publicado en Gb por lo que es importante hacer las conversiones en las tablas necesarias para unificar dicho rubro y eliminar complicaciones y errores en los cálculos.

# ## Corregir datos

# Conversión de Mb a Gb con equivalencia de 1024 unidades, así como la corrección del nombre de la columna.

# In[5]:


plans['mb_per_month_included']=plans['mb_per_month_included']/1024
plans=plans.rename(columns={'mb_per_month_included':'gb_per_month_included'})
plans.head()


# 
# <div class="alert alert-block alert-success">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Muy buen trabajo!! Es correcto considerar que 1024 megabytes son 1 gigabytes.
#     
# </div>

# ## Enriquecer los datos

# No se requiere adición de datos.

# Se desconoce el origen de las tarifas para los precios de los beneficios incluidos en los planes, sin embargo, si aplicamos las tarifas de los cargos extras a los beneficios incluidos como una prueba para determinar las diferencias en las cuotas, el total para el servicio Surf es de 166 USD y 250 USD para ultimate contra 20 USD y 70 USD respectivamente. Esto podría significar que el precio al público por los servicios es muy bajo o los precios por servicios extra son muy altos.

# ## Usuarios/as

# In[6]:


# Imprime la información general/resumida sobre el DataFrame de usuarios
users.info()


# In[7]:


# Imprime una muestra de datos para usuarios
users.head(10)


# Tabla users cuenta con 466 valores ausentes en columna churn_date. Salvo requerimientos posteriores, no es necesario rellenar datos.

# ### Corregir los datos

# Conversión de tipo de datos datetime.

# In[8]:


users['reg_date']=pd.to_datetime(users.reg_date)
users['churn_date']=pd.to_datetime(users.churn_date)
users.info()


# 
# <div class="alert alert-block alert-warning">
# <b>Comentario Revisor</b> <a class="tocSkip"></a>
# 
# En todos los casos en los que cambiamos el tipo de variable a datetime, te recomiendo agregar el argumento "format='%Y-%m-%d'" dentro de la función to_datetime(). De esta manera, puedes asegurarte siempre de que el formato de la fecha que deseas cambiar sea el que necesitas.
# </div>

# <div class="alert alert-block alert-info">
#     
# Hola Tonatiuh,
# 
# Tienes razón, lo tendré muy en cuenta.

# ### Enriquecer los datos

# Para un requerimiento en la parte final, se retomó la adición de datos, separando el estado de la columna de ciudad.

# In[9]:


users['state'] = users['city'].str.split(',').str[1].str.strip()
users


# ## Llamadas

# In[10]:


# Imprime la información general/resumida sobre el DataFrame de las llamadas
calls.info()


# In[11]:


# Imprime una muestra de datos para las llamadas
calls.head()


# In[12]:


print('El valor mínimo en la columna duración es:',calls['duration'].min())
print('El valor máximo en la columna duración es:',calls['duration'].max())


# In[13]:


print(calls.query('duration==0')['duration'].value_counts())
print('Existen 26,834 valores "0" (cero)')


# Tabla calls cuenta con valores “0” (cero) en columna duration, 26,834, equivalente al 19.48% del total de los datos. Puede tener un efecto importante en cálculos de promedios, principalmente.

# ### Corregir los datos

# Conversión de datos datetime.

# In[14]:


calls['call_date']=pd.to_datetime(calls.call_date)
calls.head()


# ### Enriquecer los datos

# Como parte de las políticas, la duración de las llamadas se redondea a minutos completos por registro de llamada.
# Se extrae el mes de la fecha, para consideraciones tarifarias mensuales.

# In[15]:


calls['duration']=calls['duration'].apply(np.ceil)
calls['month']=calls['call_date'].dt.strftime('%m')
calls.head()


# <div class="alert alert-block alert-success">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Muy buen trabajo en redondear la duración de las llamadas.
#     
# </div>

# ## Mensajes

# In[16]:


# Imprime la información general/resumida sobre el DataFrame de los mensajes
messages.info()


# In[17]:


# Imprime una muestra de datos para los mensajes
messages.head()


# No se detectan problemas en la información.

# ### Corregir los datos

# Conversión de datos datetime.

# In[18]:


messages['message_date']=pd.to_datetime(messages.message_date)
messages.head()


# ### Enriquecer los datos

# Se extrae el mes de la fecha, para consideraciones tarifarias mensuales.

# In[19]:


messages['month']=messages['message_date'].dt.strftime('%m')
messages.head()


# ## Internet

# In[20]:


# Imprime la información general/resumida sobre el DataFrame de internet
internet.info()


# In[21]:


# Imprime una muestra de datos para el tráfico de internet
internet.head()


# In[22]:


print('El valor mínimo en la columna mb_user es:',internet['mb_used'].min())
print('El valor máximo en la columna mb_user es:',internet['mb_used'].max())


# In[23]:


print(internet.query('mb_used==0')['mb_used'].value_counts())
print("Existen 13,747 valores '0' (cero)")


# Mismo caso que en llamadas, en tabla internet, columna mb_used tiene valores “0” (cero), 13747, equivalente al 25.59% del total de los datos.

# ### Corregir los datos

# Conversión de datos datetime.
# Conversión de Mb a Gb con equivalencia de 1024 unidades.
# Cambió de nombre de la columna.

# In[24]:


internet['session_date']=pd.to_datetime(internet.session_date)
internet['mb_used']=internet['mb_used']/1024
internet=internet.rename(columns={'mb_used':'gb_used'})
internet.head()


# 
# <div class="alert alert-block alert-success">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Muy buen trabajo!! Es correcto considerar que 1024 megabytes son 1 gigabytes.
#     
# </div>

# ### Enriquecer los datos

# Se extrae el mes de la fecha, para consideraciones tarifarias mensuales.

# In[25]:


internet['month']=internet['session_date'].dt.strftime('%m')
internet.head()


# Conclusiones Generales al momento de revisión corrección y enriquecimiento de datos

# El caso de los registros de llamada y consumo de datos en cero es muy raro ya que los id de cada operación tienen numeración y fechas distintas, además de que no se consideran datos duplicados. 
# Estos id de las operaciones se generan a partir del user_id más una agregación de dígitos que pueden parecer un conteo, sin embargo, a menudo se pierde algún consecutivo. Se puede encontrar el mismo folio de operación en las distintas tablas pero con diferentes fechas lo que descarta que el consecutivo de operaciones pudiera ser registrado de manera alternativa en las tres tablas.
# Podríamos investigar por qué se dieron los casos de registro “0”. Tres soluciones inmediatas pueden ser:
# *	Considerar las llamadas como un minuto y el internet como un mb.
# *	Considerar media o mediana.
# *	Eliminar los registros en cero. 
# 
# Estas propuestas son iniciales según la observación primaria del caso. Debido al modo de aprendizaje y desarrollo del proyecto (ya que se nos instruye de los pasos a seguir), iré comparando la evolución según el progreso por cada paso. Estos son puntos según mi intuición con el propósito de saber sí tengo una buena consideración inicial.
# 

# ## Estudiar las condiciones de las tarifas

# In[26]:


# Imprime las condiciones de la tarifa y asegúrate de que te quedan claras
plans.head()


# ## Agregar datos por usuario
# 

# In[27]:


# Calcula el número de llamadas hechas por cada usuario al mes. Guarda el resultado.
calls_count=calls.groupby(['user_id','month'])['duration'].count().fillna(0).reset_index()
calls_count=calls_count.rename(columns={'duration':'calls'})
calls_count


# 
# <div class="alert alert-block alert-warning">
# 
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# Si bien es correcta la forma de agrupar para sacar la duración de las llamadas por cada ususario, para proximas ocasiones puedes hacer uso de la siguiente forma:
#     
#     pivot_calls = calls.pivot_table(index=['user_id', 'month'],
#                                 values=['duration'],
#                                 aggfunc=['sum','count']).reset_index()
# 
# </div>

# <div class="alert alert-block alert-info">
#     
# Tonatiuh,
# 
# Sí, en estos casos se me hizo más práctico ".groupby", sin embargo en otros ejercicios he utilizado ".pivot_table" (de hecho, lo prefiero). Intento practicar ambos.

# In[28]:


# Calcula la cantidad de minutos usados por cada usuario al mes. Guarda el resultado.
calls_dur=calls.groupby(['user_id','month'])['duration'].sum().fillna(0).reset_index()
calls_dur=calls_dur.rename(columns={'duration':'call_duration'})
calls_dur


# In[29]:


# Calcula el número de mensajes enviados por cada usuario al mes. Guarda el resultado.
mssgs_count=messages.groupby(['user_id','month'])['message_date'].count().fillna(0).reset_index()
mssgs_count=mssgs_count.rename(columns={'message_date':'messages'})
mssgs_count


# In[30]:


# Calcula el volumen del tráfico de Internet usado por cada usuario al mes. Guarda el resultado.
int_vol=internet.groupby(['user_id','month'])['gb_used'].sum().fillna(0).reset_index()
int_vol['gb_used']=int_vol['gb_used'].apply(np.ceil)
int_vol.head(10)


# In[31]:


calls_mrg = calls_count.merge(calls_dur, on = ["user_id","month"],how="outer")
clls_mssgs_mrg = calls_mrg.merge(mssgs_count, on=["user_id","month"], how="outer")
clls_mssgs_int_mrg = clls_mssgs_mrg.merge(int_vol, on=["user_id","month"])
clls_mssgs_int_mrg=clls_mssgs_int_mrg.fillna(0)
clls_mssgs_int_mrg


# In[32]:


# Añade la información de la tarifa
users_plan_mrg = users.merge(plans,left_on = "plan", right_on="plan_name")
users_plan_mrg=users_plan_mrg.drop('plan_name', axis='columns')
users_activ = clls_mssgs_int_mrg.merge(users_plan_mrg, on=["user_id"])
users_activ.head()


# <div class="alert alert-block alert-success">
# <b>Comentario del revisor</b> <a class="tocSkip"></a>
# 
# Muy buen trabajo!! el merge es correcto para unir todas las bases trabajadas.
#     
# </div>

# In[33]:


# Calcula el ingreso mensual para cada usuario
users_activ['min_call_diff']=users_activ['call_duration']-users_activ['minutes_included']
users_activ['messages_diff']=users_activ['messages']-users_activ['messages_included']
users_activ['gb_diff']=users_activ['gb_used']-users_activ['gb_per_month_included']

users_activ['min_call_add'] = (users_activ['usd_per_minute'] * users_activ['min_call_diff']).mask(users_activ['min_call_diff'] < 0, 0)
users_activ['messages_add'] = (users_activ['usd_per_message'] * users_activ['messages_diff']).mask(users_activ['messages_diff'] < 0, 0)
users_activ['gb_add'] = (users_activ['usd_per_gb'] * users_activ['gb_diff']).mask(users_activ['gb_diff'] < 0, 0)

users_activ['additional_payment']=users_activ ['min_call_add'] + users_activ ['messages_add'] + users_activ ['gb_add']
users_activ['total_payment']=users_activ ['usd_monthly_pay'] + users_activ ['additional_payment']

users_activity =users_activ.drop(['first_name','last_name','age','city','reg_date','churn_date',], axis='columns')

users_activity_list=(users_activity.index)
users_activity['num_ind'] = users_activity_list

users_activity=users_activity.fillna(0)
users_activity.head(10)


# In[34]:


users_activity.describe()


# <div class="alert alert-block alert-danger">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# 
# Recuerda que para este punto, es necesario que ya tengamos los valores redondeados la transformación de megabytes a gigabytes. Esto cobra importancia dado que estamos calculando por cuanto se paso cada usuario, entonces el no redondear puede alterar este valor.
# </div>

# <div class="alert alert-block alert-info">
#     
# Tonatiuh,
# 
# Te comento que el redondeo lo hice desde el principio de este punto (1.12), en la parte de internet (copio a continuación en dónde lo hice):
# 
# #Calcula el volumen del tráfico de Internet usado por cada usuario al mes. Guarda el resultado.
# 
# int_vol=internet.groupby(['user_id','month'])['gb_used'].sum().fillna(0).reset_index()
# 
# int_vol['gb_used']=int_vol['gb_used'].apply(np.ceil)
# 
# int_vol
# 
# De hecho estoy revisando y ningún registro me resulta en decimales.
# 
# Por favor déjame saber si el método ceil es correcto o sólo redondea los números visualmente, pero hasta ahora he revisado mi dataframe "users_activity" (que es mi dataframe ya consolidado) y también recibió los Gb redondeados, a su vez, al multiplicar los Gb por la tarifa adicional, el pago total por Gb extra, también me resulta redondeado. Cabe señalar que el redondeo de minutos por llamadas también lo hice con ".ceil" (1.8.2) y en esa parte no tengo esta nota.
# 
# Despues del dataframe "users_activity" imprimí un ".describe()" que me ayudó para analizar otras cosas que revisé en mi proyecto (justo arriba de tu nota).
# 
# Tengo la impresión de que los números fraccionados que estás viendo son "mean" y "std", sin embargo esos pueden resultar números fraccionados.

# Hola Tonatiuh,
# 
# Te comento que el redondeo lo hice desde el principio de este puento (1.12), en la parte de internet (copio a continuación en dónde lo hice):
# 
# #Calcula el volumen del tráfico de Internet usado por cada usuario al mes. Guarda el resultado.
# 
# int_vol=internet.groupby(['user_id','month'])['gb_used'].sum().fillna(0).reset_index()
# 
# int_vol['gb_used']=int_vol['gb_used'].apply(np.ceil)
# 
# int_vol
# 
# De hecho estoy revisando y ninguno me resulta en decimales.
# 
# Por favor déjame saber si el método ceil es correcto o sólo redondea los números visualmente, pero hasta ahora he revisado mi dataframe "users_activity" (que es mi dataframe ya consolidado) y también recibió los Gb redondeados, a su vez, al multiplicar los Gb con la tarifa adicional, el pago total por Gb extra, también me resulta redondeado. Cabe señalar que el redondeo de minutos por llamadas también lo hice con ".ceil" y en esa parte no tengo esta nota (1.8.2).
# 
# Despues del dataframe "users_activity" imprimí un ".describe()" que me ayudó para analizar otras cosas que revisé en mi proyecto (justo arriba de tu nota).
# 
# Tengo la impresión de que los números fraccionados que estás viendo son "mean" y "std", sin embargo esos pueden resultar números fraccionados.

# <div class="alert alert-block alert-success">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# Hola, Oscar! Tienes, razón, la manera en la que haces el redondeo es perfecto!    

# ## Estudia el comportamiento de usuario

# [Calcula algunas estadísticas descriptivas para los datos agregados y fusionados que nos sean útiles y que muestren un panorama general captado por los datos. Dibuja gráficos útiles para facilitar la comprensión. Dado que la tarea principal es comparar las tarifas y decidir cuál es más rentable, las estadísticas y gráficas deben calcularse por tarifa.]
# 
# [En los comentarios hallarás pistas relevantes para las llamadas, pero no las hay para los mensajes e Internet. Sin embargo, el principio del estudio estadístico que se aplica para ellos es el mismo que para las llamadas.]

# ### Llamadas

# In[35]:


# Compara la duración promedio de llamadas por cada plan y por cada mes. Traza un gráfico de barras para visualizarla.
call_med_pln_mnth = users_activity.pivot_table(index=['month'],
                            columns=['plan'],
                            values=['call_duration'],
                            aggfunc={'call_duration':'mean'}
                           )['call_duration'].fillna(0)
call_med_pln_mnth


# In[36]:


call_med_pln_mnth.plot(ec='black',grid=False, figsize=(10,6) ,kind='bar',xlabel='Mes(Ene-Dic, 01-12)',ylabel='Minutos',title='Duración promedio de llamadas por mes 2018')
plt.show()


# Con excepción de febrero, la duración promedio de llamadas por mes no dista mucho entre ambos planes, a su vez, en ambos casos los promedios se mantienen dentro de los límites de los planes tarifarios.

# In[37]:


# Compara el número de minutos mensuales que necesitan los usuarios de cada plan. Traza un histograma.
call_min_pln_usr_mnth = users_activity.pivot_table(index=['user_id','month'],
                            columns=['plan'],
                            values=['call_duration'],
                            aggfunc={'call_duration':'sum'}
                           )['call_duration'].fillna(0)
call_min_pln_usr_mnth.sample(10)


# In[38]:


call_min_per_month = users_activity.groupby(["user_id","plan","month"]).agg({"call_duration":"sum"}).reset_index()
call_min_per_month

plt.figure(figsize=(10, 5))
for plan in call_min_per_month["plan"].unique():
    uni_plan = call_min_per_month[call_min_per_month["plan"] == plan]
    
    if plan == "surf":
        sns.histplot(uni_plan["call_duration"],bins=15,kde=True, alpha=.2,label="surf")
        
    elif plan == "ultimate":
        sns.histplot(uni_plan["call_duration"],bins=15,kde=True,color="orange", label="ultimate")

plt.title("Distribución de uso mensual de minutos")
plt.xlabel("Minutos")
plt.ylabel("No. de Usuarios")
plt.legend(title="Plans")

plt.show()


# Podemos apreciar que el mayor volumen de operaciones para ambos planes se mantiene alrededor de los 500 minutos. ULTIMATE no rebasa los minutos incluidos, SURF apenas lo rebasa en algunos casos, lo que debe representar ingresos adicionales mínimos por concepto de minutos adicionales.

# In[39]:


# Calcula la media y la varianza de la duración mensual de llamadas.
call_measur_mnth = users_activity.pivot_table(index=['month'],
                            columns=['plan'],
                            values=['call_duration'],
                            aggfunc={'call_duration':['mean','median','std','var']}
                           )['call_duration'].fillna(0)
call_measur_mnth


# In[40]:


# Traza un diagrama de caja para visualizar la distribución de la duración mensual de llamadas
call_min_mnth_box_surf=users_activity[users_activity["plan"] == "surf"]
call_min_mnth_box_surf.boxplot(column ="call_duration", by = "month",figsize=[10,5])
plt.title("Distribución de la duración mensual de llamadas PLAN SURF 2018")
plt.xlabel("Mes(Ene-Dic, 01-12)")
plt.ylabel("Minutos")
plt.show()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana inmediatamente anterior calculados, el rango de minutos en el que se encuentra el mayor número de operaciones y los valores atípicos para el plan SURF.

# In[41]:


call_min_mnth_box_ultim=users_activity[users_activity["plan"] == "ultimate"]
call_min_mnth_box_ultim.boxplot(column ="call_duration", by = "month",figsize=[10,5])
plt.title("Distribución de la duración mensual de llamadas PLAN ULTIMATE 2018")
plt.xlabel("Mes(Ene-Dic, 01-12)")
plt.ylabel("Minutos")
plt.show()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana inmediatamente anterior calculados, el rango de minutos en el que se encuentra el mayor número de operaciones y los valores atípicos para el plan ULTIMATE.

# In[42]:


users_p_plan_add = users_activity.pivot_table(index=['plan'],
                            values=['min_call_add','messages_add','gb_add','additional_payment'],
                            aggfunc={'min_call_add':['sum'],'messages_add':['sum'],'gb_add':['sum'],'additional_payment':['sum']}
                           ).fillna(0)
users_p_plan_add


# Los minutos adicionales apenas representan el 4% de los ingresos adicionales y el 2% de los ingresos totales en caso del plan SURF. Para ULTIMATE no existen casos en que se rebase el límite de minutos incluidos por lo que no se obtienen ingresos correspondientes.

# ### Mensajes

# In[43]:


mssgs_med_pln_mnth = users_activity.pivot_table(index=['month'],
                            columns=['plan'],
                            values=['messages'],
                            aggfunc={'messages':'mean'}
                           )['messages'].fillna(0)
mssgs_med_pln_mnth


# In[44]:


mssgs_med_pln_mnth.plot(ec='black',grid=False, figsize=(10,6) ,kind='bar',xlabel='Mes(Ene-Dic, 01-12)',ylabel='Mensajes',title='Promedio de envío de Mensajes por mes 2018')
plt.show()


# Se aprecia que en valores promediados de mensajes por mes, los usuarios del plan ULTIMATE suelen hacer uso del medio en mayor cantidad, la respuesta a esto debe de ser la holgura que tienen de dicho servicio (1000 mensajes incluidos) en comparación con el plan SURF (50 mensajes incluidos), este último se mantiene dentro del límite por lo que no debe representar ingresos adicionales en el rubro.

# In[45]:


# Comprara el número de mensajes que tienden a enviar cada mes los usuarios de cada plan
mssgs_pln_mnth = users_activity.pivot_table(index=['user_id','month'],
                            columns=['plan'],
                            values=['messages'],
                            aggfunc={'messages':'sum'}
                           )['messages'].fillna(0)
mssgs_pln_mnth


# In[46]:


mssgs_per_month = users_activity.groupby(["user_id","plan","month"]).agg({"messages":"sum"}).reset_index()
mssgs_per_month
plt.figure(figsize=(10, 5))
for plan in mssgs_per_month["plan"].unique():
    mssg_month = mssgs_per_month[mssgs_per_month["plan"] == plan]
    
    if plan == "surf":
        sns.histplot(mssg_month["messages"],bins=10,kde=True, alpha=.2,label="surf")
        
    elif plan == "ultimate":
        sns.histplot(mssg_month["messages"],bins=10,kde=True,color="orange", label="ultimate")

plt.title("Distribución de envío mensual de mensajes")
plt.xlabel("Mensajes")
plt.ylabel("No. de Usuarios")
plt.legend(title="Plans")

plt.show()


# Se presenta la comparación entre planes de los registros mensuales por concepto de mensajes. Tomemos en cuanta que aunque en los promedios presentados por mes el plan ULTIMATE muestra valores más altos, en la presente gráfica el plan SURF muestra un volumen más alto de operaciones debido a que el número de usuarios es poco más del doble de los usuarios de plan ULTIMATE. Aún con ello, el mayor volumen de operaciones para ambos planes se localiza en valores de menos de 10 mensajes por usuario al mes.

# In[47]:


mssgs_measur_mnth = users_activity.pivot_table(index=['month'],
                            columns=['plan'],
                            values=['messages'],
                            aggfunc={'messages':['mean','median','std','var']}
                           )['messages'].fillna(0)
mssgs_measur_mnth


# In[48]:


mssgs_mnth_box_surf=users_activity[users_activity["plan"] == "surf"]
mssgs_mnth_box_surf.boxplot(column ="messages", by = "month",figsize=[10,5])
plt.title("Distribución del envío de mensajes PLAN SURF 2018")
plt.xlabel("Mes(Ene-Dic, 01-12)")
plt.ylabel("Mensajes")
plt.show()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana inmediatamente anterior calculados, el rango de mensajes en el que se encuentra el mayor número de operaciones y los valores atípicos para el plan SURF.

# In[49]:


mssgs_mnth_box_ultim=users_activity[users_activity["plan"] == "ultimate"]
mssgs_mnth_box_ultim.boxplot(column ="messages", by = "month",figsize=[10,5])
plt.title("Distribución del envío de mensajes PLAN ULTIMATE 2018")
plt.xlabel("Mes(Ene-Dic, 01-12)")
plt.ylabel("Mensajes")
plt.show()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana inmediatamente anterior calculados, el rango de mensajes en el que se encuentra el mayor número de operaciones y los valores atípicos para el plan ULTIMATE.

# In[50]:


users_p_plan_add = users_activity.pivot_table(index=['plan'],
                            values=['min_call_add','messages_add','gb_add','additional_payment'],
                            aggfunc={'min_call_add':['sum'],'messages_add':['sum'],'gb_add':['sum'],'additional_payment':['sum']}
                           ).fillna(0)
users_p_plan_add


# Como se comentó en los gráficos, la operación o actividades con mensajes adicionales es mínima en al caso SURF y nula en el caso ULTIMATE, reportando ingresos no representativos.

# ### Internet

# In[51]:


# Compara la cantidad de tráfico de Internet consumido por usuarios por plan
int_med_pln_mnth = users_activity.pivot_table(index=['month'],
                            columns=['plan'],
                            values=['gb_used'],
                            aggfunc={'gb_used':'mean'}
                           )['gb_used'].fillna(0)
int_med_pln_mnth


# In[52]:


int_med_pln_mnth.plot(ec='black',grid=False, figsize=(10,6) ,kind='bar',xlabel='Mes(Ene-Dic, 01-12)',ylabel='Gb',title='Promedio de Gb consumidos por mes 2018')
plt.show()


# Siguiendo la tendencia de llamadas  mensajes, el uso de internet en valores promediados no es muy diferente entre ambos planes, siendo el plan SURF el que parece superar en ciertos casos los límites de Gb incluidos. sin embargo, debemos analizar los valores netos de los casos para saber el volumen de actividades y su reflejo en los ingresos obtenidos.

# In[53]:


int_pln_usr_mnth = users_activity.pivot_table(index=['user_id','month'],
                            columns=['plan'],
                            values=['gb_used'],
                            aggfunc={'gb_used':'sum'}
                           )['gb_used'].fillna(0)
int_pln_usr_mnth


# In[54]:


int_per_month = users_activity.groupby(["user_id","plan","month"]).agg({"gb_used":"sum"}).reset_index()
int_per_month
plt.figure(figsize=(10, 5))
for plan in int_per_month["plan"].unique():
    int_month = int_per_month[int_per_month["plan"] == plan]
    
    if plan == "surf":
        sns.histplot(int_month["gb_used"],bins=10,kde=True, alpha=.2,label="surf")
        
    elif plan == "ultimate":
        sns.histplot(int_month["gb_used"],bins=10,kde=True,color="orange", label="ultimate")

plt.title("Distribución de consumo mensual de internet (Gb)")
plt.xlabel("Consumo en GB")
plt.ylabel("No. de Usuarios")
plt.legend(title="Plans")

plt.show()


# Como se comentó previamente, aunque el valor promediado de consumo de internet mensual parecía dentro de los límites principalmente en el caso SURF el mayor volumen de actividades excede los 15 Gb incluidos en el plan. Esto debe significar ingresos importantes por el servicio. El caso ULTIMATE excede en lo mínimo.

# In[55]:


int_measur_mnth = users_activity.pivot_table(index=['month'],
                            columns=['plan'],
                            values=['gb_used'],
                            aggfunc={'gb_used':['mean','median','std','var']}
                           )['gb_used'].fillna(0)
int_measur_mnth


# In[56]:


int_mnth_box_surf=users_activity[users_activity["plan"] == "surf"]
int_mnth_box_surf.boxplot(column ="gb_used", by = "month",figsize=[10,5])
plt.title("Distribución de consumo de internet (GB) PLAN SURF 2018")
plt.xlabel("Mes(Ene-Dic, 01-12)")
plt.ylabel("Consumo en GB")
plt.show()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana inmediatamente anterior calculados, el rango de Gb en el que se encuentra el mayor número de operaciones y los valores atípicos para el plan SURF.

# In[57]:


int_mnth_box_ultim=users_activity[users_activity["plan"] == "ultimate"]
int_mnth_box_ultim.boxplot(column ="gb_used", by = "month",figsize=[10,5])
plt.title("Distribución de consumo de internet (GB) PLAN ULTIMATE 2018")
plt.xlabel("Mes(Ene-Dic, 01-12)")
plt.ylabel("Consumo en GB")
plt.show()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana inmediatamente anterior calculados, el rango de Gb en el que se encuentra el mayor número de operaciones y los valores atípicos para el plan ULTIMATE.

# In[58]:


users_p_plan_add = users_activity.pivot_table(index=['plan'],
                            values=['min_call_add','messages_add','gb_add','additional_payment'],
                            aggfunc={'min_call_add':['sum'],'messages_add':['sum'],'gb_add':['sum'],'additional_payment':['sum']}
                           ).fillna(0)
users_p_plan_add


# Se observa que el exceso del servicio incluido por internet para el plan SURF genera un importante nivel de ingresos en comparación con el resto de los servicios incluido el plan ULTIMATE.

# ## Ingreso

# In[59]:


users_p_plan_add = users_activity.pivot_table(index=['plan'],
                            values=['min_call_add','messages_add','gb_add','additional_payment'],
                            aggfunc={'min_call_add':['sum'],'messages_add':['sum'],'gb_add':['sum'],'additional_payment':['sum']}
                           ).fillna(0)
users_p_plan_add


# Con este resumen, aplicado anteriormente en el estudio de los servicios, observamos el nivel de ingresos por servicios adicionales de cada plan.

# In[60]:


users_p_plan = users_activity.pivot_table(index=['plan'],
                            values=['user_id','usd_monthly_pay','additional_payment','total_payment'],
                            aggfunc={'user_id':['count'],'usd_monthly_pay':['sum'],'additional_payment':['sum'],'total_payment':['sum']}
                           ).fillna(0)
users_p_plan


# Así también, se hace la comparación con los ingresos totales, incluyendo las tarifas fijas y el total de clientes por cada plan.
# Entonces podemos comprobar algo que planteé al inicio del proyecto (1.6), las tarifas por consumos adicionales tienen una gran diferencia con los precios base de los planes, lo que hace que los ingresos adicionales reflejen ingresos importantes. El plan ULTIMATE tiene márgenes de servicios que son difíciles de superar por lo que los usuarios prácticamente no hacen consumos adicionales sin embargo el plan SURF sí reporta estos casos, considerando el internet el de mayor uso.

# In[61]:


income_pln_mnt_pvt = users_activity.pivot_table(index='month',
                            columns='plan',
                            values=['usd_monthly_pay','additional_payment'],
                            aggfunc='sum'
                           )[['usd_monthly_pay','additional_payment']].fillna(0)
income_pln_mnt_pvt


# In[62]:


income_pln_mnt_pvt.plot(grid=True, figsize=(10,6) ,kind='bar',xlabel='Mes(Ene-Dic, 01-12)',ylabel='USD',title='Nivel de ingresos tarifarios y adicionales por plan 2018')
plt.legend(['Tarifa SURF','Tarifa ULTIMATE','Serv. Adic. SURF','Serv. Adic. ULTIMATE'])
plt.show()


# Este gráfico describe lo anteriormente analizado, considerando la cantidad de ingresos obtenidos en el siguiente orden: 1. Servicios adicionales Surf, 2. Tarifa ULTIMATE, 3. Tarifa SURF, 4. Servicios adicionales ULTIMATE.

# In[63]:


income_pln_mnt_pvt.boxplot(figsize=[11,6])
plt.title("Distribución de Nivel de ingresos tarifarios y adicionales por plan")
plt.show()


# El presente gráfico nos permite observar los resultados equivalentes en el gráfico anterior de forma anual y cómo se distribuyen los valores en cada caso (correspondientes a cada barra por color).

# In[64]:


income_pln_mnt_pvt.describe()


# Se presenta el diagrama de caja haciendo coincidir las medianas de cada mes con los datos de mediana posteriormente calculados, el rango de Gb en el que se encuentra el mayor número de operaciones y los valores atípicos para ambos planes y en las tarifas por base y adicionales.

# In[65]:


income_totpay_pvt = users_activity.pivot_table(index=['num_ind'],
                            columns=['plan'],
                            values=['total_payment'],
                            aggfunc={'total_payment':'sum'}
                           )['total_payment'].fillna(0)
income_totpay_pvt


# In[66]:


income_totpay = users_activity.groupby(["num_ind","plan","month"]).agg({"total_payment":"sum"}).reset_index()
income_totpay
plt.figure(figsize=(10, 5))
for plan in income_totpay["plan"].unique():
    inc_month = income_totpay[income_totpay["plan"] == plan]
    
    if plan == "surf":
        sns.histplot(inc_month["total_payment"],bins=7,kde=True, alpha=.2,label="surf")
        
    elif plan == "ultimate":
        sns.histplot(inc_month["total_payment"],bins=7,kde=True,color="orange", label="ultimate")

plt.title("Distribución de total de ingresos mensuales por plan")
plt.xlabel("USD")
plt.ylabel("No. de Usuarios")
plt.legend(title="Plans")

plt.show()


# Comparamos gráficamente ambos planes en cuanto a la frecuencia de casos y el nivel de ingresos obtenidos por ellos. Consideremos que ambos casos tienen como valor mínimo su tarifa base del plan (20 y 70 USD), por lo que las líneas de densidad en el gráfico no comienzan desde cero.

# In[67]:


users_p_plan = users_activity.pivot_table(index=['plan'],
                            values=['user_id','usd_monthly_pay','additional_payment','total_payment'],
                            aggfunc={'user_id':['count'],'usd_monthly_pay':['sum'],'additional_payment':['sum'],'total_payment':['sum']}
                           ).fillna(0)
users_p_plan


# Debemos tomar en cuenta los volúmenes de usuarios por plan, siendo 68% SURF y 32% ULTIMATE. Esto es muy importante porque es prácticamente el doble de clientes para SURF. En ese sentido los ingresos tarifarios base respecto al total de ingresos equivale a 21%  y 34% respectivamente lo que podría hacer pensar que se pudiera ofrecer a los clientes una conversión al plan ULTIMATE, sin embargo, en lo referente a ingresos por servicios adicionales los porcentajes respecto al total de ingresos es de 44% y 1% en el mismo orden, siendo un mejor margen de utilidad para la compañía. Por lo mismo, se deduce que el plan SURF es el más rentable para la compañía.
# 

# <div class="alert alert-block alert-success">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
#  Muy buena prática la de usar distintos tipos de gráficas identificar algunos hallazgos y llegar a conclusiones. En este caso las gráficas de box-plots nos ayudan a identificar outiers que pueden sesgar nuestros resultados, especificamente las pruebas de hipótesis. Es por ello que con estás gráficas puedes complementar el análisis eliminando los valores atipicos. 
# </div>

# ## Prueba las hipótesis estadísticas

# H0= Existe igualdad en el nivel de ingresos promedio obtenidos por plan SURF y plan ULTIMATE

# H1= El nivel de ingresos promedio obtenidos por plan SURF y plan ULTIMATE es diferente.

# El valor de Alfa será de 0.05

# In[68]:


# Prueba las hipótesis
income_surf = users_activity.query("plan == 'surf'")["total_payment"]
income_ultimate = users_activity.query("plan == 'ultimate'")["total_payment"]
alpha = 0.05
h0 = st.ttest_ind(income_surf, income_ultimate,equal_var = False)
print('valor p :', h0.pvalue)
if h0.pvalue < alpha:
    print("Rechazamos la hipótesis nula, existe una diferencia significativa entre el nivel de ingresos promedio SURF y ULTIMATE")
else:
    print("No podemos rechazar la hipótesis nula, la diferencia entre los niveles de ingresos promedio no es significativa")


# 
# <div class="alert alert-block alert-danger">
# <b>Comentario Revisor</b> <a class="tocSkip"></a>
# 
# Te recomiendo que dentro de la función de stats.ttest_ind adiciones el elemento "equal_var = False" dado que para estos datos no podemos asegurar que las varianzas son iguales entre planes.
# </div>

# <div class="alert alert-block alert-info">
#     
# Tonatiuh,
# 
# Gracias, estudiaré más ese punto para tenerlo bien en cuenta y emplearlo en los casos nocesarios.

# Hipótesis. El ingreso promedio de los usuarios del área NY-NJ es diferente al de los usuarios de otras regiones.

# H0= El ingreso promedio de los usuarios del área NY-NJ es diferente al de los usuarios de otras regiones.

# H1= El ingreso promedio de los usuarios del área NY-NJ no es diferente al de los usuarios de otras regiones.

# El valor de Alfa será de 0.05

# In[69]:


# Prueba las hipótesis
income_ny_nj_pa = users_activity.query('state == "NY-NJ-PA MSA"')['total_payment']
income_other = users_activity.query('state != "NY-NJ-PA MSA"')['total_payment']
alpha = 0.05
h0_state = st.ttest_ind(income_ny_nj_pa,income_other,equal_var = False)
print('valor p :', h0_state.pvalue)
if h0_state.pvalue < alpha:
    print('Rechazamos la hipótesis nula. Existe una diferencia significativa entre los ingresos promedio del área de NY-NY-PA en relación con las otras áreas')
else:
    print('No podemos rechazar la hipótesis nula. No existe una diferencia significativa de los ingresos promedio del area de NY-NY-PA en relación con las otras áreas')


# 
# <div class="alert alert-block alert-danger">
# <b>Comentario Revisor</b> <a class="tocSkip"></a>
# 
# Te recomiendo que dentro de la función de stats.ttest_ind adiciones el elemento "equal_var = False" dado que para estos datos no podemos asegurar que las varianzas son iguales entre planes.
# </div>

# <div class="alert alert-block alert-info">
#     
# Tonatiuh,
# 
# Gracias, estudiaré más ese punto para tenerlo bien en cuenta y emplearlo en los casos nocesarios.

# <div class="alert alert-block alert-success">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# Gran trabajo desarrollando las pruebas de hipótesis. Solamente te recomendaría que para robustecer el análisis desarrolles una prueba de levene que te ayude a probar el supuesto de las varianzas iguales.

# ## Conclusión general
# 
# En conclusión y posiblemente retomando algunos comentarios antes realizados:
# 
# En primera instancia las tarifas de servicios incluidos y las tarifas de servicios adicionales discrepan de manera importante y esto da origen al alto impacto en los ingresos adicionales. En ese sentido podría hacerse una valoración de los precios para ajustarlos en caso de haber ese margen de acción, ya que los servicios incluidos valuados al precio de servicios adicionales sería 166 USD (7 veces más que la tarifa ofertada) para SURF y 250 USD (2 veces más que la tarifa ofertada) para el plan ULTIMATE. 
# 
# En caso de determinar que no es posible hacer una nueva valuación y asignación de precios, cabría la posibilidad de hacer un plan intermedio.
# 
# 
# A pesar de que el actual esquema tarifario favorece a la empresa, y que la información sensible no está fácilmente al alcance del público en general, desde evaluar la tarifa base y los costos adicionales (información que sí se da a conocer al usuario), el mismo usuario podría notar la gran diferencia y elegir ULTIMATE, pero también podría haber una inconformidad y el cliente podría buscar alguna otra opción en el mercado, lo cual implicaría pérdida de clientes para la compañía. Por lo mismo, las tarifas deben tener cierto balance y representar oportunidades para los diferentes segmentos de clientes con los que se cuenta, así se dará una segregación mejor establecida que deje conformes a los clientes.
# 
# Es importante saber que el plan SURF tiene la intención de apegarse al común del público sin embargo el comportamiento es agresivo en cuanto a sus tarifas.
# 

# <div class="alert alert-block alert-warning">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# Oscar, en general creo que hiciste un muy buen trabajo con el proyecto, pudiste limpiar y trabajar las bases de datos de beuna manera, así como juntar la información. Además, considero que el análisis con las gráficas y con las pruebas de hipótesis es muy acertado. No obstante, recuerda que siempre podemos mejorar y te menciono algunos puntos que debes considerar:
# 
# 
#     
#     
# *  verificar que redondeamos las variables antes de hacer la agrupación por usuario
#     
# *  verificar las prueba de hipótesis
# </div>

# <div class="alert alert-block alert-info">
#     
# Tonatiuh,
# 
# Respecto a tu observación:
#     
# *  verificar que redondeamos las variables antes de hacer la agrupación por usuario
#     
# Tengo entendido que el redondeo de minutos por llamada era por registro de llamada ( hecho desde el punto 1.8.2), sin embargo el redondeo de Gb (el cual sí hice, sólo espero tus comentarios en el punto 1.12), contempla que el redondeo se haga justo al totalizar por usuario y mes.
#     
# 

# <div class="alert alert-block alert-success">
# <b>Comentario revisor</b> <a class="tocSkip"></a>
# 
# Gran trabajo con los ajustes, Oscar! El redondeo que haces es perfecto y ajustaste correctamente las pruebas de hipótesis. SIgue con el excelente trabajo!
