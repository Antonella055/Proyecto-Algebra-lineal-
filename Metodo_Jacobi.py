import random
import re

class Jacobi:
    def __init__(self):
        pass

    #Solicita el tamaño de la matriz al usuario
    def getSize(self):
        n = input("\n¿Cuántas ecuaciones tiene el problema? (3/4/5): ")
        while n != "3" and n != "4" and n != "5":
            n = input("\n¡ERROR! Deben ser 3, 4 o 5 ecuaciones. ¿Cuántas ecuaciones tiene el problema? (3/4/5): ")
        return int(n)

    #Evalúa el formato ingresado de los valores de la matriz 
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

    #Imprime un ejemplo de ingreso de valores
    def createExample(self, n):
        if n == 3:
            example = "AX1 + BX2 + CX3 = 0;"
        elif n == 4:
            example = "AX1 + BX2 + CX3 + DX4 = 0;"
        elif n == 5:
            example = "AX1 + BX2 + CX3 + DX4 + EX5 = 0;"
        return example

    #Solicita los valores para armar la matriz
    def getData(self, n):
        aux = n
        equations = []
        numEcu = 1
        example = self.createExample(n)
        while aux != 0:
            equation = input(f"Ingrese los coeficientes de la ecuación {numEcu} en el orden {example}: ")
            while not self.evaluateFormat(equation, n):
                equation = input(f"ERROR, recuerde ingresar los numeros seguidos de un espacio y terminar con un punto y coma (;)\nIngrese los coeficientes de la ecuación {numEcu} en el orden {example}: ")
            equations.append(equation)
            numEcu += 1
            aux -= 1
        return equations

    #A partir de el string generado en getData() se crea la matriz A
    def createMatrix(self, equations):
        matrix = []
        for equation in equations:
            coefficient = equation.rstrip(";").split()
            row = [int(numero) for numero in coefficient]
            matrix.append(row)
        return matrix

    #Imprime la matriz que recibe por parámetro
    def printMatrix(self, matrix):
        for row in matrix:
            print(" ".join(map(str, row)))
    
    #Genera números aleatorios
    def randomNum(self):
        return random.randint(-9, 9)
    
    #Crea una matriz con números aleatorios
    def createRandomMatrix(self, n):
        if n == 5:
            A = [[random.randint(-9, 9) for _ in range(n)] for _ in range(n)]  # Genera una matriz aleatoria de tamaño nxn

            for i in range(n):
                sum_abs = sum(abs(A[i][j]) for j in range(n) if j != i)  # Suma los valores absolutos de los elementos de la fila excepto el diagonal
                A[i][i] = sum_abs + random.randint(1, 10)  # Asigna un valor en la diagonal que garantiza la propiedad de ser estrictamente diagonalmente dominante

            return A
        else:
            matrix = []
            for i in range(n):
                row = [self.randomNum() for i in range(n)]
                matrix.append(row)
            return matrix

    #Retorna True si la matriz es EDD
    def isEDD(self, matrix):
        n = len(matrix)
        for i in range(n):
            diagonal = abs(matrix[i][i])
            sumOutsideDiagonal = sum(abs(matrix[i][j]) for j in range(n) if j != i)
            if diagonal <= sumOutsideDiagonal:
                return False
        return True

    #Si la matriz no es EDD, intercambia filas hasta que lo sea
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
    
    #Solicita al usuario los valores para la matriz b (términos independientes)
    def getB(self, n):
        equation = []
        nums = input(f"Ingrese los terminos independientes en el orden: ")
        while not self.evaluateFormat(nums, n):
            nums = input(f"ERROR, recuerde ingresar los numeros seguidos de un espacio y terminar con un punto y coma (;)\nIngrese los terminos independientes en el orden: ")
        equation.append(nums)
        equation = self.createMatrix(equation)
        return equation[0]
    
    def getX0(self, n):
        x0 = []
        while len(x0) != n:
            x0.append(0)
        return x0
    
    #Realiza la sucesión de Jacobi
    def makejacobi(self, A, b, x0, max_iterations=100, tolerance=1e-6):
        n = len(A)
        x = list(x0)
    
        for iteration in range(max_iterations):
            x_prev = x[:]
        
            for i in range(n):
                sigma = 0.0
            
                for j in range(n):
                    if j != i:
                        sigma += A[i][j] * x_prev[j]
            
                x[i] = (b[i] - sigma) / A[i][i]
        
            diff_norm = sum((x[i] - x_prev[i]) ** 2 for i in range(n)) ** 0.5

            print(f"Iteracion {iteration + 1}:")
            print(f"x{iteration + 1} = ----------->", x)
            print(f"x{iteration} previa usada= ", x_prev)
            print("Tolerancia Actual =", diff_norm)
            print("----------------------------------------------------------------------------------")

            if diff_norm < tolerance:
                break
    
        return x
    
    #Imrpime la matriz A
    def printMatrixA(self, matrix):
        print("\nA =     ")
        self.printMatrix(matrix)

    #Imrpime la matriz B
    def printMatrixB(self, matrixB):
        print("\nb =     ")
        for value in matrixB:
            print("[   "+ str(value) +  "   ]")
    
    #Crea la matriz D
    def createMatrixD(self, matrix):
        n_rows = len(matrix)
        n_columns = len(matrix[0]) if matrix else 0
        min_dimension = min(n_rows, n_columns)
        matrixD = []
        for i in range(min_dimension):
            fila_diagonal = [0] * i + [matrix[i][i]] + [0] * (min_dimension - i - 1)
            matrixD.append(fila_diagonal)
        return matrixD
    
    #Imrpime la matriz D
    def printMatrixD(self, matrix):
        matrixD = self.createMatrixD(matrix)
        print("\nD =     ")
        self.printMatrix(matrixD)

    #Crea la matriz R
    def createMatrixR(self, matrix):
        matrixR = []
        for i in range(len(matrix)):
            fila = []
            for j in range(len(matrix[i])):
                if i == j:
                    fila.append(0)
                else:
                    fila.append(matrix[i][j])
            matrixR.append(fila)
        return matrixR
    
    #Imrpime la matriz R
    def printMatrixR(self, matrix):
        matrixR = self.createMatrixR(matrix)
        print("\nR =     ")
        self.printMatrix(matrixR)