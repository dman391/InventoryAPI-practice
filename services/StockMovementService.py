from sqlalchemy.orm import Session
from models import StockMovement

class StockMovementService():

    def __init__(self, db : Session):
        self.db = db

    def create_stock_movement(self, data: StockMovementCreate):

    def get_stock_movement(self, skip: int = 0, limit: int = 100):

    def get_product_stock_movements(self, product_id: int):

    def stock_in(self, product_id: int, quantity: int, reason: str \| None = None):

    def stock_out(self, product_id: int, quantity: int, reason: str \| None = None):

    def adjust_stock(self, product_id: int, new_quantity: int, reason: str):