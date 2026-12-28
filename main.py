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
            final_list.append(self.items[i:i+height])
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
        if isinstance(value, row):
            self.items[key[0]][key[1]] = value[0]
            return
        if value == None:
            return
        self.items[key[0]][key[1]] = value
    def __getitem__(self, key):
        return row(self.items[key[0]][key[1]], key[0], self)
    def __str__(self):
        txt = ""
        if self.shape[0] != 0:
            for i in self.items:
                txt += str(i) + "\n"
            return txt
        return self.items[0]


class row():
    def __init__(self, items, rownum, parent):
        if isinstance(items, int):
            items = [items]
        else:
            items = items[1:-1]
        self.rownum = rownum
        self.parent = parent
        self.items = items
    def __str__(self):
        return str(self.items)
    def __getitem__(self,key):
        return self.items[key]
    def __setitem__(self, key, value):
        self.items[key] = value
    def __len__(self):
        return len(self.items)
    def __ixor__(self, other):
        if not isinstance(other, row):
            self.parent.items[self.rownum] = self.items
            return
        for i in range(len(self.items)):

            getInt = self.parent.items[self.rownum][i]
            self.items[i] = getInt
        return self.items

        
        
            
        


        

def hstack(list):
    matrix1 = list[0]
    matrix2 = list[1]

    items1 = matrix1.items
    items2 = matrix2.items
    for i in range(len(items1)):
        items1[i].append(items2[i][0])
    return matrix(items1)

def zeros(amt):
    return matrix([0 for i in range(amt)])

