from PyQt5 import QtWidgets, uic
import sys
import sqlite3
from datetime import datetime

def main():
    # Crear la aplicación con los argumentos de la línea de comandos
    app = QtWidgets.QApplication(sys.argv)
    
    try:
        # Cargar la interfaz UI para el apartado modulo_usuario
        modulo_usuario = uic.loadUi("modulo_usuario.ui")

        # Conectar a la base de datos
        conexion = sqlite3.connect('ReservaFacil.db')
        cursor = conexion.cursor()

        

        # Cargar productos en el QTableWidget
        cursor.execute("SELECT codigo_producto, nombre_producto, precio_producto, descripcion FROM Producto")
        productos = cursor.fetchall()

        # Configurar el QTableWidget
        table_widget = modulo_usuario.tableWidget  # Asumir que el nombre del QTableWidget es 'tableWidget'
        table_widget.setRowCount(len(productos))
        table_widget.setColumnCount(4)
        table_widget.setHorizontalHeaderLabels(['Código', 'Nombre', 'Precio', 'Descripción'])

        for i, producto in enumerate(productos):
            table_widget.setItem(i, 0, QtWidgets.QTableWidgetItem(producto[0]))
            table_widget.setItem(i, 1, QtWidgets.QTableWidgetItem(producto[1]))
            table_widget.setItem(i, 2, QtWidgets.QTableWidgetItem(str(producto[2])))
            table_widget.setItem(i, 3, QtWidgets.QTableWidgetItem(producto[3]))

        def registrar_producto():
            codigo_apartado = modulo_usuario.lineEdit_6.text()  # Obtener el código del ComboBox
            nombre_producto = modulo_usuario.lineEdit_5.text()
            nombre_usuario = modulo_usuario.lineEdit_4.text()
            fecha_apartado = datetime.now().strftime('%Y-%m-%d %H:%M:%S')  # Obtener la fecha actual en formato adecuado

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

        # Conectar la función registrar_producto a un botón (asumimos que hay un botón llamado 'btnRegistrar')
        modulo_usuario.pushButton_2.clicked.connect(registrar_producto)

        # Mostrar la ventana
        modulo_usuario.show()

    except Exception as e:
        print(f"Error: {e}")

    sys.exit(app.exec_())

if __name__ == "__main__":
    main()