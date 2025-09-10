class F:
    def read(self, filename):
        with open(filename,"r",encoding="utf-8") as f:
            for l in f: print(l.strip())

    def write(self, filename, data, extra=[]):
        enable,id=1,1
        with open(filename,"w",encoding="utf-8") as f:
            labels=list(data[0].keys())+extra
            f.write("id,"+",".join(labels)+",activo\n")
            for row in data:
                f.write(str(id)+","+",".join(row.values())+","+(",".join(extra) if extra else "")+",1\n")
                id+=1

    def registrarlibro():
      libro=input( "libro"); anio=input("anio"); libro=( "libro"); autor=input("autor"); stock=input( "stock"); 
    try:
        with open("usuarios.csv","r",encoding="utf-8") as file:
            reader=csv.DictReader(file)
            for row in reader: usuarios.append(row)
    except FileNotFoundError: pass
    usuarios.append({"Nombre":nombre,"email":email})
    f.write("usuarios.csv",usuarios)

def registrarusuario():
    nombre=input( "Nombre"); email=input("email ")
    try: 
        with open("usuarios.csv","r",encoding="utf-8") as file:
            reader=csv.DictReader(file)
            for row in reader: usuarios.append(row)
    except FileNotFoundError: pass
    usuarios.append({"Nombre":nombre,"email":email})
    f.write("usuarios.csv",usuarios)

def listaid():
    nombre=input("nombre ")
    with open("autoid.csv","r",encoding="utf-8") as file:
        for l in file:
            if l.startswith(autoid+","): print(l.strip()
def calcularprestamos():
    nombre=input("nombre: "); total=0
    nombre=open("nombre.csv").read().splitlines()
    autoid=[c.split(",")[0] for c in libros if nombre in c]
    if not autoid: return prin")
    with open("libros.csv") as file:
        for l in file:
            arr=l.strip().split(",")
            if arr[1]==autoid[0]:
                prestamos=float(arr[3])*int(arr[4]); prestamo+=prestamos
                print(arr,"prestamo:",prestamo)
    print("PRESTAMO:",prestamo)

def salir():
    print("salir")
    exit()

def menu():
    ops={
        "1":registrarlibro,
        "2":registrarusuario,
        "3":reistrarprestamo,
        "4":totalprestamos,
        "5":salir
    }
    while True:
        print("\n=== MENÚ ===")
        print("1. Registrar libros\n2. Registrar usuario\n3. Registrar prestamo \n4. Total prestamos\n5. Salir")
        opcion=input("Opción: ")
        if opcion in ops: ops[opcion]()
        else: print("⚠️ Opción inválida")
