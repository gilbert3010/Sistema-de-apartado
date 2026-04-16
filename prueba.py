from PyQt5 import QtWidgets, uic
import sys
import sqlite3
from fpdf import FPDF
from datetime import datetime

def adapt_datetime(dt):
    """Adaptador para convertir objetos datetime a formato ISO para SQLite."""
    return dt.isoformat()

def main():
    app = QtWidgets.QApplication(sys.argv)

    try:
        # Cargar la interfaz UI
        modulo_admin = uic.loadUi("modulo_admin.ui")

        # Conectar a la base de datos
        conexion = sqlite3.connect('ReservaFacil.db')
        cursor = conexion.cursor()

        # Registrar el adaptador para fechas
        sqlite3.register_adapter(datetime, adapt_datetime)

        # Configurar el tableWidget_2 para seleccionar filas completas
        modulo_admin.tableWidget_2.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)

        # Función para mostrar los apartados en el tableWidget_2
        def mostrar_apartados():
            modulo_admin.tableWidget_2.setRowCount(0)  # Limpiar el tableWidget antes de mostrar nuevos datos
            cursor.execute('SELECT codigo_apartado, apartado_producto, apartado_user, fecha_apartado FROM Apartado')
            apartados = cursor.fetchall()
            for row_index, apartado in enumerate(apartados):
                modulo_admin.tableWidget_2.insertRow(row_index)
                for column_index, item in enumerate(apartado):
                    modulo_admin.tableWidget_2.setItem(row_index, column_index, QtWidgets.QTableWidgetItem(str(item)))

        # Función para almacenar el reporte en la tabla Reporte
        def almacenar_reporte():
            selected_row = modulo_admin.tableWidget_2.currentRow()  # Obtener la fila seleccionada
            if selected_row >= 0:  # Verificar que se ha seleccionado una fila
                codigo_report = modulo_admin.tableWidget_2.item(selected_row, 0).text()  # Obtener codigo_apartado
                apartado_producto = modulo_admin.tableWidget_2.item(selected_row, 1).text()  # Obtener apartado_producto
                apartado_user = modulo_admin.tableWidget_2.item(selected_row, 2).text()  # Obtener apartado_user
                fecha_report = datetime.now()  # Obtener la fecha actual para el reporte
                
                try:
                    # Verificar si ya existe un reporte con el mismo codigo_report
                    cursor.execute('SELECT COUNT(*) FROM Reporte WHERE codigo_report = ?', (codigo_report,))
                    exists = cursor.fetchone()[0]
                    
                    if exists == 0:
                        cursor.execute('INSERT INTO Reporte (report_user, report_producto, fecha_report, codigo_report) VALUES (?, ?, ?, ?)', 
                                       (apartado_user, apartado_producto, fecha_report, codigo_report))
                        conexion.commit()  # Confirmar los cambios en la base de datos
                        print("Reporte almacenado con éxito.")
                        mostrar_reportes()  # Actualizar el tableWidget_6 después de almacenar
                    else:
                        show_message("Error: El código de reporte ya existe.")
                except sqlite3.Error as e:
                    print(f"Error al almacenar el reporte: {e}")
                    show_message("Error al almacenar el reporte")
            else:
                show_message("Seleccione una fila del apartado para generar un reporte.")

        # Función para mostrar los reportes en el tableWidget_6
        def mostrar_reportes():
            modulo_admin.tableWidget_6.setRowCount(0)  # Limpiar el tableWidget antes de mostrar nuevos datos
            cursor.execute('SELECT * FROM Reporte')  # Seleccionar todos los reportes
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

        # Conectar botones y funciones a eventos 
        modulo_admin.pushButton_18.clicked.connect(mostrar_apartados)
        
        # Conectar el botón para almacenar el reporte 
        modulo_admin.pushButton_7.clicked.connect(almacenar_reporte)  # Asegúrate de que este botón exista en tu UI

        # Mostrar apartados y productos al iniciar 
        mostrar_apartados()
        mostrar_reportes()

        # Mostrar la ventana principal 
        modulo_admin.show()
        
        app.exec_()

    except Exception as e:
        print(f"Error general: {e}")
    finally:
        if 'conexion' in locals():
           conexion.close()

if __name__ == "__main__":
    main()