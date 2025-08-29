import csv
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

    def delete(self, filename, id):
        rows=open(filename,"r",encoding="utf-8").readlines(); new=[]
        for r in rows:
            arr=r.strip().split(',')
            if arr[0]==str(id): arr[-1]="0"
            new.append(",".join(arr)+"\n")
        self.write_array(filename,new)

    def write_array(self, filename, rows):
        with open(filename,"w",encoding="utf-8") as f: f.writelines(rows)



def registrocliente():
    nombre,apellido,tel=input("Nombre: "),input("Apellido: "),input("Teléfono: ")
    clientes=[]
    try:
        with open("clientes.csv","r",encoding="utf-8") as file:
            reader=csv.DictReader(file)
            for row in reader: clientes.append(row)
    except FileNotFoundError: pass
    clientes.append({"nombre":nombre,"apellido":apellido,"telefono":tel})
    f.write("clientes.csv",clientes)

def listar_clientes(): f.read("clientes.csv")
def eliminar_cliente(): f.delete("clientes.csv",input("ID cliente a eliminar: "))

def registrarpedido():
    cid=input("ID cliente: "); producto=input("Producto: ")
    precio=input("Precio: ") or "0"; cant=input("Cantidad: ") or "1"
    pedidos=[]
    try:
        with open("pedidos.csv","r",encoding="utf-8") as file:
            reader=csv.DictReader(file)
            for row in reader: pedidos.append(row)
    except FileNotFoundError: pass
    pedidos.append({"id_cliente":cid,"producto":producto,"precio":precio,"cantidad":cant})
    f.write("pedidos.csv",pedidos)

def listar_pedidos():
    cid=input("ID cliente: ")
    with open("pedidos.csv","r",encoding="utf-8") as file:
        for l in file:
            if l.startswith(cid+","): print(l.strip())

def guardar_venta():
    cid=input("ID cliente: "); ventas=[]
    try:
        with open("ventas.csv","r",encoding="utf-8") as file:
            reader=csv.DictReader(file)
            for row in reader: ventas.append(row)
    except FileNotFoundError: pass
    while True:
        ventas.append({"id_cliente":cid,"producto":input("Producto: "),"precio":input("Precio: "),"cantidad":input("Cantidad: ")})
        if input("¿Otra venta? (s/n): ")!="s": break
    f.write("ventas.csv",ventas)

def listar_ventas():
    nombre=input("Nombre cliente: "); total=0
    clientes=open("clientes.csv").read().splitlines()
    cid=[c.split(",")[0] for c in clientes if nombre in c]
    if not cid: return print("Cliente no encontrado")
    with open("ventas.csv") as file:
        for l in file:
            arr=l.strip().split(",")
            if arr[1]==cid[0]:
                subtotal=float(arr[3])*int(arr[4]); total+=subtotal
                print(arr,"Subtotal:",subtotal)
    print("TOTAL:",total)

def salir():
    print("salir")
    exit()

def menu():
    ops={
        "1":registrar_cliente,
        "2":listar_clientes,
        "3":eliminar_cliente,
        "4":registrar_pedido,
        "5":listar_pedidos,
        "6":guardar_venta,
        "7":listar_ventas,
        "8":salir
    }
    while True:
        print("\n=== MENÚ ===")
        print("1. Registrar cliente\n2. Listar clientes\n3. Eliminar cliente\n4. Registrar pedido\n5. Listar pedidos de un cliente\n6. Guardar una venta\n7. Listar ventas por cliente\n8. Salir")
        opcion=input("Opción: ")
        if opcion in ops: ops[opcion]()
        else: print("⚠️ Opción inválida")

if __name__=="__main__": menu()
