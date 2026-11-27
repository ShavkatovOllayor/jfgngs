class Murabiy:
    def __init__(self, ism, sport):
        self.ism = ism
        self.sport = sport

    def malumot(self):
        return f"{self.ism} — {self.sport}"


class Sportchi:
    def __init__(self, ism, yosh, murabiy):
        self.ism = ism
        self.yosh = yosh
        self.murabiy = murabiy 

    def malumot(self):
        return f"{self.ism} ({self.yosh} yosh)  murabiy: {self.murabiy.malumot()}"

    def saqlash(self):
        with open("sportchilar.txt", "a") as f:
            f.write(self.malumot() + "\n")

m1 = Murabiy("Pep Guardiola", "Futbol")
m2 = Murabiy("Erik Spoelstra", "Basketbol")

s1 = Sportchi("Mbappe", 25, m1)
s2 = Sportchi("Haaland", 26, m1)
s3 = Sportchi("Jimmy Butler", 37, m2)
s4 = Sportchi("Bam Adebayo", 29, m2)


for s in (s1, s2, s3, s4):
    s.saqlash()

with open("sportchilar.txt", "r") as f:
    print(f.read())