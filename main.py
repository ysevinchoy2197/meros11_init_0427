#11-misol
class Ovqat:
    def __init__(self, nomi):
        self.nomi = nomi

    def tayyorlash(self):
        print("Ovqat tayyorlandi")

class Palov(Ovqat):

    def tayyorlash(self):
        print("Palov tayyorlandi")

o1 = Ovqat("PAlov")
o2 = Palov("FSRT")

o1.tayyorlash()
o2.tayyorlash()
