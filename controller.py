from gui import Ui_MainWindow
import csv
from PyQt6 import QtWidgets
from logic import *


class Grader(QtWidgets.QMainWindow, Ui_MainWindow):
#https://doc.qt.io/qtforpython-6/tutorials/basictutorial/uifiles.html
#https://doc.qt.io/qtforpython-6/tutorials/basictutorial/signals_and_slots.html#tutorial-signals-and-slots
    def __init__(self) -> None:
        """Initializes the program"""
        super().__init__()
        self.setupUi(self)

        self._scorebox = [
            (self.score1_label, self.score1_text),
            (self.score2_label, self.score2_text),
            (self.score3_label, self.score3_text),
            (self.score4_label, self.score4_text),
        ]

        self._update_score_boxes(0)
        self.attempt_text.textChanged.connect(self._change_attempts)
        self.submit_button.clicked.connect(self._submit)

#https://doc.qt.io/qtforpython-6/tutorials/basictutorial/widgetstyling.html#tutorial-widgetstyling
#https://forum.qt.io/topic/104067/how-to-change-color-of-user-text-in-
#https://www.youtube.com/watch?v=543g1CurFFo
#Assistance from Professor
    def error_message(self, message: str) -> None:
        """Displays an error message"""
        self.label_message.setStyleSheet('color: red')
        self.label_message.setText(message)

    def submission_message(self, text: str) -> None:
        """Displays submission message"""
        self.label_message.setStyleSheet('color: green')
        self.label_message.setText(text)

    def _update_score_boxes(self, tests: int) -> None:
        """Attempts, hides the score box"""
#https://doc.qt.io/qtforpython-6/examples/example_widgets_itemviews_address_book.html
        for box_count in range(len(self._scorebox)):
            label = self._scorebox[box_count][0]
            score_text = self._scorebox[box_count][1]
            if box_count < tests:
                label.show()
                score_text.show()
            else:
                label.hide()
                score_text.hide()
                score_text.clear()

    def csv_upload(self, name: str, attempts: int, scores: list[int], best_score: int, letter: str) -> None:
        """Saves the scores into a csv file"""
        #Refreshed with prior video and found a complementary one
        #https://www.youtube.com/watch?v=95JhGfcnygs
        #https://www.youtube.com/watch?v=q5uM4VKywbA

        try:
            with open('grades.csv', 'r'):
                pass
        except Exception:
            with open('grades.csv', 'w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([
                    'Name',
                    'Attempts',
                    'Score 1',
                    'Score 2',
                    'Score 3',
                    'Score 4',
                    'Final',
                    'Grade'
                ])

        if len(scores) == 1:
            scores = [scores[0], 0, 0, 0]
        elif len(scores) == 2:
            scores = [scores[0], scores[1], 0, 0]
        elif len(scores) == 3:
            scores = [scores[0], scores[1], scores[2], 0]
        else:
            scores = [scores[0], scores[1], scores[2],scores[3]]
        try:
            with open('grades.csv', 'a', newline='') as file:
                writer = csv.writer(file)
                writer.writerow([
                    name,
                    attempts,
                    scores[0],
                    scores[1],
                    scores[2],
                    scores[3],
                    best_score,
                    letter
                ])
        except Exception:
            self.error_message('Error: Unable to save scores.')

    def _change_attempts(self) -> None:
        """changes the number of attempts"""

        text = self.attempt_text.text().strip()

        if text == '':
            self._update_score_boxes(0)
            self.submission_message('')
            return
        try:
            attempts = int(text)
        except Exception:
            self._update_score_boxes(0)
            self.error_message('Number of scores must be an integer.')
            return

        if attempts < 1 or attempts > 4:
            self._update_score_boxes(0)
            self.error_message('Number of scores must be an integer between 1 and 4.')
            return

        self._update_score_boxes(attempts)
        self.submission_message('')

    def _submit(self) -> None:
        """Submits the score box"""

        name = self.student_text.text().strip()
        if name == '':
            self.error_message('Please enter a name.')
            return

        attempts = self.attempt_text.text().strip()
        try:
            attempts = int(attempts)
        except Exception:
            self.error_message('Number of scores must be an integer.')
            return

        if attempts < 1 or attempts > 4:
            self.error_message('Number of scores must be an integer between 1 and 4.')
            return

        scores: list[int] = []

        for scorebox in range(attempts):
            input_box = self._scorebox[scorebox][1]
            score_text = input_box.text().strip()

            if score_text == '':
                self.error_message(f'Score {scorebox + 1} is invalid.')
                return
            try:
                score_value = int(score_text)
            except Exception:
                self.error_message(f'Score {scorebox + 1} must be an integer.')
                return
            if score_value <0 or score_value > 100:
                self.error_message('Scores must be between 0 and 100.')
                return

            scores.append(score_value)

        highest = scores[0]
        for points in scores:
            if points > highest:
                highest = points

        letter = grades(highest)

        self.csv_upload(name, attempts, scores, highest, letter)
        self.submission_message(f'{name} best score is {highest} and grade  is {letter}')






