def infijo_a_postfijo(expresion):
    precedencia = {"+": 1, "-": 1, "*": 2, "/": 2, "^": 3}
    asociatividad_derecha = {"^"}

    pila = []
    salida = []

    tokens = expresion.replace(" ", "")

    for token in tokens:
        if token.isalnum():
            salida.append(token)

        elif token == "(":
            pila.append(token)

        elif token == ")":
            while pila and pila[-1] != "(":
                salida.append(pila.pop())

            if not pila:
                raise ValueError("Paréntesis desbalanceados")

            pila.pop()

        elif token in precedencia:
            while (
                pila
                and pila[-1] != "("
                and (
                    precedencia[pila[-1]] > precedencia[token]
                    or (
                        precedencia[pila[-1]] == precedencia[token]
                        and token not in asociatividad_derecha
                    )
                )
            ):
                salida.append(pila.pop())

            pila.append(token)

        else:
            raise ValueError("Carácter no válido: " + token)

    while pila:
        if pila[-1] == "(":
            raise ValueError("Paréntesis desbalanceados")

        salida.append(pila.pop())

    return "".join(salida)


def generar_cuartetos(postfijo):
    pila = []
    cuartetos = []
    operadores = {"+", "-", "*", "/", "^"}
    contador = 1

    for token in postfijo:
        if token not in operadores:
            pila.append(token)

        else:
            if len(pila) < 2:
                raise ValueError("Expresión postfija inválida")

            arg2 = pila.pop()
            arg1 = pila.pop()

            temporal = "T" + str(contador)

            cuartetos.append([token, arg1, arg2, temporal])

            pila.append(temporal)
            contador += 1

    if len(pila) != 1:
        raise ValueError("Expresión postfija inválida")

    return cuartetos


# Programa principal
if __name__ == "__main__":

    ejemplo = "A + B * C ^ D - E"

    resultado = infijo_a_postfijo(ejemplo)

    print("EXPRESION INFIJA:")
    print(ejemplo)

    print("\nEXPRESION POSTFIJA:")
    print(resultado)

    cuartetos = generar_cuartetos(resultado)

    print("\nGENERACION DE CUARTETOS:")
    print("N° | Operador | Arg1 | Arg2 | Resultado")
    print("------------------------------------------")

    for i, c in enumerate(cuartetos, 1):
        print(f"{i:<2} | {c[0]:<8} | {c[1]:<4} | {c[2]:<4} | {c[3]}")

    print("\nCODIGO INTERMEDIO:")

    for c in cuartetos:
        print(f"{c[3]} = {c[1]} {c[0]} {c[2]}")
