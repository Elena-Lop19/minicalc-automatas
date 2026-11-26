# Estado inicial y estado sumidero
ESTADO_INICIAL = "q0"
ESTADO_ERROR = "qERROR"

# Estados de aceptación y sus tokens asociados
ESTADOS_ACEPTACION = {
    "qID": "ID",
    "qP": "ID",
    "qPRINT": "KW_PRINT",
    "qNUM": "NUM",
    "qASSIGN": "OP_ASSIGN",
    "qADD": "OP_ADD",
    "qSUB": "OP_SUB",
    "qMUL": "OP_MUL",
    "qDIV": "OP_DIV",
    "qLPAREN": "PUNCT_LPAREN",
    "qRPAREN": "PUNCT_RPAREN",
    "qSEMI": "PUNCT_SEMI",
}

# Conjunto de todos los estados del AFD
ESTADOS = {
    ESTADO_INICIAL,
    ESTADO_ERROR,
    "qPR",
    "qPRI",
    "qPRIN",
    *ESTADOS_ACEPTACION.keys()
}

#Construccion de la Tabla de transiciones
# Alfabeto utilizado para reconocer tokens
LETRAS = "abcdefghijklmnopqrstuvwxyz"
DIGITOS = "0123456789"
SIMBOLOS = "=+-*/();"

ALFABETO = set(LETRAS + DIGITOS + SIMBOLOS)

# Inicializar todas las transiciones hacia el estado sumidero
TRANSICIONES = {
    estado: {
        simbolo: ESTADO_ERROR
        for simbolo in ALFABETO
    }
    for estado in ESTADOS
}

# Transiciones para identificadores
for letra in LETRAS:
    TRANSICIONES["q0"][letra] = "qID"

# Transiciones para la palabra reservada print
TRANSICIONES["q0"]["p"] = "qP"
TRANSICIONES["qP"]["r"] = "qPR"
TRANSICIONES["qPR"]["i"] = "qPRI"
TRANSICIONES["qPRI"]["n"] = "qPRIN"
TRANSICIONES["qPRIN"]["t"] = "qPRINT"

# Transiciones para números enteros
for digito in DIGITOS:
    TRANSICIONES["q0"][digito] = "qNUM"
    TRANSICIONES["qNUM"][digito] = "qNUM"

# Transiciones para operadores y delimitadores
TRANSICIONES["q0"].update({
    "=": "qASSIGN",
    "+": "qADD",
    "-": "qSUB",
    "*": "qMUL",
    "/": "qDIV",
    "(": "qLPAREN",
    ")": "qRPAREN",
    ";": "qSEMI",
})


# Función de transición del AFD
def delta(estado, simbolo):
    return TRANSICIONES[estado].get(simbolo, ESTADO_ERROR)


# Obtener el token asociado a un estado de aceptación
def obtener_token(estado):
    return ESTADOS_ACEPTACION.get(estado)


# Determinar si un estado es de aceptación
def es_final(estado):
    return estado in ESTADOS_ACEPTACION

