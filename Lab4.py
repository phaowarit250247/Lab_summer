import sys
from PySide6.QtWidgets import (QApplication, QWidget, QGridLayout, 
                             QPushButton, QLineEdit, QVBoxLayout, QHBoxLayout, QFrame, QLabel)
from PySide6.QtCore import Qt
from PySide6.QtGui import QFont

class CalculatorGUI(QWidget):
    def __init__(self):
        super().__init__()

        # ตั้งค่าหน้าต่างโปรแกรม
        self.setWindowTitle("Calculator")
        self.setFixedSize(500, 550)
        self.setStyleSheet("background-color: #2d2d2d;")
        
        # ตัวแปรสำหรับคำนวณ
        self.current_number = ""
        self.current_operator = ""
        self.first_number = None
        self.waiting_for_operand = False
        self.memory = 0
        
        # Layout หลัก
        main_layout = QVBoxLayout()
        main_layout.setSpacing(10)
        main_layout.setContentsMargins(15, 15, 15, 15)
        
        # ช่องแสดงผล
        self.display = QLineEdit()
        self.display.setAlignment(Qt.AlignRight)
        self.display.setReadOnly(True)
        self.display.setFont(QFont("Segoe UI", 32, QFont.Bold))
        self.display.setStyleSheet("""
            QLineEdit {
                background-color: #1e1e1e;
                color: #ffffff;
                border: none;
                border-radius: 10px;
                padding: 20px 15px;
                margin-bottom: 15px;
            }
        """)
        self.display.setText("0")
        main_layout.addWidget(self.display)
        
        # สร้าง Layout สำหรับปุ่มทั้งหมด (7x5)
        grid = QGridLayout()
        grid.setSpacing(8)
        
        # กำหนดสไตล์ปุ่มต่างๆ
        button_style_num = """
            QPushButton {
                background-color: #3d3d3d;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 18px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #4d4d4d;
            }
            QPushButton:pressed {
                background-color: #2d2d2d;
            }
        """
        
        button_style_op = """
            QPushButton {
                background-color: #f39c12;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 20px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #e67e22;
            }
            QPushButton:pressed {
                background-color: #d35400;
            }
        """
        
        button_style_mem = """
            QPushButton {
                background-color: #555555;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 14px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #666666;
            }
            QPushButton:pressed {
                background-color: #444444;
            }
        """
        
        button_style_func = """
            QPushButton {
                background-color: #2980b9;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 16px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #3498db;
            }
            QPushButton:pressed {
                background-color: #1f618d;
            }
        """
        
        button_style_eq = """
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                border-radius: 8px;
                font-size: 22px;
                font-weight: bold;
                padding: 15px;
            }
            QPushButton:hover {
                background-color: #2ecc71;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
        """
        
        # สร้างปุ่มทั้งหมดตามรูป
        
        # แถวที่ 0: Backspace, Clear, Clear All
        btn_backspace = QPushButton("⌫")
        btn_clear = QPushButton("C")
        btn_clear_all = QPushButton("CE")
        
        btn_backspace.setStyleSheet(button_style_func)
        btn_clear.setStyleSheet(button_style_func)
        btn_clear_all.setStyleSheet(button_style_func)
        
        btn_backspace.clicked.connect(self.backspace)
        btn_clear.clicked.connect(self.clear_entry)
        btn_clear_all.clicked.connect(self.clear_all)
        
        grid.addWidget(btn_backspace, 0, 0)
        grid.addWidget(btn_clear, 0, 1)
        grid.addWidget(btn_clear_all, 0, 2)
        
        # แถวที่ 0 เพิ่มปุ่มว่างให้ตรงกับเลย์เอาต์ 5 คอลัมน์
        empty1 = QLabel()
        empty2 = QLabel()
        grid.addWidget(empty1, 0, 3)
        grid.addWidget(empty2, 0, 4)
        
        # แถวที่ 1: MC, 7, 8, 9, +, √
        btn_mc = QPushButton("MC")
        btn_7 = QPushButton("7")
        btn_8 = QPushButton("8")
        btn_9 = QPushButton("9")
        btn_plus = QPushButton("+")
        btn_sqrt = QPushButton("√")
        
        btn_mc.setStyleSheet(button_style_mem)
        btn_7.setStyleSheet(button_style_num)
        btn_8.setStyleSheet(button_style_num)
        btn_9.setStyleSheet(button_style_num)
        btn_plus.setStyleSheet(button_style_op)
        btn_sqrt.setStyleSheet(button_style_func)
        
        btn_mc.clicked.connect(self.memory_clear)
        btn_7.clicked.connect(lambda: self.number_clicked("7"))
        btn_8.clicked.connect(lambda: self.number_clicked("8"))
        btn_9.clicked.connect(lambda: self.number_clicked("9"))
        btn_plus.clicked.connect(lambda: self.operator_clicked("+"))
        btn_sqrt.clicked.connect(self.square_root)
        
        grid.addWidget(btn_mc, 1, 0)
        grid.addWidget(btn_7, 1, 1)
        grid.addWidget(btn_8, 1, 2)
        grid.addWidget(btn_9, 1, 3)
        grid.addWidget(btn_plus, 1, 4)
        grid.addWidget(btn_sqrt, 1, 5)
        
        # แถวที่ 2: MR, 4, 5, 6, ×, x²
        btn_mr = QPushButton("MR")
        btn_4 = QPushButton("4")
        btn_5 = QPushButton("5")
        btn_6 = QPushButton("6")
        btn_multiply = QPushButton("×")
        btn_square = QPushButton("x²")
        
        btn_mr.setStyleSheet(button_style_mem)
        btn_4.setStyleSheet(button_style_num)
        btn_5.setStyleSheet(button_style_num)
        btn_6.setStyleSheet(button_style_num)
        btn_multiply.setStyleSheet(button_style_op)
        btn_square.setStyleSheet(button_style_func)
        
        btn_mr.clicked.connect(self.memory_recall)
        btn_4.clicked.connect(lambda: self.number_clicked("4"))
        btn_5.clicked.connect(lambda: self.number_clicked("5"))
        btn_6.clicked.connect(lambda: self.number_clicked("6"))
        btn_multiply.clicked.connect(lambda: self.operator_clicked("*"))
        btn_square.clicked.connect(self.square)
        
        grid.addWidget(btn_mr, 2, 0)
        grid.addWidget(btn_4, 2, 1)
        grid.addWidget(btn_5, 2, 2)
        grid.addWidget(btn_6, 2, 3)
        grid.addWidget(btn_multiply, 2, 4)
        grid.addWidget(btn_square, 2, 5)
        
        # แถวที่ 3: MS, 1, 2, 3, -, 1/x
        btn_ms = QPushButton("MS")
        btn_1 = QPushButton("1")
        btn_2 = QPushButton("2")
        btn_3 = QPushButton("3")
        btn_minus = QPushButton("-")
        btn_inverse = QPushButton("1/x")
        
        btn_ms.setStyleSheet(button_style_mem)
        btn_1.setStyleSheet(button_style_num)
        btn_2.setStyleSheet(button_style_num)
        btn_3.setStyleSheet(button_style_num)
        btn_minus.setStyleSheet(button_style_op)
        btn_inverse.setStyleSheet(button_style_func)
        
        btn_ms.clicked.connect(self.memory_store)
        btn_1.clicked.connect(lambda: self.number_clicked("1"))
        btn_2.clicked.connect(lambda: self.number_clicked("2"))
        btn_3.clicked.connect(lambda: self.number_clicked("3"))
        btn_minus.clicked.connect(lambda: self.operator_clicked("-"))
        btn_inverse.clicked.connect(self.inverse)
        
        grid.addWidget(btn_ms, 3, 0)
        grid.addWidget(btn_1, 3, 1)
        grid.addWidget(btn_2, 3, 2)
        grid.addWidget(btn_3, 3, 3)
        grid.addWidget(btn_minus, 3, 4)
        grid.addWidget(btn_inverse, 3, 5)
        
        # แถวที่ 4: M+, 0, ., ±, = (ใช้ + แทน ÷)
        btn_m_plus = QPushButton("M+")
        btn_0 = QPushButton("0")
        btn_dot = QPushButton(".")
        btn_plus_minus = QPushButton("±")
        btn_equals = QPushButton("=")
        
        btn_m_plus.setStyleSheet(button_style_mem)
        btn_0.setStyleSheet(button_style_num)
        btn_dot.setStyleSheet(button_style_num)
        btn_plus_minus.setStyleSheet(button_style_func)
        btn_equals.setStyleSheet(button_style_eq)
        
        btn_m_plus.clicked.connect(self.memory_add)
        btn_0.clicked.connect(lambda: self.number_clicked("0"))
        btn_dot.clicked.connect(lambda: self.number_clicked("."))
        btn_plus_minus.clicked.connect(self.negate)
        btn_equals.clicked.connect(self.calculate_result)
        
        grid.addWidget(btn_m_plus, 4, 0)
        grid.addWidget(btn_0, 4, 1)
        grid.addWidget(btn_dot, 4, 2)
        grid.addWidget(btn_plus_minus, 4, 3)
        grid.addWidget(btn_equals, 4, 4)
        
        # ปรับขนาดคอลัมน์
        for i in range(6):
            grid.setColumnStretch(i, 1)
        
        main_layout.addLayout(grid)
        self.setLayout(main_layout)
    
    def number_clicked(self, value):
        """เมื่อกดตัวเลข"""
        if self.waiting_for_operand:
            self.current_number = ""
            self.waiting_for_operand = False
        
        if value == "." and "." in self.current_number:
            return
        
        self.current_number += value
        self.update_display()
    
    def operator_clicked(self, operator):
        """เมื่อกดเครื่องหมาย + - ×"""
        if self.current_number:
            if self.first_number is None:
                self.first_number = float(self.current_number)
            elif self.current_operator:
                self.calculate_result()
                self.first_number = float(self.display.text())
            
            self.current_operator = operator
            self.waiting_for_operand = True
            self.current_number = ""
    
    def calculate_result(self):
        """คำนวณผลลัพธ์"""
        if self.first_number is not None and self.current_number and self.current_operator:
            try:
                second_number = float(self.current_number)
                
                if self.current_operator == "+":
                    result = self.first_number + second_number
                elif self.current_operator == "-":
                    result = self.first_number - second_number
                elif self.current_operator == "*":
                    result = self.first_number * second_number
                else:
                    return
                
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                
                self.display.setText(str(result))
                self.first_number = result
                self.current_number = ""
                self.current_operator = ""
                self.waiting_for_operand = True
                
            except Exception:
                self.display.setText("Error")
                self.clear_all()
    
    def clear_entry(self):
        """ล้างตัวเลขปัจจุบัน (C)"""
        self.current_number = ""
        self.update_display()
    
    def clear_all(self):
        """ล้างทั้งหมด (CE)"""
        self.current_number = ""
        self.current_operator = ""
        self.first_number = None
        self.waiting_for_operand = False
        self.display.setText("0")
    
    def backspace(self):
        """ลบทีละตัว (⌫)"""
        if len(self.current_number) > 0:
            self.current_number = self.current_number[:-1]
            if not self.current_number:
                self.display.setText("0")
                self.waiting_for_operand = False
            else:
                self.update_display()
    
    def square_root(self):
        """รากที่สอง"""
        try:
            val = float(self.display.text())
            if val < 0:
                self.display.setText("Error")
            else:
                result = val ** 0.5
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                self.display.setText(str(result))
                self.first_number = result
                self.current_number = str(result)
        except:
            self.display.setText("Error")
    
    def square(self):
        """ยกกำลังสอง"""
        try:
            val = float(self.display.text())
            result = val * val
            if result == int(result):
                result = int(result)
            else:
                result = round(result, 10)
            self.display.setText(str(result))
            self.first_number = result
            self.current_number = str(result)
        except:
            self.display.setText("Error")
    
    def inverse(self):
        """1/x"""
        try:
            val = float(self.display.text())
            if val == 0:
                self.display.setText("Error")
            else:
                result = 1 / val
                if result == int(result):
                    result = int(result)
                else:
                    result = round(result, 10)
                self.display.setText(str(result))
                self.first_number = result
                self.current_number = str(result)
        except:
            self.display.setText("Error")
    
    def negate(self):
        """เปลี่ยนเครื่องหมาย ±"""
        try:
            val = float(self.display.text())
            result = -val
            if result == int(result):
                result = int(result)
            self.display.setText(str(result))
            self.current_number = str(result)
        except:
            pass
    
    def memory_store(self):
        """MS: เก็บค่าใน memory"""
        try:
            self.memory = float(self.display.text())
        except:
            pass
    
    def memory_recall(self):
        """MR: เรียกค่า memory"""
        self.current_number = str(self.memory)
        self.update_display()
        self.waiting_for_operand = False
    
    def memory_clear(self):
        """MC: ล้าง memory"""
        self.memory = 0
    
    def memory_add(self):
        """M+: บวกค่าเข้ากับ memory"""
        try:
            self.memory += float(self.display.text())
        except:
            pass
    
    def update_display(self):
        """อัปเดตหน้าจอ"""
        if self.current_number == "":
            self.display.setText("0")
        else:
            self.display.setText(self.current_number)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = CalculatorGUI()
    window.show()
    sys.exit(app.exec())