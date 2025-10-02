import json

from schemas import ProductInfo, OrderInfo
from connector import rabbitmq_connector
from fastapi import FastAPI
from fastapi import Depends

app = FastAPI()


@app.post("/newProduct/")
async def register_product(product_info: ProductInfo = Depends()):
    fill_queue_products(product_info.id_report, product_info.id_product, product_info.number_of_purchases, product_info.unit_cost,
                        product_info.date_start, product_info.date_end)
    return {"product": product_info}


@app.post("/newOrder/")
async def register_order(order_info: OrderInfo = Depends()):
    fill_queue_orders(order_info.id_report, order_info.number_of_orders, order_info.report_date, order_info.cost_of_orders)
    return {"order": order_info}


@rabbitmq_connector(queue_name='orders')
def fill_queue_orders(channel, id_report, number_of_orders, report_date, cost_of_orders):
    message = {"id_report": id_report, "number_of_orders": number_of_orders, "report_date": report_date,
               "cost_of_orders": cost_of_orders}
    channel.basic_publish(exchange="", routing_key='orders', body=json.dumps(message))


@rabbitmq_connector(queue_name='products')
def fill_queue_products(channel, id_report, id_product, number_of_purchases, unit_cost, date_start, date_end):
    message = {"id_report": id_report, "id_product": id_product, "number_of_purchases": number_of_purchases,
               "unit_cost": unit_cost, "date_start": date_start, "date_end": date_end}
    channel.basic_publish(exchange="", routing_key='products', body=json.dumps(message))