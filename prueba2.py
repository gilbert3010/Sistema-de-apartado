from PyQt5 import QtWidgets, uic
import sys
import sqlite3
from fpdf import FPDF
from PyQt5.QtWidgets import QFileDialog
from datetime import datetime

def adapt_datetime(dt):
    """Adaptador para convertir objetos datetime a formato ISO para SQLite."""
    return dt.isoformat()

def main():
    app = QtWidgets.QApplication(sys.argv)

    try:
        inicio = uic.loadUi("inicio.ui")
        login_usuario = uic.loadUi("login_usuario.ui")
        login_admin = uic.loadUi("login_admin.ui")
        modulo_usuario = uic.loadUi("modulo_usuario.ui")
        modulo_admin = uic.loadUi("modulo_admin.ui")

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
                        modulo_usuario.show()
                        print("Sesión iniciada con éxito.")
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
                        modulo_admin.show()
                        print("Sesión iniciada con éxito.")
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
                login_admin.lineEdit_2.clear()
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

        # Cargar productos en el QTableWidget
        cursor.execute("SELECT codigo_producto, nombre_producto, precio_producto, descripcion FROM Producto")
        productos = cursor.fetchall()

        table_widget = modulo_usuario.tableWidget  # Asumir que el nombre del QTableWidget es 'tableWidget'
        table_widget.setRowCount(len(productos))
        table_widget.setColumnCount(4)
        table_widget.setHorizontalHeaderLabels(['Código', 'Nombre', 'Precio', 'Descripción'])

        for i, producto in enumerate(productos):
            table_widget.setItem(i, 0, QtWidgets.QTableWidgetItem(str(producto[0])))
            table_widget.setItem(i, 1, QtWidgets.QTableWidgetItem(str(producto[1])))
            table_widget.setItem(i, 2, QtWidgets.QTableWidgetItem(str(producto[2])))
            table_widget.setItem(i, 3, QtWidgets.QTableWidgetItem(str(producto[3])))

        def registrar_producto_usuario():
            codigo_apartado = modulo_usuario.lineEdit_6.text()
            nombre_producto = modulo_usuario.lineEdit_5.text()
            nombre_usuario = modulo_usuario.lineEdit_4.text()
            fecha_apartado = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

            if all([codigo_apartado, nombre_producto, nombre_usuario]):
                try:
                    cursor.execute('INSERT INTO Apartado (codigo_apartado, apartado_user, apartado_producto, fecha_apartado) VALUES (?, ?, ?, ?)', 
                                (codigo_apartado, nombre_usuario, nombre_producto, fecha_apartado))
                    conexion.commit()
                    print("Producto registrado con éxito en Apartado.")
                    modulo_usuario.lineEdit_6.clear()
                    modulo_usuario.lineEdit_5.clear()
                    modulo_usuario.lineEdit_4.clear()
                except sqlite3.Error as e:
                    print(f"Error al registrar producto en Apartado: {e}")
                    msg = QtWidgets.QMessageBox()
                    msg.setText("Error al registrar producto en Apartado")
                    msg.exec_()
            else:
                msg = QtWidgets.QMessageBox()
                msg.setText("Rellene todos los campos")
                msg.exec_()

        # Conectar la función registrar_producto_usuario a un botón (asumimos que hay un botón llamado 'pushButton_2')
        modulo_usuario.pushButton_2.clicked.connect(registrar_producto_usuario)

        modulo_admin.tableWidget_2.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)

        # Función para mostrar los apartados en el tableWidget_2
        def mostrar_apartados():
            modulo_admin.tableWidget_2.setRowCount(0)
            cursor.execute('SELECT codigo_apartado, apartado_producto, apartado_user, fecha_apartado FROM Apartado')
            apartados = cursor.fetchall()
            for row_index, apartado in enumerate(apartados):
                modulo_admin.tableWidget_2.insertRow(row_index)
                for column_index, item in enumerate(apartado):
                    modulo_admin.tableWidget_2.setItem(row_index, column_index, QtWidgets.QTableWidgetItem(str(item)))

        # Función para almacenar el reporte en la tabla Reporte
        def almacenar_reporte():
            selected_row = modulo_admin.tableWidget_2.currentRow()
            if selected_row >= 0:
                codigo_report = modulo_admin.tableWidget_2.item(selected_row, 0).text()
                apartado_producto = modulo_admin.tableWidget_2.item(selected_row, 1).text()
                apartado_user = modulo_admin.tableWidget_2.item(selected_row, 2).text()
                fecha_report = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                try:
                    cursor.execute('INSERT INTO Reporte (report_user, report_producto, fecha_report, codigo_report) VALUES (?, ?, ?, ?)', 
                                (apartado_user, apartado_producto, fecha_report, codigo_report))
                    conexion.commit()
                    print("Reporte almacenado con éxito.")
                    mostrar_reportes()
                except sqlite3.Error as e:
                    print(f"Error al almacenar el reporte: {e}")
                    show_message("Error al almacenar el reporte")

        # Función para mostrar los reportes en el tableWidget_6
        def mostrar_reportes():
            modulo_admin.tableWidget_6.setRowCount(0)
            cursor.execute('SELECT * FROM Reporte')
            reportes = cursor.fetchall()
            for row_index, reporte in enumerate(reportes):
                modulo_admin.tableWidget_6.insertRow(row_index)
                for column_index in range(len(reporte)):
                    modulo_admin.tableWidget_6.setItem(row_index, column_index, QtWidgets.QTableWidgetItem(str(reporte[column_index])))

        # Función para mostrar mensajes en un cuadro de diálogo
        def show_message(message):
            msg = QtWidgets.QMessageBox()
            msg.setText(message)
            msg.exec_()

        # Función para mostrar los productos en el tableWidget_4
        def mostrar_productos():
            modulo_admin.tableWidget_4.setRowCount(0)
            cursor.execute('SELECT * FROM Producto')
            productos = cursor.fetchall()
            for row_index, producto in enumerate(productos):
                modulo_admin.tableWidget_4.insertRow(row_index)
                for column_index in range(len(producto)):
                    modulo_admin.tableWidget_4.setItem(row_index, column_index, QtWidgets.QTableWidgetItem(str(producto[column_index])))

        # Función para mostrar los usuarios en el tableWidget_5
        def mostrar_usuarios():
            modulo_admin.tableWidget_5.setRowCount(0)
            cursor.execute('SELECT nombre_user, apellido_user, cedula_user, telefono_user, correo_user FROM Usuario')
            usuarios = cursor.fetchall()
            for row_index, usuario in enumerate(usuarios):
                modulo_admin.tableWidget_5.insertRow(row_index)
                for column_index in range(len(usuario)):
                    modulo_admin.tableWidget_5.setItem(row_index, column_index, QtWidgets.QTableWidgetItem(str(usuario[column_index])))

        # Función para registrar un producto (ADMIN)
        def registrar_producto_admin():
            codigo_producto = modulo_admin.lineEdit_5.text()
            nombre_producto = modulo_admin.lineEdit_6.text()
            precio_producto = modulo_admin.lineEdit_7.text()
            descripcion = modulo_admin.lineEdit_8.text()

            if all([codigo_producto, nombre_producto, precio_producto, descripcion]):
                try:
                    cursor.execute('INSERT INTO Producto (codigo_producto, nombre_producto, precio_producto, descripcion) VALUES (?, ?, ?, ?)',
                                (codigo_producto, nombre_producto, precio_producto, descripcion))
                    conexion.commit()
                    print("Producto registrado con éxito.")
                    mostrar_productos()
                    modulo_admin.lineEdit_5.clear()
                    modulo_admin.lineEdit_6.clear()
                    modulo_admin.lineEdit_7.clear()
                    modulo_admin.lineEdit_8.clear()
                except sqlite3.Error as e:
                    print(f"Error al registrar producto: {e}")
                    show_message("Error al registrar producto")
            else:
                show_message("Rellene todos los campos")

        # Conectar la función registrar_producto_admin a un botón (ajusta el nombre del botón si es diferente)
        modulo_admin.pushButton_2.clicked.connect(registrar_producto_admin)

        # Puedes conectar las funciones mostrar_apartados, mostrar_reportes, mostrar_productos, mostrar_usuarios a los botones correspondientes

        sys.exit(app.exec_())

    except Exception as e:
        print(f"Error al iniciar la aplicación: {e}")

if __name__ == "__main__":
    main()
