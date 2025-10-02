import json
import logging
import time
from connector import rabbitmq_connector, postgresql_connector


logging.basicConfig(filename='logs.log', level=logging.DEBUG, format='%(asctime)s %(name)s %(levelname)s:%(message)s')
logger = logging.getLogger(__name__)

@postgresql_connector()
def process_orders(connection, cursor, channel, method, properties, body):
    message = json.loads(body)
    id_report = message["id_report"]
    number_of_orders = message["number_of_orders"]
    report_date = message["report_date"]
    cost_of_orders = message["cost_of_orders"]

    try:
        cursor.execute(
            "INSERT INTO order_analysis (id_report, number_of_orders, report_date, cost_of_orders) VALUES (%s, %s, %s, %s)",
            (id_report, number_of_orders, report_date, cost_of_orders)
        )
        connection.commit()
        channel.basic_ack(delivery_tag=method.delivery_tag)

        logger.info(f"Received order: {id_report}")
        time.sleep(7)
    except:
        channel.basic_ack(delivery_tag=method.delivery_tag)
        logger.info(f"{id_report} for orders already exists")
        time.sleep(3)


@rabbitmq_connector(queue_name='orders')
def main_orders(channel):
    channel.basic_qos(prefetch_count=1)
    channel.basic_consume(queue='orders', on_message_callback=process_orders)

    logger.info('Waiting for orders. To exit press CTRL+C')
    channel.start_consuming()


if __name__ == '__main__':
    main_orders()
