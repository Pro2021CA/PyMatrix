class matrix():
    def __init__(self, items):
        self.items = items
        if isinstance(items[0], list):
            self.shape = (len(items), len(items[0]))
        else:
            self.shape = (1, len(items))
    def reshape(self, height, width):

        self = self.flatten()
        final_list = []
        for i in range(height):
            final_list.append(self.items[i*width:(i + 1)*width])
        self.items = final_list
        self.shape = (height,width)
        return self
    def flatten(self):
        new_list = []
        if self.shape[0] != 1:
            for i in self.items:
                for j in i:
                    new_list.append(j)
        if new_list == []:
            new_list = self.items
        self.items = new_list
        self.shape = (1, len(self.items))
        return self
    def __setitem__(self, key, value):
        if value == None:
            return
        self.items[key[0]][key[1]] = value
    def __getitem__(self, key):
        if isinstance(key, tuple):
            return self.items[key[0]][key[1]]
        return self.items[key]
    def __str__(self):
        txt = ""
        if self.shape[0] != 0:
            for i in self.items:
                txt += str(i) + "\n"
            return txt
        return self.items[0]
    def __len__(self):
        return len(self.items)

def hstack(matrices):
    matrix1, matrix2 = matrices

    items = [
        matrix1.items[i] + matrix2.items[i]
        for i in range(len(matrix1.items))
    ]

    return matrix(items)

def zeros(amt):
    return matrix([0 for i in range(amt)])
