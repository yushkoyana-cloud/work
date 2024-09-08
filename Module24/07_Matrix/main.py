import random


class Matrix:
    def __init__(self, rows, cols):
        self.data = [[0] * cols for _ in range(rows)]
        self.rows = rows
        self.cols = cols

    def add_value(self, rows, cols):
        for i in range(rows):
            for j in range(cols):
                self.data[i][j] = random.randint(2, 9)

    def info(self):
        # print(self.data)
        for row in self.data:
            print(row)

    def sum_matrix(self, matrix_1, matrix_2):
        if matrix_1.rows != matrix_2.rows or matrix_1.cols != matrix_2.cols:
            print("Матрицы должны быть одинакового размера.")
        else:
            for i in range(matrix_1.rows):
                for j in range(matrix_1.cols):
                    self.data[i][j] = matrix_1.data[i][j] + matrix_2.data[i][j]
            self.info()

    def multiply_matrix(self, matrix_1, matrix_3):
        if matrix_1.cols != matrix_3.rows:
            print("Количество столбцов первой матрицы должно совпадать с количеством строк второй матрицы.")
        else:
            for i in range(matrix_1.rows):
                for j in range(matrix_3.cols):
                    for k in range(matrix_1.cols):
                        self.data[i][j] += matrix_1.data[i][k] * matrix_3.data[k][j]
            self.info()

    def sub_matrix(self, matrix_1, matrix_2):
        if matrix_1.rows != matrix_2.rows or matrix_1.cols != matrix_2.cols:
            print("Матрицы должны быть одинакового размера.")
        else:
            for i in range(matrix_1.rows):
                for j in range(matrix_1.cols):
                    self.data[i][j] = matrix_1.data[i][j] - matrix_2.data[i][j]
            self.info()

    def trancepose(self):
        new_matrix = Matrix(self.cols, self.rows)
        for i in range(new_matrix.rows):
            for j in range(self.rows):
                new_matrix.data[i][j] = self.data[j][i]

        new_matrix.info()

print("matrix 1")
matrix_1 = Matrix(3, 4)
matrix_1.add_value(3, 4)
matrix_1.info()

print("matrix 2")
matrix_2 = Matrix(3, 4)
matrix_2.add_value(3, 4)
matrix_2.info()

print("matrix 3")
matrix_3 = Matrix(4, 3)
matrix_3.add_value(4, 3)
matrix_3.info()

print("Сложение матриц")
result_1 = Matrix(matrix_1.rows, matrix_1.cols)
result_1.sum_matrix(matrix_1, matrix_2)

print("Умножение матриц")
result_2 = Matrix(matrix_1.cols, matrix_3.rows)
result_2.multiply_matrix(matrix_1, matrix_3)

print("Вычитание матриц")
result_3 = Matrix(matrix_1.rows, matrix_1.cols)
result_3.sub_matrix(matrix_1, matrix_2)

print("Транспонирование матрицы")
matrix_1.trancepose()