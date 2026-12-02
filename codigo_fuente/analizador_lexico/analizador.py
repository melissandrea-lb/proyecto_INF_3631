from .tokens import (
    DECLARAR, FUNCION, RETORNAR, IMPRIMIR,
    MIENTRAS, PARA, EN, RANGO, SI, SINO,
    COMA, PUNTO_Y_COMA, ASIGNACION,
    PARENTESIS_APERTURA, PARENTESIS_CIERRE,
    LLAVE_APERTURA, LLAVE_CIERRE,
    SUMA, RESTA, MULTIPLICACION, DIVISION,
    MENOR_QUE, MAYOR_QUE, MENOR_IGUAL,
    MAYOR_IGUAL, IGUALDAD, DIFERENTE,
    CADENA, IDENTIFICADOR, NUMERO
)


# FUNCIONES DE RECONOCIMIENTO


def es_letra(c):
    return ('a' <= c <= 'z') or ('A' <= c <= 'Z')


def es_digito(c):
    return '0' <= c <= '9'


def es_caracter_identificador(c):
    return es_letra(c) or es_digito(c) or c == '_'


def es_cadena_valida(cadena):

    if len(cadena) == 0:
        return False

    if cadena[0] == ' ' or cadena[-1] == ' ':
        return False

    anterior = ''

    for c in cadena:

        if not es_letra(c) and c != ' ':
            return False

        if c == ' ' and anterior == ' ':
            return False

        anterior = c

    return True


# ANALIZADOR LEXICO


def lexico(codigo, conservar_lexemas=False):

    estado = 0
    tokens = []
    palabra = ''
    tipo = 0
    i = 0
    n = len(codigo)

    while i < n or estado != 0:

        if i < n:
            c = codigo[i]
        else:
            c = ''

        # ESTADO 0: ESTADO INICIAL

        if estado == 0:

            if c.isspace():
                i = i + 1
                continue

            elif es_letra(c):
                estado = 1
                palabra = c
                i = i + 1
                continue

            elif es_digito(c):
                estado = 2
                palabra = c
                i = i + 1
                continue

            elif c == '"':
                estado = 3
                palabra = c
                i = i + 1
                continue

            # OPERADORES DE DOS CARACTERES

            elif codigo[i:i+2] == '<=':
                tipo = MENOR_IGUAL
                palabra = '<='

            elif codigo[i:i+2] == '>=':
                tipo = MAYOR_IGUAL
                palabra = '>='

            elif codigo[i:i+2] == '==':
                tipo = IGUALDAD
                palabra = '=='

            elif codigo[i:i+2] == '!=':
                tipo = DIFERENTE
                palabra = '!='

            # OPERADORES DE COMPARACION

            elif c == '<':
                tipo = MENOR_QUE
                palabra = c

            elif c == '>':
                tipo = MAYOR_QUE
                palabra = c

            # OPERADOR DE ASIGNACION

            elif c == '=':
                tipo = ASIGNACION
                palabra = c

            # OPERADORES ARITMETICOS

            elif c == '+':
                tipo = SUMA
                palabra = c

            elif c == '-':
                tipo = RESTA
                palabra = c

            elif c == '*':
                tipo = MULTIPLICACION
                palabra = c

            elif c == '/':
                tipo = DIVISION
                palabra = c

            # SEPARADORES

            elif c == ',':
                tipo = COMA
                palabra = c

            elif c == ';':
                tipo = PUNTO_Y_COMA
                palabra = c

            # DELIMITADORES

            elif c == '(':
                tipo = PARENTESIS_APERTURA
                palabra = c

            elif c == ')':
                tipo = PARENTESIS_CIERRE
                palabra = c

            elif c == '{':
                tipo = LLAVE_APERTURA
                palabra = c

            elif c == '}':
                tipo = LLAVE_CIERRE
                palabra = c

            else:
                raise ValueError(
                    'ERROR LEXICO: SIMBOLO NO RECONOCIDO '
                    + c
                )

            i = i + len(palabra)
            estado = 4
            continue

        # ESTADO 1: PALABRAS E IDENTIFICADORES

        elif estado == 1:

            if i < n and es_caracter_identificador(c):

                palabra = palabra + c
                i = i + 1
                continue

            else:

                if palabra == 'let':
                    tipo = DECLARAR

                elif palabra == 'func':
                    tipo = FUNCION

                elif palabra == 'return':
                    tipo = RETORNAR

                elif palabra == 'print':
                    tipo = IMPRIMIR

                elif palabra == 'while':
                    tipo = MIENTRAS

                elif palabra == 'for':
                    tipo = PARA

                elif palabra == 'in':
                    tipo = EN

                elif palabra == 'range':
                    tipo = RANGO

                elif palabra == 'if':
                    tipo = SI

                elif palabra == 'else':
                    tipo = SINO

                else:
                    tipo = IDENTIFICADOR

                estado = 4
                continue

        # ESTADO 2: NUMEROS ENTEROS

        elif estado == 2:

            if i < n and es_digito(c):

                palabra = palabra + c
                i = i + 1
                continue

            elif i < n and (es_letra(c) or c == '_'):

                raise ValueError(
                    'ERROR LEXICO: IDENTIFICADOR NO PUEDE '
                    'COMENZAR CON UN NUMERO'
                )

            elif c == '.':

                raise ValueError(
                    'ERROR LEXICO: NO SE PERMITEN '
                    'NUMEROS DECIMALES'
                )

            else:

                tipo = NUMERO
                estado = 4
                continue

        # ESTADO 3: CADENAS

        elif estado == 3:

            if i >= n:

                raise ValueError(
                    'ERROR LEXICO: CADENA SIN CERRAR'
                )

            elif c == '"':

                if not es_cadena_valida(palabra[1:]):

                    raise ValueError(
                        'ERROR LEXICO: CADENA NO VALIDA'
                    )

                palabra = palabra + c
                tipo = CADENA
                i = i + 1
                estado = 4
                continue

            else:

                palabra = palabra + c
                i = i + 1
                continue

        # ESTADO 4: ALMACENAR TOKEN

        elif estado == 4:

            if conservar_lexemas:
                tokens.append((tipo, palabra))

            else:
                tokens.append(tipo)

            palabra = ''
            tipo = 0
            estado = 0
            continue

    return tokens