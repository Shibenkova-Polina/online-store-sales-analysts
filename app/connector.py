import pika
import psycopg2
from functools import wraps


def rabbitmq_connector(queue_name):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            credentials = pika.PlainCredentials('polina', 'polina-PO-2024')
            parameters = pika.ConnectionParameters(host='localhost', port=5672, virtual_host='/',
                                                   credentials=credentials)
            connection = pika.BlockingConnection(parameters)
            channel = connection.channel()
            arguments = {'x-queue-type': 'quorum'}
            channel.queue_declare(queue=queue_name, durable=True, arguments=arguments)
            result = func(channel, *args, **kwargs)
            connection.close()
            return result

        return wrapper

    return decorator


def postgresql_connector():
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            connection = psycopg2.connect(dbname='PO', user='postgres', password='Polina/2023',
                                          host='127.0.0.1', port='5433')
            cursor = connection.cursor()
            result = func(connection, cursor, *args, **kwargs)
            connection.close()
            cursor.close()
            return result

        return wrapper

    return decorator
