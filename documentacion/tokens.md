# Tokens del lenguaje Scope

## Palabras reservadas

| Lexema | Token    | Codigo |
|--------|----------|--------|
| let    | DECLARAR | 10     |
| func   | FUNCION  | 20     |
| return | RETORNAR | 21     |
| print  | IMPRIMIR | 30     |
| while  | MIENTRAS | 200    |
| for    | PARA     | 210    |
| in     | EN       | 211    |
| range  | RANGO    | 212    |
| if     | SI       | 220    |
| else   | SINO     | 230    |

## Separadores

| Lexema | Token        | Codigo |
|--------|--------------|--------|
| ,      | COMA         | 50     |
| ;      | PUNTO_Y_COMA | 60     |

## Delimitadores

| Lexema | Token               | Codigo |
|--------|---------------------|--------|
| (      | PARENTESIS_APERTURA | 80     |
| )      | PARENTESIS_CIERRE   | 85     |
| {      | LLAVE_APERTURA      | 90     |
| }      | LLAVE_CIERRE        | 95     |

## Operador de asignacion

| Lexema | Token      | Codigo |
|--------|------------|--------|
| =      | ASIGNACION | 65     |

## Operadores aritmeticos

| Lexema | Token          | Codigo |
|--------|----------------|--------|
| +      | SUMA           | 100    |
| -      | RESTA          | 105    |
| *      | MULTIPLICACION | 110    |
| /      | DIVISION       | 115    |

## Operadores de comparacion

| Lexema | Token       | Codigo |
|--------|-------------|--------|
| <      | MENOR_QUE   | 120    |
| >      | MAYOR_QUE   | 125    |
| <=     | MENOR_IGUAL | 130    |
| >=     | MAYOR_IGUAL | 135    |
| ==     | IGUALDAD    | 140    |
| !=     | DIFERENTE   | 145    |

## Identificadores y literales

| Ejemplo      | Token         | Codigo |
|--------------|---------------|--------|
| "Hola mundo" | CADENA        | 500    |
| variable_1   | IDENTIFICADOR | 1000   |
| 123          | NUMERO        | 2000   |

## Reglas lexicas

- Una letra pertenece al intervalo de a-z o A-Z.
- Un digito pertenece al intervalo de 0-9.
- Un identificador comienza con una letra.
- Un identificador puede continuar con letras, digitos o guiones bajos.
- Un numero esta compuesto por uno o mas digitos.
- Una cadena contiene palabras separadas por un espacio y delimitadas por comillas dobles.
- Las palabras reservadas distinguen mayusculas y minusculas.
- Los espacios en blanco se ignoran fuera de las cadenas.
- Los caracteres no reconocidos generan un error lexico.