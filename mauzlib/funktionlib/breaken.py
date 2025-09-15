def break_(typ_of_break:str, exit_value:str|int=0, indent=0):
    match typ_of_break:
        case "loop":
            exec(f"{' ' * (indent * 4)}break")
        case "exit":
            exec(f"""
import sys
sys.exit({exit_value})
""")
        case _:
            raise TypeError("Unbekannter Break-Typ")
        
if __name__ == "__main__":
    for i in range(100):
        if i == 56:
            break_("loop", indent=3)
        print(i)