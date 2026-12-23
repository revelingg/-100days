class QuizBrain:
    def __init__(self, qlist):
        self.question_n = 0
        self.question_list = qlist
        self.score = 0
    
    def still_has_q(self):
        return self.question_n > len(self.question_list)
            
    
    def next_question(self):
        currentq = self.question_list[self.question_n]
        self.question_n += 1
        user_answer = input(f"Q.{self.question_n}: {currentq.text} (True/False): ")
        self.is_correct(user_answer, currentq.answer)

    def is_correct(self, user_answer, current_answer):
        if user_answer.lower() == current_answer.lower():
            print(f"The current answer was True!")
            self.score += 1
            
        else:
            print("Incorrect")
        
        print(f"The correct answer is {current_answer}\n")
        print(f"Your current score is: {self.score}/{len(self.question_list)}\n")