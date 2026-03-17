import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit, QPushButton,
    QVBoxLayout, QMessageBox, QMenuBar, QAction
)


class BMICalculator(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("BMI Calculator")

        # Inputs
        self.weight_label = QLabel("Weight (kg):")
        self.weight_input = QLineEdit()

        self.height_label = QLabel("Height (m):")
        self.height_input = QLineEdit()

        # Result
        self.result_label = QLabel("BMI: ")
        self.status_label = QLabel("Status: ")

        # Button
        self.button = QPushButton("Calculate BMI")
        self.button.clicked.connect(self.calculate_bmi)

        # Layout
        layout = QVBoxLayout()
        layout.setMenuBar(self.create_menu())

        layout.addWidget(self.weight_label)
        layout.addWidget(self.weight_input)
        layout.addWidget(self.height_label)
        layout.addWidget(self.height_input)
        layout.addWidget(self.button)
        layout.addWidget(self.result_label)
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def create_menu(self):
        menubar = QMenuBar()

        file_menu = menubar.addMenu("File")

        clear_action = QAction("Clear", self)
        clear_action.triggered.connect(self.clear_fields)

        exit_action = QAction("Exit", self)
        exit_action.triggered.connect(self.close)

        file_menu.addAction(clear_action)
        file_menu.addAction(exit_action)

        help_menu = menubar.addMenu("Help")

        help_action = QAction("How to use", self)
        help_action.triggered.connect(self.show_help)

        help_menu.addAction(help_action)

        return menubar

    def calculate_bmi(self):
        try:
            weight = float(self.weight_input.text())
            height = float(self.height_input.text())

            bmi = weight / (height ** 2)

            self.result_label.setText(f"BMI: {bmi:.2f}")
            self.status_label.setText(f"Status: {self.get_status(bmi)}")

        except:
            QMessageBox.warning(self, "Error", "Enter valid numbers!")

    def get_status(self, bmi):
        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"

    def clear_fields(self):
        self.weight_input.clear()
        self.height_input.clear()
        self.result_label.setText("BMI: ")
        self.status_label.setText("Status: ")

    def show_help(self):
        QMessageBox.information(
            self,
            "Help",
            "Enter your weight (kg) and height (m), then click 'Calculate BMI'."
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BMICalculator()
    window.show()
    sys.exit(app.exec_())