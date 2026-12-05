from models import Supplier
from sqlalchemy.orm import Session

class SupplierServices:
    def __init__(self, db : Session):
        self.db = db

    def create_supplier(self, data: SupplierCreate):

    def get_supplier(self, supplier_id: int):

    def get_suppliers(self):

    def update_supplier(self, supplier_id: int, data: SupplierUpdate):

    def delete_supplier(self, supplier_id: int):