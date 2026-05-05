import sys
from PySide6.QtWidgets import (QApplication, QWidget, QFormLayout, 
                             QLineEdit, QTextEdit, QLabel, QVBoxLayout)

class MyWindow(QWidget):
    def __init__(self):
        super().__init__()

        # 1. ตั้งค่าหน้าต่างโปรแกรมเบื้องต้น
        self.setWindowTitle("Title") # ค่าเริ่มต้นของ Title Bar
        self.resize(400, 300)

        # 2. สร้าง Layout หลักแบบ Vertical (บนลงล่าง)
        main_layout = QVBoxLayout()

        # 3. สร้าง FormLayout สำหรับส่วนบน (Title และ Author)
        form_layout = QFormLayout()

        # ช่องกรอก Title
        self.title_input = QLineEdit()
        self.title_input.setPlaceholderText("พิมพ์ชื่อเรื่องที่นี่...")
        # เมื่อข้อความเปลี่ยน ให้ไปเรียกฟังก์ชัน update_window_title
        self.title_input.textChanged.connect(self.update_window_title)

        # ช่องกรอก Author
        self.author_input = QLineEdit()
        self.author_input.setPlaceholderText("พิมพ์ชื่อผู้เขียนที่นี่...")
        # เมื่อข้อความเปลี่ยน ให้ไปเรียกฟังก์ชัน update_review_text
        self.author_input.textChanged.connect(self.update_review_text)

        form_layout.addRow("Title:", self.title_input)
        form_layout.addRow("Author:", self.author_input)

        # 4. ส่วนแสดงผล Review (ใช้ QTextEdit)
        self.review_label = QLabel("Review:")
        self.review_display = QTextEdit()
        self.review_display.setReadOnly(True) # ให้แสดงผลอย่างเดียว พิมพ์ทับไม่ได้
        self.review_display.setStyleSheet("background-color: #f9f9f9;")

        # 5. เพิ่มทุกอย่างลงใน Main Layout
        main_layout.addLayout(form_layout)
        main_layout.addWidget(self.review_label)
        main_layout.addWidget(self.review_display)

        self.setLayout(main_layout)

    # ฟังก์ชันที่ 1: เปลี่ยนชื่อบน Window Title Bar
    def update_window_title(self, text):
        if text.strip() == "":
            self.setWindowTitle("Title") # ถ้าว่างให้กลับเป็นค่าเริ่มต้น
        else:
            self.setWindowTitle(text)

    # ฟังก์ชันที่ 2: เปลี่ยนข้อความในช่อง Review
    def update_review_text(self, text):
        self.review_display.setText(text)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec())