opcion=0
juegos = {
    'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
    'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
    'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
    'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
    'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
    'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}
inventario = {
    'G001': [9990, 7],
    'G002': [19990, 0],
    'G003': [42990, 3],
    'G004': [14990, 5],
    'G005': [17990, 9],
    'G006': [39990, 2],
}
def menu_principal():
    print("========== MENÚ PRINCIPAL ==========")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("=====================================")
def leer_opcion():
    while True:
        try:
            opcion=int(input("Ingrese opción:  "))
            if opcion <=0 or opcion >6:
                raise ValueError
        except ValueError:
            print("Debe seleccionar una opción válida")
        else:
            return opcion
def validar_titulo(titulo):
    return titulo.strip !=""
def validar_plataforma(plataforma):
    return plataforma.strip !=""
def validar_genero(genero):
    return genero.strip !=""
def validar_clasificacion(clasificacion):
    return clasificacion.lower() =="E","T","M"
def validar_multiplayer(multiplayer):
    return multiplayer.lower()=="S"
def validar_editor(editor):
    return editor.strip !=""
def validar_precio(precio):
    return precio>0
def validar_stock(stock):
    return stock>=0
def validar_código(codigo):
    return codigo.strip !="" and codigo !=codigo
def stock_plataforma(plataforma):
    total_stock_plataforma=0
    for clave in juegos:
        if juegos[clave][1].lower()==plataforma.lower():
            total_stock_plataforma=total_stock_plataforma+inventario[clave][1]
            print(f"Se han encontrado {total_stock_plataforma} juegos de {plataforma}")
def busqueda_precio(p_min, p_max):
    try:
        lista_juegos=[]
        p_min=int(input("Ingrese precio mínimo:  "))
        if p_min<0 or p_min>p_max:
            raise ValueError
        p_max=int(input("Ingrese precio máximo: "))
        if p_max<0 or p_max<p_min:
            raise ValueError
    except ValueError:
        print("Debe ingresar valores enteros")
        return
def buscar_codigo(codigo):
    for indice in range(len(inventario)):
        if inventario[indice]["codigo"].lower() == codigo.lower():
            return True
    return False
def actualizar_precio(codigo, nuevo_precio):
    buscar_codigo(codigo)
def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    juegos={'codigo'[titulo,plataforma,genero,clasificacion,multiplayer,editor]}
    inventario={'codigo'[precio,stock]}
    if codigo == juegos[codigo]:
        print("El código ya existe" )
    else:
        titulo,plataforma,genero,clasificacion,multiplayer,editor.append(juegos,inventario)
        print("Juego agregado")
while opcion!=6:
    menu_principal()
    opcion=leer_opcion()
    match opcion:
        case 1:
            plataforma=input("Ingrese plataforma a consultar:  ")
            stock_plataforma(plataforma)
        case 2:
            busqueda_precio()
            pass
        case 3:
            while True:
                codigo=input("Ingrese código del juego: ")
                precio=int(input("Ingrese nuevo precio: "))
                inventario[0]==precio
                buscar_codigo(codigo)
                if buscar_codigo(codigo) == False:
                    print("El código no existe")
                else:
                    
                    respuesta=input ("¿Desea actualizar otro precio (s/n)?")
                    if respuesta.lower() =="n":
                        break
        case 4:

            codigo=input("Ingrese código del juego: ")
            if not validar_código:
                print("Error porfavor escriba un nombre sin espacios ni en blanco")
            titulo=input("Ingrese título: ")
            if not validar_titulo:
                print("Error porfavor escriba un nombre sin espacios ni en blanco")
            plataforma=input("Ingrese título: ")
            if not validar_plataforma:
                print("Error porfavor escriba un nombre sin espacios ni en blanco")
            genero=input("Ingrese género: ")
            if not validar_genero:
                print("Error porfavor escriba un nombre sin espacios ni en blanco")
            clasificacion=input("Ingrese clasificación: ")
            if not validar_clasificacion:
                print("Erro porfavor escriba un nombre sin espacios ni en blanco")
            multiplayer=input("¿Es multiplayer? (s/n):  ")
            if not validar_multiplayer:
                print("Erro porfavor escriba un nombre sin espacios ni en blanco")
            editor=input("Ingrese editor: ")
            if not validar_editor:
                print("Erro porfavor escriba un nombre sin espacios ni en blanco")
            try:
                precio=int(input("Ingrese precio: "))
                stock=int(input("Ingrese stock: "))
                if precio <0 or stock<0:
                    raise ValueError
            except ValueError:
                    print("Ingrese un entero")
            agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock)
        case 5:
            pass
        case 6:
            print("Programa finalizado")