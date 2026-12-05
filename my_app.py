# my_app.py
import sys
# IMPORTANTE: Importamos PyQt5, no PyQt6
from PyQt5.QtWidgets import QApplication, QWidget, QLabel, QPushButton, QVBoxLayout
from PyQt5.QtCore import Qt
import inst 
from second_win import TestWin 

class MainWin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear() # 1. Apariencia
        self.initUI()     # 2. Elementos gráficos
        self.connect()    # 3. Conexiones
        self.show()       # 4. Mostrar

    def set_appear(self):
        # Página 18: Usamos las variables de inst.py
        self.setWindowTitle(inst.txt_title)
        self.resize(inst.win_width, inst.win_height)
        self.move(inst.win_x, inst.win_y)

    def initUI(self):
        # Creamos los elementos
        self.hello_text = QLabel(inst.txt_hello)
        self.instruction_text = QLabel(inst.txt_instruction)
        self.instruction_text.setWordWrap(True) # Para que el texto largo se ajuste
        self.btn_next = QPushButton(inst.txt_next)

        # Organizamos en un layout vertical
        layout = QVBoxLayout()
        # En PyQt5 es Qt.AlignCenter (sin AlignmentFlag)
        layout.addWidget(self.hello_text, alignment=Qt.AlignCenter)
        layout.addWidget(self.instruction_text)
        layout.addWidget(self.btn_next, alignment=Qt.AlignCenter)
        self.setLayout(layout)

    def connect(self):
        # Conectamos el botón "Iniciar" a una función
        self.btn_next.clicked.connect(self.next_click)

    def next_click(self):
        # Ocultamos esta ventana y mostramos la segunda
        self.hide()
        self.tw = TestWin() 

if __name__ == '__main__':
    app = QApplication(sys.argv)
    main_win = MainWin()
    # En PyQt5 se usa exec_() con guion bajo
    sys.exit(app.exec_())