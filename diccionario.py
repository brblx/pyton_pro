meme_dict = {
    "CRINGE": "Algo excepcionalmente raro o embarazoso",
    "LOL": "Una respuesta común a algo gracioso",
    "CREEPY": "Algo o alguien aterrador o siniestro",
    "OMG": "Una respuesta que expresa sorpresa o impacto",
    "AGGRO": "Es que alguien se ponga furioso o agresivo"
}

# El bucle for permite preguntar 5 veces
for i in range(5):
    # Eliminamos el ":" extra que había al final de esta línea
    word = input("Escribe una palabra que no entiendas (¡con mayúsculas!): ")

    if word in meme_dict.keys():
        print("Esa palabra significa:", meme_dict[word])
    else:
        print("Esa palabra no se encuentra en el diccionario 😔")
