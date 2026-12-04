def registrar_tarea(nombre, descripcion):
    tarea = {
        "nombre": nombre,
        "descripcion": descripcion,
        "estado": "pendiente"
    }

    print("Tarea registrada correctamente")
    return tarea


def mostrar_tarea(tarea):
    print(tarea["nombre"])
    print(tarea["descripcion"])