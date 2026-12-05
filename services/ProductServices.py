from sqlalchemy.orm import Session
from models import Category

class ProductServices:
    
    def __init__(self, db : Session)
        self.db = db

    def create_product(self, data: ProductCreate):

    def get_product(self, product_id: int):

    def get_products(self, skip: int = 0, limit: int = 100, category_id: int \| None = None, supplier_id: int \| None = None, search: str \| None = None):

    def update_product(self, product_id: int, data: ProductUpdate):

    def delete_product(self, product_id: int):

    def get_product_by_sku(self, sku: str):

    def get_low_stock_products(self):
