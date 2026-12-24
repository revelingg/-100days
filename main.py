from question_model import Question
from data import question_data
from quiz_brain import QuizBrain

question_bank = []

for q in question_data:
    newq =  Question(q["text"], q["answer"])

    question_bank.append(newq)
  

quizbrain = QuizBrain(question_bank)

while quizbrain.still_has_q:
    quizbrain.next_question()
    
exit()
  
print("Youve completed the quiz~!\n" + f"Your final score was {quizbrain.score}/{len(question_bank)}" )