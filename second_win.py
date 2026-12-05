# second_win.py
from PyQt5.QtWidgets import (QWidget, QLabel, QLineEdit, QPushButton, 
                             QVBoxLayout, QHBoxLayout)
# IMPORTANTE: Importamos QTimer y QTime (Página 16)
from PyQt5.QtCore import Qt, QTimer, QTime 
import inst
from final_win import FinalWin 

class TestWin(QWidget):
    def __init__(self):
        super().__init__()
        self.set_appear()
        self.initUI()
        
        # --- CONFIGURACIÓN DEL TEMPORIZADOR (Página 18) ---
        self.timer = QTimer()
        self.time = QTime(0, 0, 0) # Inicializamos el objeto QTime
        
        self.connect()
        self.show()

    def set_appear(self):
        self.setWindowTitle("Prueba de Ruffier")
        self.resize(inst.win_width, inst.win_height)
        self.move(inst.win_x, inst.win_y)

    def initUI(self):
        # --- Elementos de entrada ---
        self.lbl_name = QLabel(inst.txt_name)
        self.input_name = QLineEdit()
        self.input_name.setFixedWidth(300)

        self.lbl_years = QLabel(inst.txt_years)
        self.input_years = QLineEdit()
        self.input_years.setFixedWidth(100)

        # --- Prueba 1 ---
        self.lbl_test1 = QLabel(inst.txt_test1)
        self.lbl_test1.setWordWrap(True)
        self.btn_test1 = QPushButton(inst.btn_start_test1)
        self.input_p1 = QLineEdit()
        self.input_p1.setFixedWidth(100)

        # --- Prueba 2 ---
        self.lbl_test2 = QLabel(inst.txt_test2)
        self.lbl_test2.setWordWrap(True)
        self.btn_test2 = QPushButton(inst.btn_start_test2)

        # --- Prueba 3 ---
        self.lbl_test3 = QLabel(inst.txt_test3)
        self.lbl_test3.setWordWrap(True)
        self.btn_test3 = QPushButton(inst.btn_start_test3)
        
        self.input_p2 = QLineEdit()
        self.input_p2.setFixedWidth(100)
        
        self.input_p3 = QLineEdit()
        self.input_p3.setFixedWidth(100)

        # --- Temporizador visual ---
        self.lbl_timer = QLabel("00:00:00")
        self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: black;")

        # --- Botón final ---
        self.btn_send = QPushButton(inst.txt_sendresults)

        # --- Layout (Organización) ---
        layout = QVBoxLayout()
        layout.addWidget(self.lbl_name)
        layout.addWidget(self.input_name, alignment=Qt.AlignLeft) 
        
        layout.addWidget(self.lbl_years)
        layout.addWidget(self.input_years, alignment=Qt.AlignLeft)
        
        layout.addWidget(self.lbl_test1)
        layout.addWidget(self.btn_test1, alignment=Qt.AlignLeft)
        layout.addWidget(self.input_p1, alignment=Qt.AlignLeft)
        
        layout.addWidget(self.lbl_test2)
        layout.addWidget(self.btn_test2, alignment=Qt.AlignLeft)

        layout.addWidget(self.lbl_test3)
        layout.addWidget(self.btn_test3, alignment=Qt.AlignLeft)
        
        h_layout = QHBoxLayout()
        h_layout.addWidget(self.input_p2)
        h_layout.addWidget(self.input_p3)
        h_layout.addStretch() 
        layout.addLayout(h_layout)
        
        h_timer_layout = QHBoxLayout()
        h_timer_layout.addLayout(layout) 
        h_timer_layout.addWidget(self.lbl_timer, alignment=Qt.AlignRight | Qt.AlignTop) 
        
        main_layout = QVBoxLayout()
        main_layout.addLayout(h_timer_layout)
        main_layout.addWidget(self.btn_send, alignment=Qt.AlignCenter)
        
        self.setLayout(main_layout)

    def connect(self):
        # Conectamos los botones a las funciones que inician los temporizadores
        self.btn_test1.clicked.connect(self.start_timer1)
        self.btn_test2.clicked.connect(self.start_timer2)
        self.btn_test3.clicked.connect(self.start_timer3)
        self.btn_send.clicked.connect(self.send_results)

    # --- FUNCIONES DE LOS TEMPORIZADORES ---
    # Función auxiliar para limpiar el temporizador antes de iniciar otro
    def reset_timer(self):
        self.timer.stop()
        try:
            self.timer.timeout.disconnect()
        except TypeError:
            pass # Si no había nada conectado, ignoramos el error

    def start_timer1(self):
        # Temporizador 1: 15 segundos (Página 5)
        self.reset_timer()
        self.time = QTime(0, 0, 15)
        self.lbl_timer.setText(self.time.toString("hh:mm:ss"))
        self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: black;")
        self.timer.timeout.connect(self.timer1Event)
        self.timer.start(1000)

    def timer1Event(self):
        # Se ejecuta cada 1 segundo (Página 17)
        self.time = self.time.addSecs(-1)
        self.lbl_timer.setText(self.time.toString("hh:mm:ss"))
        if self.time.toString("hh:mm:ss") == "00:00:00":
            self.timer.stop()

    def start_timer2(self):
        # Temporizador 2: 45 segundos (Página 8)
        self.reset_timer()
        self.time = QTime(0, 0, 45)
        self.lbl_timer.setText(self.time.toString("hh:mm:ss"))
        self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: black;")
        self.timer.timeout.connect(self.timer2Event)
        self.timer.start(1000)

    def timer2Event(self):
        self.time = self.time.addSecs(-1)
        self.lbl_timer.setText(self.time.toString("hh:mm:ss"))
        if self.time.toString("hh:mm:ss") == "00:00:00":
            self.timer.stop()

    def start_timer3(self):
        # Temporizador 3: 59 segundos (Página 12)
        self.reset_timer()
        self.time = QTime(0, 0, 59)
        self.lbl_timer.setText(self.time.toString("hh:mm:ss"))
        self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: green;")
        self.timer.timeout.connect(self.timer3Event)
        self.timer.start(1000)

    def timer3Event(self):
        # Lógica de colores (Página 12)
        self.time = self.time.addSecs(-1)
        self.lbl_timer.setText(self.time.toString("hh:mm:ss"))
        
        total_secs = self.time.minute() * 60 + self.time.second()
        
        # Desde 59 hasta 45: Verde
        if total_secs > 45:
            self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: green;")
        # Desde 45 hasta 15: Negro
        elif total_secs > 15:
            self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: black;")
        # Desde 15 hasta 0: Verde
        else:
            self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: green;")
            
        if self.time.toString("hh:mm:ss") == "00:00:00":
            self.timer.stop()
            self.lbl_timer.setStyleSheet("font-size: 40px; font-weight: bold; color: black;")

    def send_results(self):
        # Ocultamos esta ventana y le pasamos los datos a la ventana final
        self.hide()
        self.fw = FinalWin(
            self.input_p1.text(), 
            self.input_p2.text(), 
            self.input_p3.text(), 
            self.input_years.text(),
            self.input_name.text()
        )