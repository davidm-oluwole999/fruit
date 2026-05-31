class Fruit:
    _regional= True
    def __init__(self, name, shape, taste, color):
        self.name= name
        self.shape= shape
        self.color= color
        self.taste= taste
    def display(self):
        print(f"Hello!\n  I am {self.name}, I am also, {self.shape}, I taste {self.taste}, and I'm the color {self.color}!")
    
    def region(self, value):
        self._regional= value

watermelon= Fruit('Watermelon', 'Oval','refreshing and sweet',  'green on the outside and red on the inside' )
#watermelon._regional= 'T' 
#watermelon.region(False)
#print(watermelon._regional)
watermelon.display()
watermelon.taste= 'juicy and sweet'
watermelon.display()


class Berries:
    def __init__(self, name, shape, taste, color):
        self.name= name
        self.shape= shape
        self.color= color
        self.taste= taste
    def getcolor(self):
        print(self.color)
    def setcolor(self, t):
        self.color= t
        print(self.color)


class Grape(Berries):
    def __init__(self, name, shape, taste, color, size):
        Berries.__init__(self, name, shape, taste, color)
        self.size= size
    def showberry(self):
        self.getcolor()
        print(f'This is {self.name}, and its shape is {self.shape}. It tastes {self.taste}, and its colour is {self.color}, and it is {self.size} in size.')

green= Grape('green grapes', 'round', 'sweet or sour', 'green', 'medium' )
green.showberry()
green.getcolor()