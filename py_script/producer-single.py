import pika
from settings1 import URI

params = pika.URLParameters(URI)
connection = pika.BlockingConnection(params)

channel = connection.channel()

channel.queue_declare(queue='hello', durable=True, arguments={'x-queue-type': 'quorum'})

channel.basic_publish(exchange='', routing_key='hello', body='Hello KarelinSF!')
print(" [x] Sent 'Hello KarelinSF!'")
connection.close()