#==================================================
# WORDS | Creacion de las palabras
#==================================================
import random
import string

from config.config import load_config


# == Crea una Generacion de Palabras ==
def list_creator(parents) -> str:
    '''
    Entra los padres de una generacion, tras traspasar los genes y mutarlos,
        devuelve una generacion nueva la cual depende totalmente de esta entrada.
        Si no hay padres se crea de manera aleatoria la nueva generacion
    ---
    Entrada → Lista de los "padres"
        (Si esta vacia, crea la salida sin depender de los padres)
    Salida → Lista de la nueva poblacion, "hijos"
    '''
    config = load_config()

    WORDS_FOR_GEN = config.get("WORDS_FOR_GEN", 100)
    poblation = []
    
    if not parents:
        for _ in range(WORDS_FOR_GEN):
            poblation.append(word_creator())
    else:
        poblation = word_genetic(parents)

    return poblation

# == Crea una Palabra ==
def word_creator() -> str:
    '''
    Se llama a esta funcion y devuelve una unica cadena de texto la cual
        es elegida aleatoriamente a traves de la posibilidades de caracteres permitidos
    ---
    Salida → Cadena de texto aleatoria entre las palabras permitidas
    '''
    config = load_config()

    LENGTH_WORD = config.get("LENGTH_WORD", 20)
    possibilities = words_possibilities()
    word = ""

    for _ in range(LENGTH_WORD):
        palabra = random.choice(possibilities)
        word += palabra

    return word

# == Recolecta las Posibles Letras ==
def words_possibilities() -> str:
    '''
    
    '''
    config = load_config()
    possibilities = ""

    # Solo se pillan las q estan seleccionadas en config
    if config["MINUS"]:
        possibilities += string.ascii_lowercase
    if config["MAYUS"]:
        possibilities += string.ascii_uppercase
    if config["SPACE"]:
        possibilities += " "
    if config["NUM"]:
        possibilities += string.digits
    if config["SIMBOL"]:
        possibilities += string.punctuation

    return possibilities

# Crea los hijos basados en los padres
def word_genetic(parents):
    config = load_config()
    children = []
    # Duplicamos siempre los tres mejores para q no perdamos avances
    children.extend(parents[:3]) 
    parent_slices = get_slices(parents)

    for _ in range(config["WORDS_FOR_GEN"] - 3):
        half1 = random.choice(parent_slices)
        half2 = random.choice(parent_slices)
        word = half1 + half2

        word = mutation(word)

        children.append(word)

    return children

# Trocea los padres para elegir aleatoriamente
def get_slices(parents):
    config = load_config()
    parent_slices = []
    half = config["LENGTH_WORD"] // 2

    for i in parents:
        parent_slices.append(i[:half])
        parent_slices.append(i[half:])

    return parent_slices

def mutation(word):
    config = load_config()
    possibilities = words_possibilities()

    if random.random() <= config["MUTATION_PORCENTAGE"]:
        position = random.randint(0, 19)
        new_letter = random.choice(possibilities)
        
        word_list = list(word)
        word_list[position] = new_letter        
        word = "".join(word_list)

    return word