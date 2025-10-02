import json
import logging
import time
from connector import rabbitmq_connector, postgresql_connector


logging.basicConfig(filename='logs.log', level=logging.DEBUG, format='%(asctime)s %(name)s %(levelname)s:%(message)s')
logger = logging.getLogger(__name__)

@postgresql_connector()
def process_products(connection, cursor, channel, method, properties, body):
    message = json.loads(body)
    id_report = message["id_report"]
    id_product = message["id_product"]
    number_of_purchases = message["number_of_purchases"]
    unit_cost = message["unit_cost"]
    date_start = message["date_start"]
    date_end = message["date_end"]

    try:
        cursor.execute(
            "INSERT INTO product_analysis (id_report, id_product, number_of_purchases, unit_cost, date_start, date_end) "
            "VALUES (%s, %s, %s, %s, %s, %s)",
            (id_report, id_product, number_of_purchases, unit_cost, date_start, date_end)
        )
        connection.commit()
        channel.basic_ack(delivery_tag=method.delivery_tag)

        logger.info(f"Received product: {id_report}")
        time.sleep(7)
    except:
        channel.basic_ack(delivery_tag=method.delivery_tag)
        logger.info(f"{id_report} for products already exists")
        time.sleep(3)


@rabbitmq_connector(queue_name='products')
def main_products(channel):
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='products', on_message_callback=process_products)

    logger.info('Waiting for products. To exit press CTRL+C')
    channel.start_consuming()


if __name__ == '__main__':
    main_products()
