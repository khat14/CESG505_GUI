from PyQt6.QtWidgets import QFrame, QLabel, QLineEdit, QGridLayout, QPushButton, QTextBrowser, QComboBox
from datetime import date

class CardApp(QFrame):

    def __init__(self):
        super().__init__()
        self.initUI()
        self.set_defaults()
        self.show()

    def initUI(self):

        self.resize(500, 300)
        self.move(300, 200)

        self.setWindowTitle('Business Card App')

        # add objects
        lyt = QGridLayout(self)

        # .. first row
        LB_name = QLabel("Name:")
        lyt.addWidget(LB_name, 0, 0)

        self.LE_name = QLineEdit()
        lyt.addWidget(self.LE_name, 0, 1)

        # .. second row
        LB_address = QLabel("Address:")
        lyt.addWidget(LB_address, 1, 0)

        self.LE_address = QLineEdit()
        lyt.addWidget(self.LE_address, 1, 1)

        # .. third row
        LB_city = QLabel("City:")
        lyt.addWidget(LB_city, 2, 0)

        self.LE_city = QLineEdit()
        lyt.addWidget(self.LE_city, 2, 1)

        # .. forth row
        LB_zip = QLabel("ZIP:")
        lyt.addWidget(LB_zip, 3, 0)

        self.LE_zip = QLineEdit()
        lyt.addWidget(self.LE_zip, 3, 1)

        # .. fifth row
        LB_phone = QLabel("Phone:")
        lyt.addWidget(LB_phone, 4, 0)

        self.LE_phone = QLineEdit()
        lyt.addWidget(self.LE_phone, 4, 1)

        # .. sixth row
        LB_email = QLabel("Email:")
        lyt.addWidget(LB_email, 5, 0)

        self.LE_email = QLineEdit()
        lyt.addWidget(self.LE_email, 5, 1)

        # .. seventh row
        LB_year = QLabel("Birth Year:")
        lyt.addWidget(LB_year, 6, 0)

        self.CB_year = QComboBox()
        lyt.addWidget(self.CB_year, 6, 1)

        for year in range(1900, 2027):
            self.CB_year.addItem(str(year))

        # .. eighth row
        LB_month = QLabel("Birth Month:")
        lyt.addWidget(LB_month, 7, 0)

        self.CB_month = QComboBox()
        lyt.addWidget(self.CB_month, 7, 1)

        for month in range(1, 13):
            self.CB_month.addItem(str(month))

        # .. ninth row
        LB_day = QLabel("Birth Day:")
        lyt.addWidget(LB_day, 8, 0)

        self.CB_day = QComboBox()
        lyt.addWidget(self.CB_day, 8, 1)

        for day in range(1, 32):
            self.CB_day.addItem(str(day))

        # add a viewer
        self.viewer = QTextBrowser()
        lyt.addWidget(self.viewer, 0, 2, 10, 1)

        # print button
        PB_print = QPushButton("Print")
        lyt.addWidget(PB_print, 9, 0, 1, 2)

        PB_print.clicked.connect(self.on_print_clicked)
        self.LE_name.textEdited.connect(self.on_print_clicked)
        self.LE_address.textEdited.connect(self.on_print_clicked)
        self.LE_city.textEdited.connect(self.on_print_clicked)
        self.LE_zip.textEdited.connect(self.on_print_clicked)
        self.LE_phone.editingFinished.connect(self.on_print_clicked)
        self.LE_email.textEdited.connect(self.on_print_clicked)
        self.CB_year.currentIndexChanged.connect(self.on_print_clicked)
        self.CB_month.currentIndexChanged.connect(self.on_print_clicked)
        self.CB_day.currentIndexChanged.connect(self.on_print_clicked)

    def set_defaults(self):
        pass

    def on_print_clicked(self):
        # print("print button clicked")
        name = self.LE_name.text()
        address = self.LE_address.text()
        city = self.LE_city.text()
        zip = self.LE_zip.text()
        phone = self.LE_phone.text()
        email = self.LE_email.text()
        year = int(self.CB_year.currentText())
        month = int(self.CB_month.currentText())
        day = int(self.CB_day.currentText())

        # calculate age
        today = date.today()

        try:
            DOB = date(year, month, day)
            age = today.year - DOB.year

            if (today.month, today.day) < (DOB.month, DOB.day):
                age = age - 1

            if DOB > today:
                age = "Invalid DOB"

        except ValueError:
            age = "Invalid DOB"

        card = f"""
        Name:    {name}
        Address: {address}
        City:    {city}, {zip}
        Phone:   {phone}
        Email:   {email}
        Age:     {age}
        """
        # print(card)
        self.viewer.setText(card)
