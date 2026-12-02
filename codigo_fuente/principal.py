from pathlib import Path
from .analizador_lexico.analizador import lexico


def principal():

    ruta = Path(__file__).resolve().parent.parent
    archivo = ruta / 'ejemplos' / 'programa.txt'

    try:

        codigo = archivo.read_text(encoding='utf-8')

        print('\nCODIGO FUENTE:\n')
        print(codigo)

        tokens = lexico(codigo)

        print('\nTOKENS RECONOCIDOS:\n')
        print(tokens)

        print('\nCANTIDAD DE TOKENS:', len(tokens))

        print('\nANALISIS LEXICO CORRECTO')

    except ValueError as error:

        print(error)

    except OSError as error:

        print('ERROR AL LEER EL ARCHIVO:', error)


if __name__ == '__main__':
    principal()