import streamlit as st
import requests
from bs4 import BeautifulSoup
import nltk

nltk.download('punkt')
nltk.download('punkt_tab') 


st.title('Consumir sitio web y contar palabras')
valorTexto = st.text_input("Ingrese URL a consumir", "")
todasLasPalabrasJuntas = ""

try:

    url =  valorTexto #"https://talentotech2.com.co/"

    response = requests.get(url)
    response.raise_for_status()  # Lanza un error para códigos de estado HTTP incorrectos
    soup = BeautifulSoup(response.text, 'html.parser')

    #print(soup)


    #  Encontrar todos los elementos <p> (parrafos de html)
    # El método find_all() es el más común para buscar todas las ocurrencias de una etiqueta.
    parrafos = soup.find_all('p')

    #print(parrafos)

    # Extraer el texto de cada elemento <p> y devolverlo en una lista
    parrafos_texto = [parrafo.get_text() for parrafo in parrafos]

    #print(parrafos_texto)
    separador = " "
    todasLasPalabrasJuntas = separador.join(parrafos_texto)

    print(todasLasPalabrasJuntas)
    

    todasLasPalabrasJuntasTokenizadas = nltk.word_tokenize(todasLasPalabrasJuntas, language = 'spanish')
    print(todasLasPalabrasJuntasTokenizadas)

    print(f'Cantidad de palabras tokenizadas extraidas de todos los parafos del sitio web de talento tech2: {len(todasLasPalabrasJuntasTokenizadas)}')

except:
    print("ocurrió algo inesperado durante la ejecución")




if st.button('Consumir Sitio Web'):
        #st.success(f'El resultado de la suma es: **{suma}**')
        st.write(f'Consumiendo el sitio web: ... {valorTexto}')
        st.write("---")
        st.write("---")
        st.write(f'Todas las palabras recuperadas juntas: ... {todasLasPalabrasJuntas}')