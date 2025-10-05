class Fraction:
    def _gcd(self, a, b):
        while b:
            a, b = b, a%b
        return a

    def __init__(self, top, bottom):
        common = self._gcd(top, bottom)
        self.num = top//common
        self.den = bottom//common #自动进行约分，__add__就不用定义了

    def __add__(self, other):
        newnum = self.num*other.den + self.den*other.num
        newden = self.den*other.den
        return Fraction(newnum,newden)
    def __str__(self):
        return str(self.num) + "/" + str(self.den)
    
a, b, c, d = map(int, input().split( ))
f1 = Fraction(a,b)
f2 = Fraction(c,d)
print(f1+f2)