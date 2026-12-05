from sqlalchemy.orm import Session
from models import Category
from sqlalchemy import select, update, delete
from schemas.CategorySchema import CategoryCreate, CategoryUpdate

class CategoryService:
    
    def __init__(self, db : Session):
        self.db = db

    def create_category(self, data: CategoryCreate):
        category = Category(
            name = data.name,
            description = data.description
        )
        self.db.add(category)
        self.db.commit() #no need for execute when creating
        return category

    def get_category(self, category_id: int):
        
        statement = select(Category).where(category.id == category_id)
        result = self.db.execute(statement)
        return result.all() 

    def get_categories(self):
        
        statement = select(Category.name).distinct() 
        result = self.db.execute(statement)
        return result.all() 

    def update_category(self, category_id: int, data: CategoryUpdate):
        statement = (
            update(Category)
            .where(Category.id == category_id)
            .values(
                name=data.name,
                description=data.description,
            )
        )
        self.db.execute(statement)
        self.db.commit()


    def delete_category(self, category_id: int):

        statement = delete(Category).where(Category.id == category_id)
        self.db.execute(statement)
        self.db.commit()

    