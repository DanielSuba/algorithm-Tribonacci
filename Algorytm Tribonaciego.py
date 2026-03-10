import csv
import matplotlib.pyplot as plt

# Funkcje

def alg_tribonacciego(n): # algorytm tribonaciego
    if n <= 0:
        return []
    elif n == 1:
        return [1]
    elif n == 2:
        return [1, 1]
    
    tablica = [1, 1, 1]
    for i in range(3,n):
        tablica.append(tablica[i-1]+tablica[i-2]+tablica[i-3])
    return tablica

def Menu():
    print("---Command list---")
    print("gen")
    print("param")
    print("mpt")
    print("ASCII")
    print("stats")
    print("reset")
    print("export")
    print("import")
    print("help")
    print("quit")
    print("------------------")

def Debug_tab(tablica):              # przywieza czy istnieja w tablice elementy
    if len(tablica ) == 0:
        print("Tablica jest pusta")
        return 0
    else:
        return 1

def Generacja(n,tablica):
    for i in range(0,n):
        print(tablica[i], end=' ')

def Standart():
    d = 105
    r = 1
    return d,r

def Zmienic_par():
    n = int(input('Ilość kolumn(n) = '))
    d = int(input('Wysokosc wykresu(d) = '))
    r = int(input('Ilość powtarzanych punktów wysokosci(r) = '))
    return n,d,r

def Max(n, tablica):
    a = tablica[n-1]
    return a

def Min(n , tablica):
    a = tablica[0]
    return a

def Avg(n , tablica):
    a = 0
    for i in range(0,n):
        a = a + tablica[i]
    return a/n

def Export_csv(tablica):
    dane = [{"Index": i, "Wynik": val} for i, val in enumerate(tablica,1)]

    with open("dane.csv", mode='w', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=["Index", "Wynik"])
        writer.writerows(dane)

def Import_txt(filename,n):
    try:
        with open(filename, 'r') as f:
            return int(f.read())
    except FileNotFoundError:
        print("Plik nie istnieje")
        return n
        
def Wykres_math(n,tablica):
    x = list(range(1, n+1))

    plt.figure(figsize=(10, 5))                        
    plt.plot(x, tablica, marker='o', linestyle='-', color='blue')       # Tworzy wykres
    plt.title("Wykres ciągu Tribonacciego")
    plt.xlabel("Indeks")
    plt.ylabel("Wartość Tribonaci")
    plt.grid(True)

    for i, val in enumerate(tablica):
        plt.text(x[i], val, str(val), ha='center', va='bottom', fontsize=15, color='Green')
    plt.tight_layout()
    plt.show()

def Wykres_ASCII(n,tablica,d,r):
    m=n
    max=Max(n,tablica)
    if max>=d:
        wys=d
        while wys<tablica[m-1]:
            m=m-1
    else:
        wys=max
    # Poczatek generowania wykresu
    with open("wykres.txt", 'w') as file:
        file.write("Wykres Tribonaci w ASCII.")
        file.write("\n")
        for i in range(int(wys),0,-1*r):
            file.write(f"{i:<5}")
            file.write("  |")
            for j in range(0,m-1,1):
                if i==1:
                    file.write("* ")
                else:
                    file.write("  ")
            if i<=max:
                file.write("*")
            if i<=tablica[m-1]:
                m=m-1
            file.write("\n")
        file.write("       |")
        for k in range(1,n+1,1):
            file.write(f"{k:<2}")
    print("Wykres narysowany w wykres.txt")



# Początek programu

n = int(input('n = '))
m = n
tablica = []
d, r = Standart()
Menu()

# Początek pętli

while True:
    Command = input()

    if Command == "gen":
        tablica=alg_tribonacciego(n)    # generuje tablica
        m=n
        Generacja(n,tablica)                # wyswietla parametry tablicy
        print()

    elif Command == "param":            # zmienia parametry
        n, d, r = Zmienic_par()

    elif Command == "mpt":             # rysuje wykres mathplotlib
        if Debug_tab(tablica) == 1:
            print("Tworzy sie wykres Tribonaci w mathplotlib.")
            Wykres_math(m,tablica)

    elif Command == "ASCII":            # rysuje wykres ASCII
        if Debug_tab(tablica) == 1:
            Wykres_ASCII(m,tablica,d,r)

    elif Command == "stats":            # wyswieta min, max, avg
        if Debug_tab(tablica) == 1:
            print("Max = ",Max(m, tablica))
            print("Min = ",Min(m, tablica))
            print("Avg = ",round(Avg(m, tablica),2))

    elif Command == "reset":            # przywraca parametry
        d, r = Standart()
        
    elif Command == "export":           # Ekspoetuje dane do CSV pliku
        if Debug_tab(tablica) == 1:
            Export_csv(tablica)
    elif Command == "import":           # Importuje dane z pliku
        name = input("Podaj nazwe pliku: ")
        n = Import_txt(name,n)
        tablica=alg_tribonacciego(n)
        m=n
        Generacja(n,tablica)                # wyswietla parametry tablicy
        print()
    elif Command == "help":             # Wyswietla menu
        Menu()

    elif Command == "quit":             # Zakancza program
        exit()

    else:
        print("Invalid command")        # Jezeli napisano cos innego niz z zakresu podanych polecen