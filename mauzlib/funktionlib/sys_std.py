import sys

class Stdout_Logging:
    def __init__(self, filename, mode):
        self.filename = filename
        self.mode = mode
        match self.mode:
            case "w":
                pass
            case "a":
                pass
            case _:
                raise TypeError("der parameter 'mode' darf nur 'w' oder 'a' sein")
        self.f = None
    def __enter__(self):
        self.f = open(self.filename, self.mode)
        sys.stdout = self.f
        return self
    def __exit__(self, exc_typ, exc_val, exc_tb):
        sys.stdout = sys.__stdout__
        self.f.close()
    def print(*objekts):
        print(*objekts)

if __name__ == "__main__":
    with Stdout_Logging("test.txt", "a") as f_out:
        f_out.print("Das ist ein test!")
    print("das ist ein test!")