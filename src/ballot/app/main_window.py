import csv
import os

from PyQt6.QtWidgets import QMainWindow

from domain.ballot import Ballot
from domain.voter import Voter
from ui.ballot import Ui_MainWindow

class App(QMainWindow, Ui_MainWindow):
    """
    An instance of the Ballot App.
    """

    GOVERNOR_PATH: str = os.path.join("db", "governor.csv")
    LB_PATH: str = os.path.join("db", "lb2370.csv")

    def __init__(self) -> None:
        """
        Initializes the app.
        """
        super().__init__()
        self.setupUi(self)

        self.submitButton.clicked.connect(lambda: self.submit())
        self.update_results()

    def submit(self) -> None:
        """
        Submit a single ballot.
        """

        id = self.voterIDEntry.text()

        if id == "":
            self.errorLabel.setText("Please enter voter ID.")
            return

        try:
            int(id)
        except ValueError:
            self.errorLabel.setText("ID must be a number.")
            return

        if len(id) != 8:
            self.errorLabel.setText("ID must be 8 numbers.")
            return
        
        voter: Voter | None = self.get_voter(id)

        if not voter:
            self.errorLabel.setText("ID not found in database.")
            return
        
        governor_vote: str = ""

        match self.governorButtonGroup.checkedButton():
            case self.ronaldButton:
                governor_vote = "Ronald McDonald"
            case self.geraldButton:
                governor_vote = "Gerald"
            case self.beeboButton:
                governor_vote = "Beebo Shormer"
            case _:
                self.errorLabel.setText("Please select a vote for governor.")
                return
        
        lb_vote: str = ""

        match self.lbButtonGroup.checkedButton():
            case self.forButton:
                lb_vote = "For"
            case self.againstButton:
                lb_vote = "Against"
            case _:
                self.errorLabel.setText("Please select a vote for LB2370.")
                return
        
        if not self.check_vote(voter):
            self.errorLabel.setText("You have already voted.")
            return

        ballot: Ballot = Ballot(voter, governor_vote, lb_vote)
        
        self.errorLabel.setText("")

        self.cast_vote(ballot)
        self.update_results()
    
    def get_voter(self, id: int) -> Voter | None:
        """
        Get a voter object based on their voter ID.

        :param id: The voter's ID
        :type id: int
        :return: A valid voter or None if none is found
        :rtype: Voter | None
        """
        
        voters_path = os.path.join("db", "voters.csv")

        with open(voters_path, 'r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            header = next(reader)
            for row in reader:
                if str(id) in row[2]:
                    return Voter(row[0], row[1], int(row[2]))
        return None

    def check_vote(self, voter: Voter) -> bool:
        """
        Ensure a voter has not already voted.

        :param voter: The voter to check.
        :type voter: Voter
        :return: A boolean representing whether the voter has voted or not.
        :rtype: bool
        """
        with open(self.GOVERNOR_PATH, 'r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                if str(voter.id) in row[0]:
                    return False
        
        with open(self.LB_PATH, 'r', newline='', encoding='utf-8') as file:
            reader = csv.reader(file)
            for row in reader:
                if str(voter.id) in row[0]:
                    return False
        return True

    def cast_vote(self, ballot: Ballot) -> None:
        """
        Submit a valid ballot and write information to relevant CSV files.

        :param ballot: A valid ballot.
        :type ballot: Ballot
        """
        governor_row = [f"{ballot.voter.id:08d}", ballot.governor_vote]
        lb_row = [f"{ballot.voter.id:08d}", ballot.lb2370_vote]

        with open(self.GOVERNOR_PATH, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(governor_row)

        with open(self.LB_PATH, "a", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(lb_row)
    
    def update_results(self) -> None:
        """
        Update the results tab of the App.
        """
        governor_results: dict[str, int] = {
            "Ronald McDonald": 0,
            "Gerald": 0,
            "Beebo Shormer": 0,
        }

        lb_results: dict[str, int] = {
            "For": 0,
            "Against": 0
        }

        with open(self.GOVERNOR_PATH, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                governor_results[row[1]] += 1

        with open(self.LB_PATH, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)
            next(reader)
            for row in reader:
                lb_results[row[1]] += 1
        
        governor_total: int = sum(governor_results.values())
        lb_total: int = sum(lb_results.values())

        self.ronaldPercentLabel.setText(f"{(governor_results['Ronald McDonald'] / governor_total) * 100:.02f}%")
        self.geraldPercentLabel.setText(f"{(governor_results['Gerald'] / governor_total) * 100:.02f}%")
        self.beeboPercentLabel.setText(f"{(governor_results['Beebo Shormer'] / governor_total) * 100:.02f}%")

        self.forPercentLabel.setText(f"{(lb_results['For'] / lb_total) * 100:.02f}%")
        self.againstPercentLabel.setText(f"{(lb_results['Against'] / lb_total) * 100:.02f}%")