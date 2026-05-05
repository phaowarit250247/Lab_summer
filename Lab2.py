import sys
from PySide6.QtWidgets import (QApplication, QWidget, QGridLayout, 
                             QPushButton, QMessageBox)
from PySide6.QtCore import Qt

class GridBoxWindow(QWidget):
    def __init__(self):
        super().__init__()

        # 1. ตั้งค่าหน้าต่างโปรแกรม
        self.setWindowTitle("GridBox Example")
        self.setMinimumSize(350, 250) # เพิ่มความสูงหน้าต่างเพื่อให้เห็นการขยับลงชัดเจน
        self.setStyleSheet("background-color: #f0f0f0;")

        # 2. สร้าง QGridLayout
        gridbox = QGridLayout()
        
        # 3. สร้างปุ่ม OK และ Cancel
        self.btn_ok = QPushButton("OK")
        self.btn_ok.setMinimumHeight(45)
        self.btn_ok.clicked.connect(self.show_message)

        self.btn_cancel = QPushButton("Cancel")
        self.btn_cancel.setMinimumHeight(45)
        self.btn_cancel.clicked.connect(self.close)

        # 4. การจัดวางปุ่ม
        # เราจะวางปุ่มไว้ที่ แถวที่ 1 (แทนที่จะเป็นแถว 0)
        gridbox.addWidget(self.btn_ok, 1, 0)
        gridbox.addWidget(self.btn_cancel, 1, 1)

        # --- ส่วนสำคัญที่ทำให้ปุ่มขยับลงด้านล่าง ---
        # กำหนดให้ แถวที่ 0 (แถวบนสุดที่ว่างอยู่) ยืดตัวออก (Stretch) 
        # เพื่อผลักแถวที่ 1 (แถวที่มีปุ่ม) ให้ตกลงไปด้านล่างสุด
        gridbox.setRowStretch(0, 1) 
        
        # ปรับระยะขอบ (Margins) ให้ดูสวยงาม
        gridbox.setContentsMargins(20, 20, 20, 20)
        gridbox.setSpacing(15)

        # 5. นำ Layout ไปใช้
        self.setLayout(gridbox)

    def show_message(self):
        msg = QMessageBox(self)
        msg.setWindowTitle("แจ้งเตือน")
        msg.setText("คุณได้กดปุ่ม OK เรียบร้อยแล้ว")
        msg.setIcon(QMessageBox.Information)
        msg.exec()

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = GridBoxWindow()
    window.show()
    sys.exit(app.exec())