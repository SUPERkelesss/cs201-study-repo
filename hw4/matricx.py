class Matrix:
    def __init__(self, data):
        self.data = data
        self.rows = len(data)
        self.cols = len(data[0])

    def __add__(self, other):
        if self.rows == other.rows and self.cols == other.cols:
            result = [[0] * self.cols for _ in range(self.rows)]
            for i in range(self.rows):
                for j in range(self.cols):
                    result[i][j] = self.data[i][j] + other.data[i][j]
        else:
            raise ValueError("incorrect adding")
        return Matrix(result)
    
    def __matmul__(self, other):
        if self.cols == other.rows:
            result = [[0] * other.cols for _ in range(self.rows)]
            for i in range(self.rows):
                for j in range(other.cols):
                    result[i][j] = sum([self.data[i][n] * other.data[n][j] for n in range(self.cols)])
        else:
            raise ValueError("incorrect matmuling")
        return Matrix(result)
    
    def display_matrix(self):
        for row in self.data:
            print(' '.join(map(str, row)))
    
    @classmethod
    def read_matrix(cls):
        rows, cols = map(int, input().split())
        data = []
        for i in range(rows):
            row = list(map(int, input().split()))
            data.append(row)
        return cls(data)

A = Matrix.read_matrix()
B = Matrix.read_matrix()
C = Matrix.read_matrix()
try:
    result = A @ B + C
    result.display_matrix()
except:
    print('Error!')