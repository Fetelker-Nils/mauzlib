class Int:
    def __init__(self, wert):
        if isinstance(wert, (Int, Float)):
            self.wert = int(wert.wert)
        elif isinstance(wert, int):
            self.wert = wert
        else:
            raise ValueError("Int erwartet eine ganze Zahl, Int oder Float")
    
    def __str__(self):
        return str(self.wert)
    
    # Normale Operatoren
    def __add__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Int(self.wert + anderes.wert) if isinstance(anderes, Int) else Float(self.wert + anderes.wert)
        elif isinstance(anderes, int):
            return Int(self.wert + anderes)
        elif isinstance(anderes, float):
            return Float(self.wert + anderes)
        else:
            return NotImplemented
    
    def __sub__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Int(self.wert - anderes.wert) if isinstance(anderes, Int) else Float(self.wert - anderes.wert)
        elif isinstance(anderes, int):
            return Int(self.wert - anderes)
        elif isinstance(anderes, float):
            return Float(self.wert - anderes)
        else:
            return NotImplemented
    
    def __mul__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Int(self.wert * anderes.wert) if isinstance(anderes, Int) else Float(self.wert * anderes.wert)
        elif isinstance(anderes, int):
            return Int(self.wert * anderes)
        elif isinstance(anderes, float):
            return Float(self.wert * anderes)
        else:
            return NotImplemented
    
    def __truediv__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Float(self.wert / anderes.wert)
        elif isinstance(anderes, (int, float)):
            return Float(self.wert / anderes)
        else:
            return NotImplemented
    
    # In-Place Operatoren
    def __iadd__(self, anderes):
        result = self + anderes
        self.wert = result.wert
        return self

    def __isub__(self, anderes):
        result = self - anderes
        self.wert = result.wert
        return self

    def __imul__(self, anderes):
        result = self * anderes
        self.wert = result.wert
        return self

    def __itruediv__(self, anderes):
        result = self / anderes
        self.wert = result.wert
        return self

class Float:
    def __init__(self, wert):
        if isinstance(wert, (Int, Float)):
            self.wert = float(wert.wert)
        elif isinstance(wert, (int, float)):
            self.wert = float(wert)
        else:
            raise ValueError("Float erwartet int, float, Int oder Float")
    
    def __str__(self):
        return str(self.wert)
    
    # Normale Operatoren
    def __add__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Float(self.wert + anderes.wert)
        elif isinstance(anderes, (int, float)):
            return Float(self.wert + anderes)
        else:
            return NotImplemented
    
    def __sub__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Float(self.wert - anderes.wert)
        elif isinstance(anderes, (int, float)):
            return Float(self.wert - anderes)
        else:
            return NotImplemented
    
    def __mul__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Float(self.wert * anderes.wert)
        elif isinstance(anderes, (int, float)):
            return Float(self.wert * anderes)
        else:
            return NotImplemented
    
    def __truediv__(self, anderes):
        if isinstance(anderes, (Int, Float)):
            return Float(self.wert / anderes.wert)
        elif isinstance(anderes, (int, float)):
            return Float(self.wert / anderes)
        else:
            return NotImplemented
    
    # In-Place Operatoren
    def __iadd__(self, anderes):
        self.wert = (self + anderes).wert
        return self

    def __isub__(self, anderes):
        self.wert = (self - anderes).wert
        return self

    def __imul__(self, anderes):
        self.wert = (self * anderes).wert
        return self

    def __itruediv__(self, anderes):
        self.wert = (self / anderes).wert
        return self

class Complex:
    def __init__(self, real, imag=0):
        if isinstance(real, (Int, Float)):
            self.real = float(real.wert)
        elif isinstance(real, (int, float)):
            self.real = float(real)
        else:
            raise ValueError("Realteil muss int, float, Int oder Float sein")
        
        if isinstance(imag, (Int, Float)):
            self.imag = float(imag.wert)
        elif isinstance(imag, (int, float)):
            self.imag = float(imag)
        else:
            raise ValueError("Imaginärteil muss int, float, Int oder Float sein")
    
    def __str__(self):
        return f"({self.real}+{self.imag}j)"
    
    # Normale Operatoren
    def __add__(self, anderes):
        if isinstance(anderes, Complex):
            return Complex(self.real + anderes.real, self.imag + anderes.imag)
        elif isinstance(anderes, (Int, Float, int, float)):
            return Complex(self.real + (anderes.wert if hasattr(anderes,'wert') else anderes), self.imag)
        else:
            return NotImplemented

    def __sub__(self, anderes):
        if isinstance(anderes, Complex):
            return Complex(self.real - anderes.real, self.imag - anderes.imag)
        elif isinstance(anderes, (Int, Float, int, float)):
            return Complex(self.real - (anderes.wert if hasattr(anderes,'wert') else anderes), self.imag)
        else:
            return NotImplemented

    def __mul__(self, anderes):
        if isinstance(anderes, Complex):
            r = self.real * anderes.real - self.imag * anderes.imag
            i = self.real * anderes.imag + self.imag * anderes.real
            return Complex(r, i)
        elif isinstance(anderes, (Int, Float, int, float)):
            val = anderes.wert if hasattr(anderes,'wert') else anderes
            return Complex(self.real * val, self.imag * val)
        else:
            return NotImplemented

    def __truediv__(self, anderes):
        if isinstance(anderes, Complex):
            denom = anderes.real**2 + anderes.imag**2
            r = (self.real * anderes.real + self.imag * anderes.imag) / denom
            i = (self.imag * anderes.real - self.real * anderes.imag) / denom
            return Complex(r, i)
        elif isinstance(anderes, (Int, Float, int, float)):
            val = anderes.wert if hasattr(anderes,'wert') else anderes
            return Complex(self.real / val, self.imag / val)
        else:
            return NotImplemented
    
    # In-Place Operatoren
    def __iadd__(self, anderes):
        result = self + anderes
        self.real, self.imag = result.real, result.imag
        return self

    def __isub__(self, anderes):
        result = self - anderes
        self.real, self.imag = result.real, result.imag
        return self

    def __imul__(self, anderes):
        result = self * anderes
        self.real, self.imag = result.real, result.imag
        return self

    def __itruediv__(self, anderes):
        result = self / anderes
        self.real, self.imag = result.real, result.imag
        return self
