from PyQt5 import QtWidgets, uic
import sys
import sqlite3
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
from fpdf import FPDF
from PyQt5.QtWidgets import QFileDialog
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

        modulo_admin.tableWidget_2.setSelectionBehavior(QtWidgets.QAbstractItemView.SelectRows)

        # Función para mostrar los apartados en el tableWidget_2
        def mostrar_apartados():
            modulo_admin.tableWidget_2.setRowCount(0)  # Limpiar el tableWidget antes de mostrar nuevos datos
            cursor.execute('SELECT codigo_apartado, apartado_producto, cantidad_apartado, apartado_user, fecha_apartado FROM Apartado')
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
                apartado_user = modulo_admin.tableWidget_2.item(selected_row, 2).text()
                cantidad_report = modulo_admin.tableWidget_2.item(selected_row, 3).text()  # Obtener apartado_user
                fecha_report = datetime.now()  # Obtener la fecha actual para el reporte
                
                try:
                    cursor.execute('INSERT INTO Reporte (report_user, report_producto, fecha_report, codigo_report, cantidad_report) VALUES (?, ?, ?, ?, ?)', 
                                (apartado_user, apartado_producto, fecha_report, codigo_report, cantidad_report))
                    conexion.commit()  # Confirmar los cambios en la base de datos
                    print("Reporte almacenado con éxito.")
                    mostrar_reportes()  # Actualizar el tableWidget_6 después de almacenar
                except sqlite3.Error as e:
                    print(f"Error al almacenar el reporte: {e}")
                    show_message("Error al almacenar el reporte")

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

        # Función para registrar un producto
        def registrar_producto():
            codigo_producto = modulo_admin.lineEdit_5.text()
            nombre_producto = modulo_admin.lineEdit_6.text()
            precio_producto = modulo_admin.lineEdit_7.text()
            descripcion = modulo_admin.lineEdit_8.text()

            if all([codigo_producto, nombre_producto, precio_producto, descripcion]):
                try:
                    cursor.execute('INSERT INTO Producto (codigo_producto, nombre_producto, precio_producto, descripcion) VALUES (?, ?, ?, ?)',
                                   (codigo_producto, nombre_producto, float(precio_producto), descripcion))
                    conexion.commit()  # Confirmar los cambios en la base de datos
                    print("Producto registrado con éxito.")
                    mostrar_productos()  
                    clear_fields([modulo_admin.lineEdit_5,
                                   modulo_admin.lineEdit_6,
                                   modulo_admin.lineEdit_7,
                                   modulo_admin.lineEdit_8])
                except sqlite3.Error as e:
                    print(f"Error al registrar producto: {e}")
                    show_message("Error al registrar producto")
            else:
                show_message("Rellene todos los campos")

        # Función para modificar un producto
        def modificar_producto():
            id_producto = modulo_admin.lineEdit_13.text()
            codigo_producto = modulo_admin.lineEdit_5.text()
            nombre_producto = modulo_admin.lineEdit_6.text()
            precio_producto = modulo_admin.lineEdit_7.text()
            descripcion = modulo_admin.lineEdit_8.text()

            if all([id_producto, codigo_producto, nombre_producto, precio_producto, descripcion]):
                try:
                    cursor.execute('UPDATE Producto SET codigo_producto=?, nombre_producto=?, precio_producto=?, descripcion=? WHERE id_producto=?',
                                   (codigo_producto, nombre_producto, float(precio_producto), descripcion, int(id_producto)))
                    conexion.commit()  # Confirmar los cambios en la base de datos
                    print("Producto modificado con éxito.")
                    mostrar_productos()  
                    clear_fields([modulo_admin.lineEdit_13,
                                   modulo_admin.lineEdit_5,
                                   modulo_admin.lineEdit_6,
                                   modulo_admin.lineEdit_7,
                                   modulo_admin.lineEdit_8])
                except sqlite3.Error as e:
                    print(f"Error al modificar producto: {e}")
                    show_message("Error al modificar producto")
            else:
                show_message("Rellene todos los campos")

        # Función para eliminar un producto
        def eliminar_producto():
            id_producto = modulo_admin.lineEdit_13.text()
            
            if id_producto:
                try:
                    cursor.execute('DELETE FROM Producto WHERE id_producto=?', (int(id_producto),))
                    conexion.commit()  # Confirmar los cambios en la base de datos
                    print("Producto eliminado con éxito.")
                    mostrar_productos()  
                    clear_fields([modulo_admin.lineEdit_13])
                except sqlite3.Error as e:
                    print(f"Error al eliminar producto: {e}")
                    show_message("Error al eliminar producto")
            else:
                show_message("Ingrese el Código del producto")

        # Función para buscar un producto por nombre o código
        def buscar_producto():
            # Obtener el texto de búsqueda del campo de texto
            texto_busqueda = modulo_admin.lineEdit_10.text()
            texto_busqueda = modulo_admin.lineEdit_9.text()

            # Limpiar el QTableWidget antes de cargar nuevos datos
            modulo_admin.tableWidget_4.setRowCount(0)  # Limpiar filas anteriores

            # Consultar los productos en la base de datos que coincidan con el texto de búsqueda
            cursor.execute('SELECT * FROM Producto WHERE codigo_producto LIKE ? OR nombre_producto LIKE ?', 
                           ('%' + texto_busqueda + '%', '%' + texto_busqueda + '%'))

            for row_number, row_data in enumerate(cursor.fetchall()):
                modulo_admin.tableWidget_4.insertRow(row_number)  # Insertar nueva fila
                for column_number, data in enumerate(row_data):
                    item = QtWidgets.QTableWidgetItem(str(data))  # Convertir a string y crear item
                    modulo_admin.tableWidget_4.setItem(row_number, column_number, item)  # Asignar item a la celda

        class MplCanvas(FigureCanvas):
            def __init__(self, parent=None, width=5, height=4, dpi=100):
                # Crear la figura de matplotlib con el tamaño y dpi indicados
                fig = Figure(figsize=(width, height), dpi=dpi)
                # Añadir un subplot (ejes) a la figura
                self.axes = fig.add_subplot(111)
                # Inicializar el FigureCanvas con la figura creada
                super().__init__(fig)
                    # Asignar el widget padre para que se integre en PyQt5
                self.setParent(parent)

        def mostrar_grafica_barras():
            # Borra widgets anteriores del layout
            while modulo_admin.grafica1.count():
                item = modulo_admin.grafica1.takeAt(0)
                widget = item.widget()
                if widget is not None:
                    widget.deleteLater()

            # Consulta para obtener la cantidad de productos por tipo/nombre
            try:
                cursor.execute("""
                    SELECT nombre_producto, COUNT(*) as cantidad_producto 
                    FROM Producto 
                    GROUP BY nombre_producto
                """)
                datos = cursor.fetchall()
                if not datos:
                    etiquetas = []
                    cantidades = []
                else:
                    etiquetas, cantidades = zip(*datos)
            except sqlite3.Error as e:
                print(f"Error al consultar la base de datos: {e}")
                etiquetas = []
                cantidades = []

            # Crear el canvas de Matplotlib
            canvas = MplCanvas(modulo_admin, width=5, height=4, dpi=100)

            # Dibujar la gráfica de barras
            if etiquetas and cantidades:
                canvas.axes.bar(etiquetas, cantidades, color='skyblue')
                canvas.axes.set_title('Cantidad de productos por tipo')
                canvas.axes.set_ylabel('Cantidad')
                canvas.axes.set_xlabel('Tipo de producto')
                canvas.axes.set_xticklabels(etiquetas, rotation=45, ha='right')
            else:
                canvas.axes.text(
                    0.5, 0.5, 'No hay datos para mostrar',
                    horizontalalignment='center',
                    verticalalignment='center',
                    transform=canvas.axes.transAxes
                )
            canvas.draw()

            # Añadir el canvas al layout grafica1
            modulo_admin.grafica1.addWidget(canvas)

        def mostrar_grafica_pastel():
                # Borra widgets anteriores del layout grafica2
                while modulo_admin.grafica2.count():
                    item = modulo_admin.grafica2.takeAt(0)
                    widget = item.widget()
                    if widget is not None:
                        widget.deleteLater()

                # Consulta para obtener la cantidad de reportes por producto
                try:
                    cursor.execute("""
                        SELECT report_producto, COUNT(*) as cantidad 
                        FROM Reporte 
                        GROUP BY report_producto
                    """)
                    datos = cursor.fetchall()
                    if not datos:
                        etiquetas = []
                        cantidades = []
                    else:
                        etiquetas, cantidades = zip(*datos)
                except sqlite3.Error as e:
                    print(f"Error al consultar la base de datos: {e}")
                    etiquetas = []
                    cantidades = []

                # Crear el canvas de Matplotlib
                canvas = MplCanvas(modulo_admin, width=5, height=4, dpi=100)

                # Dibujar la gráfica de pastel
                if etiquetas and cantidades:
                    canvas.axes.pie(
                        cantidades, 
                        labels=etiquetas, 
                        autopct='%1.1f%%', 
                        startangle=90
                    )
                    canvas.axes.set_title('Distribución de Reportes por Producto')
                    canvas.axes.axis('equal')  # Para que el pastel sea un círculo
                else:
                    canvas.axes.text(
                        0.5, 0.5, 'No hay datos para mostrar',
                        horizontalalignment='center',
                        verticalalignment='center',
                        transform=canvas.axes.transAxes
                    )
                canvas.draw()

                # Añadir el canvas al layout grafica2
                modulo_admin.grafica2.addWidget(canvas)

        modulo_admin.lineEdit_10.clear()
        modulo_admin.lineEdit_9.clear()

        # Función para generar reporte PDF
        def generar_reporte_pdf():
            cursor.execute('SELECT id_reporte, report_user, report_producto, fecha_report, codigo_report FROM Reporte')
            resultados = cursor.fetchall()
            
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt="Reporte de Apartados", ln=True, align='C')
            
            headers = ['ID', 'Usuario', 'Producto', 'Fecha', 'Código Producto']
            for header in headers:
                pdf.cell(40 if header == 'ID' else 30, 10, header, border=1)
            pdf.ln()
            
            for fila in resultados:
                for item in fila:
                    pdf.cell(30 if isinstance(item, int) else 40, 10, str(item), border=1)
                pdf.ln()

            # Abrir un cuadro de diálogo para seleccionar la ubicación y el nombre del archivo
            opciones = QFileDialog.Options()
            nombre_archivo, _ = QFileDialog.getSaveFileName(None, "Guardar PDF", "", "PDF Files (*.pdf);;All Files (*)", options=opciones)
            
            if nombre_archivo:  # Verificar que se haya seleccionado un nombre de archivo
                pdf.output(nombre_archivo)
                print(f"Reporte generado: {nombre_archivo}")

        # Limpiar campos de entrada
        def clear_fields(fields):
            for campo in fields:
                campo.clear()

        # Conectar botones y funciones a eventos 
        modulo_admin.pushButton_18.clicked.connect(mostrar_apartados)
        modulo_admin.pushButton_10.clicked.connect(registrar_producto)
        modulo_admin.pushButton_11.clicked.connect(modificar_producto)
        modulo_admin.pushButton_12.clicked.connect(eliminar_producto)
        modulo_admin.pushButton_17.clicked.connect(buscar_producto)
        modulo_admin.pushButton_16.clicked.connect(generar_reporte_pdf)
        modulo_admin.pushButton_7.clicked.connect(almacenar_reporte)

        # Mostrar apartados y productos al iniciar 
        mostrar_apartados()
        mostrar_productos()
        mostrar_usuarios()
        almacenar_reporte()
        mostrar_reportes()
        mostrar_grafica_barras()
        mostrar_grafica_pastel()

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