#https://github.com/24psherman/A8
import math

from PyQt6.QtGui import *
from PyQt6.QtWidgets import *
from PyQt6.QtCore import *

def load_sprite(sprite_folder_name, number_of_frames):
    frames = []
    if number_of_frames <= 1:
        padding = 1
    else:
        padding = max(1, math.ceil(math.log(number_of_frames, 10)))
    for frame in range(number_of_frames):
        file_name = f"{sprite_folder_name}/sprite_{str(frame).rjust(padding, '0')}.png"
        frames.append(QPixmap(file_name))

    return frames

class SpritePreview(QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sprite Animation Preview")
        
        self.num_frames = 21
        self.frames = load_sprite('spriteImages',self.num_frames)
        self.current_frame = 0

        self.timer = QTimer()
        self.timer.timeout.connect(self.next_frame)

        self.setupUI()
        self.setup_menu()

    def setupUI(self):
        central_widget = QWidget()
        main_layout = QVBoxLayout()

        top_layout = QHBoxLayout()

        self.image_label = QLabel()
        self.image_label.setPixmap(self.frames[0])

        self.slider = QSlider(Qt.Orientation.Vertical)
        self.slider.setMinimum(1)
        self.slider.setMaximum(100)
        self.slider.setValue(1)
        self.slider.setTickPosition(QSlider.TickPosition.TicksRight)
        self.slider.setTickInterval(10)
        self.slider.valueChanged.connect(self.update_fps)

        top_layout.addWidget(self.image_label)
        top_layout.addWidget(self.slider)

        fps_layout = QHBoxLayout()
        self.fps_text_label = QLabel("Frames per second")
        self.fps_value_label = QLabel("1")
        fps_layout.addWidget(self.fps_text_label)
        fps_layout.addWidget(self.fps_value_label)
        fps_layout.addStretch()

        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.clicked.connect(self.toggle_animation)

        main_layout.addLayout(top_layout)
        main_layout.addLayout(fps_layout)
        main_layout.addWidget(self.start_stop_button)

        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

    def setup_menu(self):
        menu_bar = self.menuBar()
        menu_bar.setNativeMenuBar(False)

        file_menu = menu_bar.addMenu("File")

        pause_action = QAction("Pause", self)
        exit_action = QAction("Exit", self)

        pause_action.triggered.connect(self.pause_animation)
        exit_action.triggered.connect(self.exit_program)

        file_menu.addAction(pause_action)
        file_menu.addAction(exit_action)

    def update_fps(self, value):
        self.fps_value_label.setText(str(value))

        if self.timer.isActive():
            delay_in_ms = int(1000 / value)
            self.timer.start(delay_in_ms)

    def toggle_animation(self):
        if self.start_stop_button.text() == "Start":
            fps = self.slider.value()
            delay_in_ms = int(1000 / fps)
            self.timer.start(delay_in_ms)
            self.start_stop_button.setText("Stop")
        else:
            self.timer.stop()
            self.start_stop_button.setText("Start")

    def pause_animation(self):
        self.timer.stop()
        self.start_stop_button.setText("Start")

    def exit_program(self):
        self.timer.stop()
        self.close()

    def next_frame(self):
        self.current_frame += 1

        if self.current_frame >= self.num_frames:
            self.current_frame = 0

        self.image_label.setPixmap(self.frames[self.current_frame])



def main():
    app = QApplication([])
    # Create our custom application
    window = SpritePreview()
    # And show it
    window.show()
    app.exec()


if __name__ == "__main__":
    main()
