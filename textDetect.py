import sys
import cv2
import pytesseract
from PyQt5.QtCore import Qt, QRect
from PyQt5.QtGui import QImage, QPixmap, QPainter, QColor
from PyQt5.QtWidgets import (
    QApplication, QLabel, QPushButton, QVBoxLayout, QHBoxLayout,
    QFileDialog, QWidget, QTextEdit
)

pytesseract.pytesseract.tesseract_cmd = r"/usr/bin/tesseract"   # Linux
# Windows example:
# pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"


class OCRApp(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("OCR Scanner with ROI & Camera Input")
        self.image = None
        self.roi_start = None
        self.roi_end = None
        self.selecting_roi = False
        self.camera_on = False

        # ---------- UI ELEMENTS ----------
        self.img_label = QLabel("Load an image or open camera")
        self.img_label.setStyleSheet("background:#ddd; border:1px solid black;")
        self.img_label.setFixedSize(640, 480)

        self.text_box = QTextEdit()
        self.text_box.setPlaceholderText("Extracted text will appear here...")

        load_btn = QPushButton("Load Image")
        load_btn.clicked.connect(self.load_image)

        ocr_btn = QPushButton("Run OCR")
        ocr_btn.clicked.connect(self.run_ocr)

        camera_btn = QPushButton("Open Camera")
        camera_btn.clicked.connect(self.open_camera)

        self.buttons = QHBoxLayout()
        self.buttons.addWidget(load_btn)
        self.buttons.addWidget(ocr_btn)
        self.buttons.addWidget(camera_btn)

        # Main layout
        layout = QVBoxLayout()
        layout.addWidget(self.img_label)
        layout.addLayout(self.buttons)
        layout.addWidget(self.text_box)

        self.setLayout(layout)

        # Timer for camera
        self.timer = cv2.VideoCapture()

    # -------------------- IMAGE DISPLAY --------------------
    def display_image(self, frame):
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb.shape
        bytes_per_line = ch * w
        qimg = QImage(rgb.data, w, h, bytes_per_line, QImage.Format_RGB888)
        self.img_label.setPixmap(QPixmap.fromImage(qimg))

    # -------------------- LOAD IMAGE --------------------
    def load_image(self):
        path, _ = QFileDialog.getOpenFileName(self, "Select Image")

        if path:
            self.image = cv2.imread(path)
            self.display_image(self.image)

    # -------------------- MOUSE EVENTS FOR ROI --------------------
    def mousePressEvent(self, event):
        if self.image is None:
            return
        if event.button() == Qt.LeftButton:
            self.selecting_roi = True
            self.roi_start = event.pos()

    def mouseMoveEvent(self, event):
        if self.selecting_roi:
            self.roi_end = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        if event.button() == Qt.LeftButton:
            self.selecting_roi = False

    # Draw ROI Rectangle
    def paintEvent(self, event):
        super().paintEvent(event)
        if self.roi_start and self.roi_end:
            painter = QPainter(self)
            painter.setPen(QColor(255, 0, 0))
            rect = QRect(self.roi_start, self.roi_end)
            painter.drawRect(rect)

    # -------------------- PERFORM OCR --------------------
    def run_ocr(self):
        if self.image is None:
            return

        img = self.image.copy()

        # OCR bounding boxes
        boxes = pytesseract.image_to_data(img, output_type=pytesseract.Output.DICT)

        # Draw bounding boxes on image
        for i in range(len(boxes['level'])):
            x, y, w, h = boxes['left'][i], boxes['top'][i], boxes['width'][i], boxes['height'][i]
            cv2.rectangle(img, (x, y), (x+w, y+h), (0,255,0), 2)

        self.display_image(img)

        # Extract text normally
        text = pytesseract.image_to_string(self.image)
        self.text_box.setText(text)

    # -------------------- CAMERA --------------------
    def open_camera(self):
        if not self.camera_on:
            self.timer = cv2.VideoCapture(0)
            self.camera_on = True
            self.update_camera()

    def update_camera(self):
        if self.camera_on:
            ret, frame = self.timer.read()
            if ret:
                self.image = frame
                self.display_image(frame)
            self.img_label.repaint()
            QTimer.singleShot(30, self.update_camera)


# -------------------- RUN APP --------------------
app = QApplication(sys.argv)
window = OCRApp()
window.show()
sys.exit(app.exec_())
