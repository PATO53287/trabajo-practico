import sqlite3

conexion = sqlite3.connect("feria.db")
cursor = conexion.cursor()

cursor.execute("""
    CREATE TABLE IF NOT EXISTS intentos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        jugador TEXT NOT NULL,
        puntos INTEGER
    )
""")
conexion.commit()


while True:
    print("\n--- MENÚ DE LA FERIA ESCOLAR ---")
    print("1. Registrar un intento")
    print("2. Ver todos los intentos")
    print("3. Consultar el total de intentos")
    print("4. Salir")
    
    opcion = input("Elegí una opción: ")

    
    if opcion == "1":
        jugador = input("Nombre del participante: ")
        puntos = int(input("Puntaje obtenido (0 a 10): "))
        
        if 0 <= puntos <= 10:
            cursor.execute(
                "INSERT INTO intentos (jugador, puntos) VALUES (?, ?)", 
                (jugador, puntos)
            )
            conexion.commit()
            
            if puntos >= 6:
                print("Desafío superado")
            else:
                print("Seguí practicando")
        else:
            print("Error: El puntaje debe estar entre 0 y 10. No se guardó el intento.")

    
    elif opcion == "2":
        cursor.execute("SELECT id, jugador, puntos FROM intentos")
        registros = cursor.fetchall()
        
        print("\n--- LISTADO DE INTENTOS ---")
        for fila in registros:
            print(f"ID: {fila[0]} | Jugador: {fila[1]} | Puntos: {fila[2]}")

    elif opcion == "3":
        cursor.execute("SELECT COUNT(*) FROM intentos")
        total = cursor.fetchone()[0]
        print(f"\nTotal de intentos registrados: {total}")

    
    elif opcion == "4":
        print("Cerrando el programa...")
        break

    else:
        print("Opción no válida. Por favor, intentá de nuevo.")

conexion.close()

4. Luego volví a ejecutar el archivo y al consultar el 
