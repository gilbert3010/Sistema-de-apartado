from PyQt5 import QtWidgets, uic
import sys
import sqlite3

def main():
    app = QtWidgets.QApplication(sys.argv)

    try:
        inicio = uic.loadUi("inicio.ui")
        login_usuario = uic.loadUi("login_usuario.ui")
        login_admin = uic.loadUi("login_admin.ui")
        modulo_usuario = uic.loadUi("modulo_usuario.ui")
        # modulo_admin = uic.loadUi("modulo_admin.ui")  # Añade esto si tienes una ventana para el módulo de admin

        # Conectar a la base de datos
        conexion = sqlite3.connect('ReservaFacil.db')
        cursor = conexion.cursor()

        def mostrar_login_usuario():
            inicio.close()
            login_usuario.show()

        def mostrar_login_admin():
            inicio.close()
            login_admin.show()

        def registrar_usuario():
            nombre_usuario = login_usuario.lineEdit_4.text()
            apellido_usuario = login_usuario.lineEdit_5.text()
            cedula_usuario = login_usuario.lineEdit_6.text()
            correo_usuario = login_usuario.lineEdit_7.text()
            telefono_usuario = login_usuario.lineEdit_8.text()
            contrasena_usuario = login_usuario.lineEdit_9.text()

            if all([nombre_usuario, apellido_usuario, cedula_usuario, correo_usuario, telefono_usuario, contrasena_usuario]):
                try:
                    cursor.execute('INSERT INTO Usuario (nombre_user, apellido_user, cedula_user, correo_user, telefono_user, contrasena_user) VALUES (?,?,?,?,?,?)', 
                                   (nombre_usuario, apellido_usuario, cedula_usuario, correo_usuario, telefono_usuario, contrasena_usuario))
                    conexion.commit()
                    print("Usuario registrado con éxito.")
                    login_usuario.lineEdit_4.clear()
                    login_usuario.lineEdit_5.clear()
                    login_usuario.lineEdit_6.clear()
                    login_usuario.lineEdit_7.clear()
                    login_usuario.lineEdit_8.clear()
                    login_usuario.lineEdit_9.clear()
                except sqlite3.Error as e:
                    print(f"Error al registrar usuario: {e}")
                    msg = QtWidgets.QMessageBox()
                    msg.setText("Error al registrar usuario")
                    msg.exec_()
            else:
                msg = QtWidgets.QMessageBox()
                msg.setText("Rellene todos los campos")
                msg.exec_()

        def iniciar_sesion_usuario():
            correo_usuario = login_usuario.lineEdit.text()
            contrasena_usuario = login_usuario.lineEdit_3.text()

            if all([correo_usuario, contrasena_usuario]):
                try:
                    cursor.execute('SELECT * FROM Usuario WHERE correo_user=? AND contrasena_user=?', (correo_usuario, contrasena_usuario))
                    resultado = cursor.fetchone()
                    if resultado:
                        login_usuario.close()
                        modulo_usuario.py.show()

                        print("Sesión iniciada con éxito.")
                        # Aquí puedes abrir otra ventana o realizar otra acción después de iniciar sesión
                    else:
                        print("Credenciales incorrectas. Por favor, verifique su correo y contraseña.")
                        login_usuario.lineEdit.clear()
                        login_usuario.lineEdit_3.clear()
                        msg = QtWidgets.QMessageBox()
                        msg.setText("Credenciales incorrectas")
                        msg.exec_()
                except sqlite3.Error as e:
                    print(f"Error al iniciar sesión: {e}")
                    msg = QtWidgets.QMessageBox()
                    msg.setText("Error al iniciar sesión")
                    msg.exec_()
            else:
                print("Por favor, complete todos los campos.")
                login_usuario.lineEdit.clear()
                login_usuario.lineEdit_3.clear()
                msg = QtWidgets.QMessageBox()
                msg.setText("Complete todos los campos")
                msg.exec_()

        def registrar_admin():
            nombre_admin = login_admin.lineEdit_4.text()
            apellido_admin = login_admin.lineEdit_5.text()
            cedula_admin = login_admin.lineEdit_6.text()
            correo_admin = login_admin.lineEdit_7.text()
            telefono_admin = login_admin.lineEdit_8.text()
            contrasena_admin = login_admin.lineEdit_9.text()

            if all([nombre_admin, apellido_admin, cedula_admin, correo_admin, telefono_admin, contrasena_admin]):
                try:
                    cursor.execute('INSERT INTO Administrador (nombre_admin, apellido_admin, cedula_admin, correo_admin, telefono_admin, contrasena_admin) VALUES (?,?,?,?,?,?)', 
                                   (nombre_admin, apellido_admin, cedula_admin, correo_admin, telefono_admin, contrasena_admin))
                    conexion.commit()
                    print("Administrador registrado con éxito.")
                    login_admin.lineEdit_4.clear()
                    login_admin.lineEdit_5.clear()
                    login_admin.lineEdit_6.clear()
                    login_admin.lineEdit_7.clear()
                    login_admin.lineEdit_8.clear()
                    login_admin.lineEdit_9.clear()
                except sqlite3.Error as e:
                    print(f"Error al registrar administrador: {e}")
                    msg = QtWidgets.QMessageBox()
                    msg.setText("Error al registrar administrador")
                    msg.exec_()
            else:
                msg = QtWidgets.QMessageBox()
                msg.setText("Rellene todos los campos")
                msg.exec_()

        def iniciar_sesion_admin():
            correo_admin = login_admin.lineEdit.text()
            contrasena_admin = login_admin.lineEdit_2.text()

            if all([correo_admin, contrasena_admin]):
                try:
                    cursor.execute('SELECT * FROM Administrador WHERE correo_admin=? AND contrasena_admin=?', (correo_admin, contrasena_admin))
                    resultado = cursor.fetchone()
                    if resultado:
                        login_admin.close()
                        # modulo_admin.show()  # Descomenta esto si tienes una ventana para el módulo de admin
                        print("Sesión iniciada con éxito.")
                        # Aquí puedes abrir otra ventana o realizar otra acción después de iniciar sesión
                    else:
                        print("Credenciales incorrectas. Por favor, verifique su correo y contraseña.")
                        login_admin.lineEdit.clear()
                        login_admin.lineEdit_2.clear()
                        msg = QtWidgets.QMessageBox()
                        msg.setText("Credenciales incorrectas")
                        msg.exec_()
                except sqlite3.Error as e:
                    print(f"Error al iniciar sesión: {e}")
                    msg = QtWidgets.QMessageBox()
                    msg.setText("Error al iniciar sesión")
                    msg.exec_()
            else:
                print("Por favor, complete todos los campos.")
                login_admin.lineEdit.clear()
                login_admin.lineEdit_3.clear()
                msg = QtWidgets.QMessageBox()
                msg.setText("Complete todos los campos")
                msg.exec_()

        # Conectar botones en la ventana de inicio
        inicio.pushButton_3.clicked.connect(mostrar_login_usuario)
        inicio.pushButton.clicked.connect(mostrar_login_admin)

        # Conectar botones en la ventana de login de usuario
        login_usuario.pushButton.clicked.connect(iniciar_sesion_usuario)
        login_usuario.pushButton_2.clicked.connect(registrar_usuario)

        # Conectar botones en la ventana de login de administrador
        login_admin.pushButton.clicked.connect(iniciar_sesion_admin)
        login_admin.pushButton_2.clicked.connect(registrar_admin)

        inicio.show()

        app.exec_()
    except Exception as e:
        print(f"Error general: {e}")
        sys.exit(1)
    finally:
        if 'conexion' in locals():
            conexion.close()

if __name__ == "__main__":
    main()