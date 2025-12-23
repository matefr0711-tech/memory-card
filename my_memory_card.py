#создай приложение для запоминания информации
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, 
    QWidget, 
    QPushButton, 
    QLabel, 
    QRadioButton,
    QGroupBox,
    QVBoxLayout,
    QHBoxLayout,
    QButtonGroup,
    QMessageBox
)

from random import shuffle

app = QApplication([])
window = QWidget()
window.setWindowTitle('MemoryCard')
question_text = QLabel('Какой национальности не существует?')

qgroup = QGroupBox('Варианты ответов:')
qbtngroup = QButtonGroup()

btn_1 = QRadioButton('Энцы')
btn_2 = QRadioButton('Смурфы')
btn_3 = QRadioButton('Чулымцы')
btn_4 = QRadioButton('Алеуты')
qbtngroup.addButton(btn_1)
qbtngroup.addButton(btn_2)
qbtngroup.addButton(btn_3)
qbtngroup.addButton(btn_4)


qgroup_layout_h = QHBoxLayout()
qgroup_layout_v1 = QVBoxLayout()
qgroup_layout_v2 = QVBoxLayout()
qgroup_layout_v1.addWidget(btn_1, alignment = Qt.AlignCenter)
qgroup_layout_v1.addWidget(btn_2, alignment = Qt.AlignCenter)
qgroup_layout_v2.addWidget(btn_3, alignment = Qt.AlignCenter)
qgroup_layout_v2.addWidget(btn_4, alignment = Qt.AlignCenter)

qgroup_layout_h.addLayout(qgroup_layout_v1)
qgroup_layout_h.addLayout(qgroup_layout_v2)
qgroup.setLayout(qgroup_layout_h)

agroup = QGroupBox('Результат теста')
agroup_result = QLabel('Правильно/Неправильно')
agroup_answer = QLabel('Правильный ответ')
agroup_layout = QVBoxLayout()
agroup_layout.addWidget(agroup_result)
agroup_layout.addWidget(agroup_answer,alignment = Qt.AlignCenter)

agroup.setLayout(agroup_layout)
button = QPushButton('Ответить')

layout_h1 = QHBoxLayout()
layout_h2 =QHBoxLayout()
layout_h3 =QHBoxLayout()
layout_h1.addWidget(question_text,alignment = (Qt.AlignHCenter|Qt.AlignVCenter))
layout_h2.addWidget(agroup)
layout_h2.addWidget(qgroup)

layout_h3.addStretch(1)
layout_h3.addWidget(button,stretch = 2)
layout_h3.addStretch(1)


layout_main = QVBoxLayout()
layout_main.addLayout(layout_h1)
layout_main.addLayout(layout_h2)
layout_main.addLayout(layout_h3)
window.show()
window.setLayout(layout_main)

agroup.hide()

class Question():
    def __init__(self,text,ra,w1,w2,w3):
        self.text = text
        self.ra = ra
        self.w1 = w1
        self.w2 = w2
        self.w3 = w3

def show_question():
    qgroup.show()
    agroup.hide()

    qbtngroup.setExclusive(False)
    btn_1.setChecked(False)
    btn_2.setChecked(False)
    btn_3.setChecked(False)
    btn_4.setChecked(False)
    qbtngroup.setExclusive(True)

    button.setText('Ответить')

def show_result():
    qgroup.hide()
    agroup.show() 
    button.setText('Следующий вопрос')



answers = [btn_1,btn_2,btn_3,btn_4]

def ask(question):
    shuffle(answers)
    question_text.setText(question.text)
    answers[0].setText(question.ra)    
    answers[1].setText(question.w1)    
    answers[2].setText(question.w2)    
    answers[3].setText(question.w3)
    show_question()

def next_question():
    global current_question,score
    current_question += 1
    if current_question >= len(questions):
        rating = score/len(questions)*100
        win = QMessageBox()
        win.setWindowTitle('Ваш результат')
        win.setText(f'Правильных ответов: {score}/{len(questions)} - {rating}%')
        win.exec()
        score = 0
        current_question = 0
        shuffle(questions)
    ask(questions[current_question])


def check_answer():
    global score
    if answers[0].isChecked():
        agroup_result.setText('Правильно!')
        score += 1
    else:
        agroup_result.setText('Неправильно!')
    agroup_answer.setText(answers[0].text())
    show_result()

def show_next():
    if button.text() == 'Ответить':
        check_answer()
    else:
        next_question()
button.clicked.connect(show_next)

score = 0

current_question = -1
questions = list()
questions.append(Question('Какой национальности нету?','Смурфы','Чулымцы','Энцы','Алеуты'))
questions.append(Question('С какой цифры начинается отсчёт в списке?','0','1','8','16'))
questions.append(Question('На каком языке разговаривают в индии?','Хинди','Английский','Русский','Латынь'))
questions.append(Question('Скоько сердец у осьминога?','3','0','1','12'))
questions.append(Question('Сколько всего стран?','около 190','около 1000','меньше 50','около 400'))
questions.append(Question('Кто умнее?','Обезьяны','Дельфины','Львы','Собаки'))
shuffle(questions)
next_question()

app.exec()
