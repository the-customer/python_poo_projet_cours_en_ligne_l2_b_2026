from database.db import db
from tinydb import Query
class Evaluation:
    def __init__(self, course_title: str, questions: list)->None:
        self.course_title = course_title
        self.questions = questions
        
    def save(self):
        """Enregistrer une evaluation"""
        quiz_table = db.table("quiz")
        quiz_table.insert({
            "course_title": self.course_title,
            "questions" : self.questions
        })
        
    def getEvaluationByTitle(course_title: str)-> "Evaluation":
        quiz_table = db.table("quiz")
        QuizQuery = Query()
        quiz_data = quiz_table.get(QuizQuery.course_title == course_title)
        if not quiz_data:
            print("Aucune evaluation trouvée pour ce cours.")
            return None #type: ignore
        return quiz_data #type: ignore
        
    