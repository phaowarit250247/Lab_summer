import sys
from PySide6.QtWidgets import (QApplication, QWidget, QGridLayout, 
                             QPushButton)
from PySide6.QtCore import Qt

class CalculatorGUI(QWidget):
    def __init__(self):
        super().__init__()

        # 1. ตั้งค่าหน้าต่างโปรแกรม
        self.setWindowTitle("Calculator with GridBox")
        self.setFixedSize(450, 350) 
        self.setStyleSheet("background-color: #c0c0c0;") # สีพื้นหลังเทาตามรูป

        # 2. สร้าง QGridLayout และตั้งชื่อว่า gridbox ตามโจทย์
        gridbox = QGridLayout()
        gridbox.setSpacing(8) # ระยะห่างระหว่างปุ่ม
        gridbox.setContentsMargins(15, 15, 15, 15)

        # 3. กำหนดสไตล์ของปุ่ม
        button_style = """
            QPushButton {
                background-color: #e0e0e0;
                border: 1px solid #777;
                border-radius: 4px;
                font-size: 14px;
                font-weight: bold;
                min-height: 40px;
            }
            QPushButton:pressed {
                background-color: #aaaaaa;
            }
        """

        # 4. สร้างปุ่มและใส่ลงใน gridbox (แถว, คอลัมน์)
        
        # รายชื่อปุ่มและตำแหน่ง (Text, Row, Column)
        buttons = [
            ('Cls', 0, 0), ('Bck', 0, 1), ('Close', 0, 3),
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
        ]

        for text, row, col in buttons:
            button = QPushButton(text)
            button.setStyleSheet(button_style)
            
            # ถ้าเป็นปุ่ม Close ให้เชื่อมฟังก์ชันปิดโปรแกรม
            if text == 'Close':
                button.clicked.connect(self.close)
            
            # เพิ่มเข้าไปใน gridbox
            gridbox.addWidget(button, row, col)

        # 5. นำ gridbox ไปใช้งานในหน้าต่างหลัก
        self.setLayout(gridbox)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = CalculatorGUI()
    window.show()
    sys.exit(app.exec())