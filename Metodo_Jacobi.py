import random
import re

class Jacobi:
    def __init__(self):
        pass

    # Evalúa el formato ingresado de los valores de la matriz 
    def evaluateFormat(self, equations, n):
        if not equations.endswith(";"):
            return False
        numeros = equations.rstrip(";").split()
        if len(numeros) != n:
            return False
        for numero in numeros:
            if not re.match(r'^-?\d+$', numero):
                return False
        return True

    # A partir de el string generado en getData() se crea la matriz A
    def createMatrix(self, equations):
        matrix = []
        for equation in equations:
            coefficient = equation.rstrip(";").split()
            row = [int(numero) for numero in coefficient]
            matrix.append(row)
        return matrix

    # Genera números aleatorios
    def randomNum(self):
        return random.randint(-9, 9)
    
    # Crea una matriz con números aleatorios
    def createRandomMatrix(self, n):
        if n == 5:
            A = [[random.randint(-9, 9) for _ in range(n)] for _ in range(n)]

            for i in range(n):
                sum_abs = sum(abs(A[i][j]) for j in range(n) if j != i)
                A[i][i] = sum_abs + random.randint(1, 10)

            return A
        else:
            matrix = []
            for i in range(n):
                row = [self.randomNum() for i in range(n)]
                matrix.append(row)
            return matrix

    # Retorna True si la matriz es EDD
    def isEDD(self, matrix):
        n = len(matrix)
        for i in range(n):
            diagonal = abs(matrix[i][i])
            sumOutsideDiagonal = sum(abs(matrix[i][j]) for j in range(n) if j != i)
            if diagonal <= sumOutsideDiagonal:
                return False
        return True

    # Si la matriz no es EDD, intercambia filas hasta que lo sea
    def changeRowsToEDD(self, matrix):
        if self.isEDD(matrix):
            return matrix
        n = len(matrix)
        for i in range(n):
            for j in range(i+1, n):
                newMatrix = matrix[:]
                newMatrix[i], newMatrix[j] = newMatrix[j], newMatrix[i]
                if self.isEDD(newMatrix):
                    return newMatrix
        return False
    
    def getX0(self, n):
        x0 = []
        while len(x0) != n:
            x0.append(0)
        return x0