import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import sys
import os
import random
import re

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from Metodo_Jacobi import Jacobi

class JacobiGUI:
    """
    Interfaz gráfica para el método de Jacobi
    Proporciona una interfaz visual para resolver sistemas de ecuaciones lineales
    utilizando el método iterativo de Jacobi con matrices diagonalmente dominantes
    """
    
    def __init__(self):
        """Inicializa la aplicación y configura la ventana principal"""
        self.root = tk.Tk()
        self.root.title("Método de Jacobi - Sistema de Ecuaciones")
        self.root.geometry("900x700")
        self.root.configure(bg='#f0f0f0')
        
        # Instanciar la clase Jacobi que contiene la lógica del método numérico
        self.jacobi = Jacobi()
        self.setup_gui()
        
    def setup_gui(self):
        """
        Configura todos los componentes de la interfaz gráfica
        Organiza los frames, widgets y establece el layout
        """
        # Frame principal que contiene todos los elementos
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Título de la aplicación
        title_label = ttk.Label(main_frame, text="METODO DE JACOBI", 
                               font=('Arial', 18, 'bold'), foreground='#2c3e50')
        title_label.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Frame de configuración para seleccionar tamaño y método de entrada
        config_frame = ttk.LabelFrame(main_frame, text="Configuración del Sistema", padding="10")
        config_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=10)
        
        # Selector para el número de ecuaciones (3, 4 o 5)
        ttk.Label(config_frame, text="Número de ecuaciones:").grid(row=0, column=0, padx=5, sticky=tk.W)
        self.size_var = tk.StringVar(value="3")
        size_combo = ttk.Combobox(config_frame, textvariable=self.size_var, 
                                 values=["3", "4", "5"], state="readonly", width=8)
        size_combo.grid(row=0, column=1, padx=5, sticky=tk.W)
        
        # Selector de método de entrada (Aleatorio o Manual)
        ttk.Label(config_frame, text="Método de entrada:").grid(row=0, column=2, padx=(20,5), sticky=tk.W)
        self.method_var = tk.StringVar(value="random")  # Aleatorio seleccionado por defecto
        
        # Botones de opción para seleccionar el método de entrada
        ttk.Radiobutton(config_frame, text="Aleatorio", 
                       variable=self.method_var, value="random").grid(row=0, column=3, padx=5, sticky=tk.W)
        ttk.Radiobutton(config_frame, text="Manual", 
                       variable=self.method_var, value="manual").grid(row=0, column=4, padx=5, sticky=tk.W)               
        
        # Botón para aplicar la configuración seleccionada
        ttk.Button(config_frame, text="Aplicar Configuración", 
                  command=self.setup_system).grid(row=0, column=5, padx=20, sticky=tk.W)
        
        # Frames que se mostrarán condicionalmente según el método seleccionado
        self.manual_frame = ttk.LabelFrame(main_frame, text="Ingreso de Coeficientes - Matriz A", padding="10")
        self.b_frame = ttk.LabelFrame(main_frame, text="Terminos Independientes - Vector b", padding="10")
        
        # Frame para botones de acción principales
        action_frame = ttk.Frame(main_frame)
        action_frame.grid(row=4, column=0, columnspan=3, pady=15)
        
        # Botón para ejecutar el método de Jacobi con la configuración actual
        ttk.Button(action_frame, text="Ejecutar Metodo de Jacobi", 
                  command=self.run_jacobi).grid(row=0, column=0, padx=10)
        
        # Botón para limpiar todos los campos y resultados
        ttk.Button(action_frame, text="Limpiar Todo", 
                  command=self.clear_all).grid(row=0, column=1, padx=10)

        # Área de resultados donde se muestra el proceso y solución
        results_frame = ttk.LabelFrame(main_frame, text="Proceso y Resultados", padding="10")
        results_frame.grid(row=5, column=0, columnspan=3, sticky=(tk.W, tk.E, tk.N, tk.S), pady=10)
        
        # Widget de texto con scroll para mostrar iteraciones y resultados
        self.results_text = scrolledtext.ScrolledText(results_frame, width=85, height=20, 
                                                     font=('Consolas', 10))
        self.results_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configuración de expansión para responsive design
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(5, weight=1)
        results_frame.columnconfigure(0, weight=1)
        results_frame.rowconfigure(0, weight=1)
        
        # Listas para almacenar referencias a los campos de entrada
        self.equation_entries = []  # Campos para coeficientes de la matriz A
        self.b_entries = []         # Campos para términos independientes b
        
        # Generar sistema aleatorio automáticamente al iniciar la aplicación
        self.setup_system()
        
    def setup_system(self):
        """
        Configura el sistema según la selección del usuario
        Muestra los campos de entrada apropiados según el método seleccionado
        """
        try:
            n = int(self.size_var.get())
            method = self.method_var.get()
            
            # Limpiar frames anteriores para evitar superposición
            self.manual_frame.grid_forget()
            self.b_frame.grid_forget()
            self.equation_entries.clear()
            self.b_entries.clear()
            
            # Mostrar interfaz según el método seleccionado
            if method == "manual":
                self.setup_manual_input(n)  # Mostrar campos para entrada manual
            else:
                self.generate_random_system(n)  # Generar sistema aleatorio
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al configurar el sistema: {str(e)}")
    
    def setup_manual_input(self, n):
        """
        Configura la interfaz para entrada manual de coeficientes
        Crea una matriz de campos de entrada n x n
        
        Args:
            n (int): Número de ecuaciones (tamaño del sistema)
        """
        # Mostrar frame para ingreso de coeficientes de la matriz A
        self.manual_frame.grid(row=2, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        # Encabezados de columnas (x1, x2, ..., xn)
        ttk.Label(self.manual_frame, text="Ecuación", font=('Arial', 9, 'bold')).grid(row=0, column=0, padx=5, pady=5)
        for j in range(n):
            ttk.Label(self.manual_frame, text=f"x{j+1}", font=('Arial', 9, 'bold')).grid(row=0, column=j+1, padx=3, pady=5)
        
        # Crear campos de entrada para cada coeficiente de la matriz
        for i in range(n):
            ttk.Label(self.manual_frame, text=f"{i+1}:").grid(row=i+1, column=0, padx=5, pady=2, sticky=tk.E)
            
            equation_entries = []
            for j in range(n):
                entry = ttk.Entry(self.manual_frame, width=8, justify='center')
                entry.grid(row=i+1, column=j+1, padx=3, pady=2)
                equation_entries.append(entry)
            self.equation_entries.append(equation_entries)
        
        # Frame para ingreso de términos independientes
        self.b_frame.grid(row=3, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=5)
        
        ttk.Label(self.b_frame, text="Terminos independientes b:", font=('Arial', 9, 'bold')).grid(row=0, column=0, padx=5, pady=5)
        
        # Crear campos de entrada para cada término independiente
        for i in range(n):
            ttk.Label(self.b_frame, text=f"b{i+1}:").grid(row=0, column=i*2+1, padx=(15,2), pady=5)
            entry = ttk.Entry(self.b_frame, width=8, justify='center')
            entry.grid(row=0, column=i*2+2, padx=2, pady=5)
            self.b_entries.append(entry)
    
    def generate_random_system(self, n):
        """
        Genera un sistema de ecuaciones aleatorio con matriz diagonalmente dominante
        y vector b aleatorio, mostrando los resultados en el área de texto
        
        Args:
            n (int): Número de ecuaciones (tamaño del sistema)
        """
        self.results_text.delete(1.0, tk.END)
        self.results_text.insert(tk.END, "Generando sistema aleatorio...\n")
        self.results_text.insert(tk.END, "=" * 60 + "\n\n")
        
        try:
            # Generar matriz garantizada como diagonalmente dominante
            matrix = self.create_guaranteed_edd_matrix(n)
            
            # Generar vector de términos independientes aleatorio
            b = [random.randint(-10, 10) for _ in range(n)]
            
            # Mostrar matriz generada en el área de resultados
            self.results_text.insert(tk.END, "Matriz A generada (EDD garantizada):\n")
            for row in matrix:
                self.results_text.insert(tk.END, "   " + "   ".join(f"{x:6d}" for x in row) + "\n")
            
            # Mostrar vector b generado
            self.results_text.insert(tk.END, f"\nVector b generado:\n   " + "   ".join(f"{x:6d}" for x in b) + "\n")
            
            # Almacenar el sistema generado para uso posterior
            self.current_matrix = matrix
            self.current_b = b
            
        except Exception as e:
            messagebox.showerror("Error", f"Error generando sistema: {str(e)}")
    
    def create_guaranteed_edd_matrix(self, n):
        """
        Crea una matriz estrictamente diagonalmente dominante (EDD)
        Garantiza la convergencia del método de Jacobi
        
        Args:
            n (int): Tamaño de la matriz (n x n)
            
        Returns:
            list: Matriz n x n estrictamente diagonalmente dominante
        """
        matrix = []
        for i in range(n):
            row = []
            # Generar elementos fuera de la diagonal
            for j in range(n):
                if i == j:
                    # Inicializar diagonal en 0 temporalmente
                    row.append(0)
                else:
                    # Elementos aleatorios entre -9 y 9
                    num = random.randint(-9, 9)
                    row.append(num)
            
            # Calcular suma de valores absolutos fuera de la diagonal
            sum_outside_diagonal = sum(abs(row[j]) for j in range(n) if j != i)
            
            # Establecer elemento diagonal mayor que la suma de los demás (condición EDD)
            diagonal_value = sum_outside_diagonal + random.randint(1, 10)
            row[i] = diagonal_value
            
            matrix.append(row)
        
        return matrix
    
    def get_manual_data(self):
        """
        Recupera y valida los datos ingresados manualmente por el usuario
        
        Returns:
            tuple: (equations, b_vector) - Lista de ecuaciones y vector b
            
        Raises:
            ValueError: Si hay campos vacíos o valores inválidos
        """
        n = int(self.size_var.get())
        equations = []
        b_vector = []
        
        # Obtener y validar coeficientes de las ecuaciones
        for i in range(n):
            equation_str = ""
            for j in range(n):
                value = self.equation_entries[i][j].get()
                if not value.strip():
                    raise ValueError(f"Falta coeficiente en fila {i+1}, columna {j+1}")
                if not re.match(r'^-?\d+$', value.strip()):
                    raise ValueError(f"Valor inválido en fila {i+1}, columna {j+1}: '{value}'")
                equation_str += value.strip() + " "
            equation_str += ";"
            equations.append(equation_str)
        
        # Obtener y validar términos independientes
        for i in range(n):
            value = self.b_entries[i].get()
            if not value.strip():
                raise ValueError(f"Falta término independiente b{i+1}")
            if not re.match(r'^-?\d+$', value.strip()):
                raise ValueError(f"Valor inválido en b{i+1}: '{value}'")
            b_vector.append(float(value))
        
        return equations, b_vector
    
    def run_jacobi(self):
        """
        Ejecuta el método de Jacobi con el sistema configurado
        Muestra el proceso iterativo y los resultados finales
        """
        try:
            n = int(self.size_var.get())
            method = self.method_var.get()
            
            # Limpiar y preparar área de resultados
            self.results_text.delete(1.0, tk.END)
            self.results_text.insert(tk.END, "Iniciando método de Jacobi...\n")
            self.results_text.insert(tk.END, "=" * 60 + "\n\n")
            
            # Obtener el sistema según el método seleccionado
            if method == "manual":
                equations, b_vector = self.get_manual_data()
                # Crear matriz y asegurar que sea diagonalmente dominante
                matrix = self.jacobi.createMatrix(equations)
                matrix = self.jacobi.changeRowsToEDD(matrix)
                if matrix is False:
                    messagebox.showerror("Error", "La matriz no es diagonalmente dominante y no se pudo reorganizar")
                    return
                b = b_vector
            else:
                # Usar sistema aleatorio pre-generado
                if not hasattr(self, 'current_matrix'):
                    messagebox.showwarning("Advertencia", "Primero genere un sistema aleatorio")
                    return
                matrix = self.current_matrix
                b = self.current_b
            
            # Mostrar el sistema de ecuaciones
            self.results_text.insert(tk.END, "SISTEMA DE ECUACIONES:\n\n")
            self.results_text.insert(tk.END, "Matriz A:\n")
            for row in matrix:
                self.results_text.insert(tk.END, "   " + "   ".join(f"{x:6d}" for x in row) + "\n")
            
            self.results_text.insert(tk.END, f"\nVector b:\n   " + "   ".join(f"{x:6d}" for x in b) + "\n")
            
            # Verificar y advertir si la matriz no es EDD
            if not self.jacobi.isEDD(matrix):
                self.results_text.insert(tk.END, "\nADVERTENCIA: La matriz no es estrictamente diagonalmente dominante\n")
            
            # Obtener vector inicial (ceros)
            x0 = self.jacobi.getX0(n)
            
            # Ejecutar método de Jacobi
            self.results_text.insert(tk.END, "\n" + "=" * 60 + "\n")
            self.results_text.insert(tk.END, "ITERACIONES:\n\n")
            solution = self.execute_jacobi(matrix, b, x0)
            
            # Mostrar solución final
            self.results_text.insert(tk.END, "\n" + "=" * 60 + "\n")
            self.results_text.insert(tk.END, "SOLUCION FINAL:\n\n")
            for i, val in enumerate(solution):
                self.results_text.insert(tk.END, f"   x{i+1} = {val:12.8f}\n")
                
        except Exception as e:
            messagebox.showerror("Error", f"Error al ejecutar Jacobi: {str(e)}")
    
    def execute_jacobi(self, A, b, x0, max_iterations=100, tolerance=1e-6):
        """
        Implementa el algoritmo iterativo de Jacobi
        Resuelve el sistema Ax = b mediante iteraciones
        
        Args:
            A (list): Matriz de coeficientes n x n
            b (list): Vector de términos independientes
            x0 (list): Vector inicial de solución
            max_iterations (int): Número máximo de iteraciones permitidas
            tolerance (float): Tolerancia para criterio de convergencia
            
        Returns:
            list: Vector solución x
        """
        n = len(A)
        x = x0[:]  # Copiar vector inicial
        
        # Configurar encabezado de la tabla de iteraciones
        self.results_text.insert(tk.END, f"{'Iter':>4} |")
        for i in range(min(n, 4)):
            self.results_text.insert(tk.END, f"     x{i+1}     |")
        if n > 4:
            self.results_text.insert(tk.END, "    ...    |")
        self.results_text.insert(tk.END, "    Error    \n")
        self.results_text.insert(tk.END, "-" * 70 + "\n")
        
        # Bucle principal de iteraciones
        for iteration in range(max_iterations):
            x_prev = x[:]  # Guardar solución anterior
            
            # Aplicar fórmula de Jacobi para cada variable
            for i in range(n):
                sigma = 0.0
                # Sumar contribuciones de otras variables
                for j in range(n):
                    if j != i:
                        sigma += A[i][j] * x_prev[j]
                # Calcular nuevo valor de x_i
                x[i] = (b[i] - sigma) / A[i][i]
            
            # Calcular norma del error (diferencia entre iteraciones)
            diff_norm = sum((x[i] - x_prev[i]) ** 2 for i in range(n)) ** 0.5
            
            # Mostrar progreso cada 5 iteraciones o en puntos importantes
            if iteration < 5 or iteration % 10 == 0 or iteration == max_iterations - 1 or diff_norm < tolerance:
                self.results_text.insert(tk.END, f"{iteration+1:4d} |")
                for i in range(min(n, 4)):
                    self.results_text.insert(tk.END, f" {x[i]:10.6f} |")
                if n > 4:
                    self.results_text.insert(tk.END, "   ...   |")
                self.results_text.insert(tk.END, f" {diff_norm:.2e}\n")
            
            # Verificar criterio de convergencia
            if diff_norm < tolerance:
                self.results_text.insert(tk.END, "-" * 70 + "\n")
                self.results_text.insert(tk.END, f"Convergencia alcanzada en {iteration+1} iteraciones\n")
                break
            elif iteration == max_iterations - 1:
                self.results_text.insert(tk.END, "-" * 70 + "\n")
                self.results_text.insert(tk.END, f"Maximo de iteraciones alcanzado ({max_iterations})\n")
        
        return x
    
    def clear_all(self):
        """
        Limpia todos los campos de entrada y resultados
        Restablece la interfaz a su estado inicial
        """
        # Limpiar área de resultados
        self.results_text.delete(1.0, tk.END)
        
        # Limpiar campos de entrada manual
        for equation_row in self.equation_entries:
            for entry in equation_row:
                entry.delete(0, tk.END)
        for entry in self.b_entries:
            entry.delete(0, tk.END)
        
        # Eliminar sistema almacenado
        if hasattr(self, 'current_matrix'):
            del self.current_matrix
        if hasattr(self, 'current_b'):
            del self.current_b
            
        self.results_text.insert(tk.END, "Sistema limpiado. Configure un nuevo sistema.\n")
    
    def run(self):
        """
        Inicia el loop principal de la aplicación
        Mantiene la ventana abierta y responde a eventos
        """
        self.root.mainloop()


if __name__ == "__main__":
    # Punto de entrada de la aplicación
    app = JacobiGUI()
    app.run()