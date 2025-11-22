class MinHeap:
    def __init__(self):
        self.data = []

    def parent(self, index):
        return (index - 1) // 2
    
    def left(self, index):
        return 2 * index + 1
    
    def right(self, index):
        return 2 * index + 2

    def insert(self, value):
        self.data.append(value)
        self.heapify_up(len(self.data) - 1)

    def heapify_up(self, index):
        while index > 0:
            p = self.parent(index)
            if self.data[index] < self.data[p]:
                self.data[index], self.data[p] = self.data[p], self.data[index]
                index = p
            else:
                break
    
    def extract_min(self):
        if not self.data:
            return None
        
        root = self.data[0]
        self.data[0] = self.data[-1]
        self.data.pop()
        self.heapify_down(0)
        return root
    
    def heapify_down(self, index):
        size = len(self.data)
        while True:
            left = self.left(index)
            right = self.right(index)
            smallest = index

            if left < size and self.data[left] < self.data[smallest]:
                smallest = left
            
            if right < size and self.data[right] < self.data[smallest]:
                smallest = right
            
            if smallest != index:
                self.data[index], self.data[smallest] = self.data[smallest], self.data[index]
                index = smallest
            else:
                break

    def __str__(self):
        return str(self.data)

print("\n- - - Sistema de Atención al Cliente - - -")

h = MinHeap() 
            # h.insertar(nivel_urgencia) 5 es prioridad baja -> 1 es prioridad alta
h.insert(5)   
h.insert(1)   
h.insert(3)
h.insert(2)

print("Cola de prioridad:", h)

print("\nAtendiendo clientes segun urgencia:")
while h.data:
    print("\nAtendiendo cliente con prioridad:", h.extract_min())