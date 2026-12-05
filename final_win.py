# final_win.py
from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout
from PyQt5.QtCore import Qt
import inst

class FinalWin(QWidget):
    def __init__(self, p1, p2, p3, age, name):
        super().__init__()
        
        # Convertimos los textos a números enteros. Si está vacío, usamos 0.
        try:
            self.p1 = int(p1) if p1 else 0
            self.p2 = int(p2) if p2 else 0
            self.p3 = int(p3) if p3 else 0
            self.age = int(age) if age else 0
        except ValueError:
            self.p1, self.p2, self.p3, self.age = 0, 0, 0, 0

        self.name = name
        self.set_appear()
        self.initUI()
        self.show()

    def set_appear(self):
        self.setWindowTitle("Resultados")
        self.resize(inst.win_width, inst.win_height)
        self.move(inst.win_x, inst.win_y)

    def initUI(self):
        # 1. CALCULAMOS EL ÍNDICE DE RUFFIER
        # IMPORTANTE: El pulso se midió en 15s, así que multiplicamos por 4 para tener BPM (1 minuto)
        # Fórmula: ( (P1*4) + (P2*4) + (P3*4) - 200 ) / 10
        self.index = ((self.p1 * 4) + (self.p2 * 4) + (self.p3 * 4) - 200) / 10
        
        # 2. EVALUAMOS EL RENDIMIENTO CARDÍACO
        if self.age == 0:
            result = inst.txt_no_data
        elif self.index < 0:
            result = inst.txt_res1 # "excelente"
        elif 0 <= self.index <= 5:
            result = inst.txt_res2 # "bueno"
        elif 5 < self.index <= 10:
            result = inst.txt_res3 # "satisfactorio"
        elif 10 < self.index <= 15:
            result = inst.txt_res4 # "malo"
        else:
            result = inst.txt_res5 # "muy malo"

        # 3. MOSTRAMOS LOS RESULTADOS
        self.lbl_index = QLabel(f"{inst.txt_index} {self.index:.2f}")
        self.lbl_result = QLabel(f"{inst.txt_workheart} {result}")
        
        self.lbl_index.setStyleSheet("font-size: 24px; font-weight: bold;")
        self.lbl_result.setStyleSheet("font-size: 24px;")

        layout = QVBoxLayout()
        layout.addStretch(1) 
        layout.addWidget(self.lbl_index, alignment=Qt.AlignCenter)
        layout.addStretch(1)
        layout.addWidget(self.lbl_result, alignment=Qt.AlignCenter)
        layout.addStretch(1)
        
        self.setLayout(layout)