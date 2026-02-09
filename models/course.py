from database.db import db
class Course:
    def __init__(self, title:str, content:str, price:int, prof_email:str)->None:
        self.title = title
        self.content = content
        self.price = price
        self.prof_email = prof_email
        self.enrolled_students = []
        
    def save(self):
        """Enregistre le cours dans la base de donnee"""
        course_table = db.table("courses")
        course_table.insert({
            "title": self.title,
            "content": self.content,
            "price": self.price,
            "prof_email": self.prof_email,
            "enrolled_students": self.enrolled_students
        })