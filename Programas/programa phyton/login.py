# ============================================================
# LOGIN MUY SIMPLE CON ROLES
# ------------------------------------------------------------
# - Al ejecutar el archivo se abre una ventana (F5 en IDLE).
# - Usuarios de prueba:
#       admin   / admin123    -> Administrador
#       usuario / usuario123  -> Usuario
# - El administrador puede agregar y eliminar usuarios.
# - Los usuarios se guardan en "usuarios.txt", al lado de este archivo.
# - Para ejecutar: abrir este archivo y presionar F5,
#   o escribir en la consola:  python login.py
# ============================================================

import os
import tkinter as tk

# Archivo donde se guardan los usuarios.
ARCHIVO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "usuarios.txt")

# Lista de usuarios. Cada usuario es: [nombre, contraseña, rol]
usuarios = []

# Datos de la sesión actual.
usuario_actual = ""
es_admin = False


# ------------------------------------------------------------
# GUARDAR Y CARGAR USUARIOS
# ------------------------------------------------------------

def cargar_usuarios():
    """Lee los usuarios del archivo. Si no hay ninguno, crea los de prueba."""
    global usuarios
    usuarios = []

    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                datos = linea.strip().split("|")

                # Solo se aceptan líneas con los 3 datos completos.
                if len(datos) == 3 and datos[0] != "" and datos[1] != "":
                    rol = datos[2]

                    # Si el rol no es válido, se toma como Usuario.
                    if rol != "Usuario" and rol != "Administrador":
                        rol = "Usuario"

                    usuarios.append([datos[0], datos[1], rol])

    # Si el archivo no existe o está vacío, se crean los usuarios de prueba.
    if len(usuarios) == 0:
        usuarios = [
            ["admin", "admin123", "Administrador"],
            ["usuario", "usuario123", "Usuario"]
        ]
        guardar_usuarios()


def guardar_usuarios():
    """Guarda toda la lista en usuarios.txt."""
    with open(ARCHIVO, "w", encoding="utf-8") as archivo:
        for u in usuarios:
            archivo.write(u[0] + "|" + u[1] + "|" + u[2] + "\n")


# ------------------------------------------------------------
# FUNCIONES DE LOS BOTONES
# ------------------------------------------------------------

def actualizar_lista():
    """Vuelve a dibujar la lista de usuarios en la ventana."""
    lista_usuarios.delete(0, tk.END)

    for u in usuarios:
        lista_usuarios.insert(tk.END, u[0] + " | " + u[1] + " | " + u[2])


def mostrar_panel_admin(mostrar):
    """Muestra u oculta el panel del administrador."""
    if mostrar:
        panel_admin.place(x=630, y=55, width=270)
    else:
        panel_admin.place_forget()


def ingresar():
    """Revisa el usuario y la contraseña."""
    global usuario_actual, es_admin

    nombre = entrada_usuario.get().strip()
    clave = entrada_clave.get()

    encontrado = None

    for u in usuarios:
        if u[0].lower() == nombre.lower() and u[1] == clave:
            encontrado = u
            break

    if encontrado is not None:
        usuario_actual = encontrado[0]
        es_admin = encontrado[2] == "Administrador"
        mensaje.config(
            text="Bienvenido/a " + encontrado[0] + ".\nRol: " + encontrado[2]
        )
    else:
        # Si el login falla, se cierra cualquier sesión anterior.
        usuario_actual = ""
        es_admin = False
        mensaje.config(text="Usuario o contraseña incorrectos.")
        entrada_clave.delete(0, tk.END)

    mensaje_admin.config(text="")
    mostrar_panel_admin(es_admin)
    actualizar_lista()


def agregar():
    """Agrega un usuario. Solo puede hacerlo el administrador."""
    if not es_admin:
        mensaje.config(text="Solo un administrador puede agregar usuarios.")
        return

    nombre = nuevo_usuario.get().strip()
    clave = nuevo_clave.get()
    rol_elegido = rol.get()

    if nombre == "" or clave == "":
        mensaje_admin.config(text="Completá usuario y contraseña.")
        return

    # Estos caracteres rompen el formato del archivo.
    if ("|" in nombre or "|" in clave or
            "\n" in nombre or "\n" in clave or
            "\r" in nombre or "\r" in clave):
        mensaje_admin.config(text="No se permiten | ni saltos de línea.")
        return

    for u in usuarios:
        if u[0].lower() == nombre.lower():
            mensaje_admin.config(text="Ese usuario ya existe.")
            return

    usuarios.append([nombre, clave, rol_elegido])
    guardar_usuarios()
    actualizar_lista()

    nuevo_usuario.delete(0, tk.END)
    nuevo_clave.delete(0, tk.END)
    mensaje_admin.config(text="Usuario agregado.")


