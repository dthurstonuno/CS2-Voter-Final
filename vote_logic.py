from PyQt6.QtWidgets import *
from Voters import *
import csv
import os

class Logic(QMainWindow, Ui_VotingApp):
    
    def __init__(self):
        """
        Method to initialize the voting app, no return value.
        """
        super().__init__()
        self.setupUi(self)
        
        self.submit_button.clicked.connect(self.pressed)
        
    def pressed(self):
        """
        Method to check voter id, if an option is selected, then save and reset the form if data is correct, no return value.
        """
        vote_id = self.id_input.text()
        try:
            vote_id = int(vote_id)
            if vote_id <= 0:
                raise ValueError("ID must be a positive intiger")
        except ValueError:
            self.warning_label.setText("<span style=\"color:#ff0000;\">Invalid ID</span>")
            return 0
        else:
            candidate = ""
            if self.radio_1.isChecked() == True:
                candidate = "John"
            elif self.radio_2.isChecked() == True:
                candidate = "Jane"
            else:
                self.warning_label.setText("<span style=\"color:#ffff00;\">Select a Candidate</span>")
                return 0
            with open('vote_data.csv', 'a', newline='') as output_csv_file:
                data = csv.writer(output_csv_file)
                with open('vote_data.csv', 'r', newline='') as r:
                    info = csv.reader(r)
                    if os.path.getsize('vote_data.csv') == 0:
                        data.writerow(["ID", "Candidate"])
                    for i in info:
                        if str(vote_id) == i[0]:
                            self.warning_label.setText("<span style=\"color:#ff6400;\">Already Voted</span>")
                            return 0
                data.writerow([vote_id, candidate])
                self.radio_1.setAutoExclusive(False)
                self.radio_1.setChecked(False)
                self.radio_1.setAutoExclusive(True)
                self.radio_2.setAutoExclusive(False)
                self.radio_2.setChecked(False)
                self.radio_2.setAutoExclusive(True)
                self.id_input.clear()
                self.warning_label.setText("<span style=\"color:#000000;\">Thanks for voting</span>")
                
                