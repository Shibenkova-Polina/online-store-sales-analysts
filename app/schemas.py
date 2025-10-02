from pydantic import BaseModel


class ProductInfo(BaseModel):
    id_report: int
    id_product: int
    number_of_purchases: int
    unit_cost: float
    date_start: str
    date_end: str


class OrderInfo(BaseModel):
    id_report: int
    number_of_orders: int
    report_date: str
    cost_of_orders: float
    
    