def eliminar():
    """Elimina el usuario seleccionado. Solo puede hacerlo el administrador."""
    if not es_admin:
        mensaje.config(text="Solo un administrador puede eliminar usuarios.")
        return

    seleccion = lista_usuarios.curselection()

    if len(seleccion) == 0:
        mensaje_admin.config(text="Seleccioná un usuario de la lista.")
        return

    indice = seleccion[0]
    nombre = usuarios[indice][0]

    if nombre.lower() == usuario_actual.lower():
        mensaje_admin.config(text="No podés eliminar tu propia cuenta.")
        return

    usuarios.pop(indice)
    guardar_usuarios()
    actualizar_lista()
    mensaje_admin.config(text="Usuario eliminado.")


# ------------------------------------------------------------
# VENTANA
# ------------------------------------------------------------

ventana = tk.Tk()
ventana.title("Login")
ventana.geometry("920x430")
ventana.resizable(False, False)

# --- LOGIN ---
tk.Label(ventana, text="Login", font=("Arial", 16, "bold")).place(x=20, y=10)

tk.Label(ventana, text="Usuario", font=("Arial", 11)).place(x=20, y=60)
entrada_usuario = tk.Entry(ventana, font=("Arial", 11))
entrada_usuario.place(x=20, y=85, width=200)

tk.Label(ventana, text="Contraseña", font=("Arial", 11)).place(x=20, y=125)
entrada_clave = tk.Entry(ventana, font=("Arial", 11), show="*")
entrada_clave.place(x=20, y=150, width=200)

tk.Button(ventana, text="Ingresar", font=("Arial", 11),
          command=ingresar).place(x=20, y=200, width=200, height=35)

mensaje = tk.Label(ventana, text="", font=("Arial", 10),
                   wraplength=240, justify="left")
mensaje.place(x=20, y=255)

# --- LISTA DE USUARIOS ---
tk.Label(ventana, text="Usuarios y contraseñas",
         font=("Arial", 12, "bold")).place(x=270, y=60)

lista_usuarios = tk.Listbox(ventana, font=("Arial", 10))
lista_usuarios.place(x=270, y=90, width=330, height=280)

# --- PANEL DEL ADMINISTRADOR (empieza oculto) ---
panel_admin = tk.Frame(ventana)

tk.Label(panel_admin, text="Agregar usuario",
         font=("Arial", 12, "bold")).pack(anchor="w")

tk.Label(panel_admin, text="Usuario", font=("Arial", 11)).pack(anchor="w")
nuevo_usuario = tk.Entry(panel_admin, font=("Arial", 11))
nuevo_usuario.pack(fill="x")

tk.Label(panel_admin, text="Contraseña", font=("Arial", 11)).pack(anchor="w")
nuevo_clave = tk.Entry(panel_admin, font=("Arial", 11))
nuevo_clave.pack(fill="x")

tk.Label(panel_admin, text="Rol", font=("Arial", 11)).pack(anchor="w")

rol = tk.StringVar(value="Usuario")
tk.Radiobutton(panel_admin, text="Usuario", variable=rol,
               value="Usuario", font=("Arial", 10)).pack(anchor="w")
tk.Radiobutton(panel_admin, text="Administrador", variable=rol,
               value="Administrador", font=("Arial", 10)).pack(anchor="w")

tk.Button(panel_admin, text="Agregar", font=("Arial", 11),
          command=agregar).pack(fill="x", pady=5)
tk.Button(panel_admin, text="Eliminar seleccionado", font=("Arial", 11),
          command=eliminar).pack(fill="x")

mensaje_admin = tk.Label(panel_admin, text="", font=("Arial", 10),
                         wraplength=260, justify="left")
mensaje_admin.pack(anchor="w", pady=5)


# ------------------------------------------------------------
# INICIO DEL PROGRAMA
# ------------------------------------------------------------

cargar_usuarios()
actualizar_lista()
mostrar_panel_admin(False)

# Enter en la contraseña también intenta ingresar.
entrada_clave.bind("<Return>", lambda evento: ingresar())

if __name__ == "__main__":
    ventana.mainloop()
