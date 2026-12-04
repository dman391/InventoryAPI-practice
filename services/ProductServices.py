from sqlalchemy.orm import Session
from models import Category

class ProductServices:
    
    def __init__(self, db : Session)
        self.db = db
