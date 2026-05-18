from kafka import KafkaProducer
import json
from faker import Faker
import time

fake = Faker()

producer = KafkaProducer(
    bootstrap_servers='localhost:9092',
    value_serializer=lambda v: json.dumps(v).encode('utf-8')
    )

topic = 'people'


def generate_person():
    return {
        'name': fake.name(),
        'age': fake.random_int(min=18, max=80),
        'email': fake.email(),
        'address': fake.address()
    }

while True:
    person = generate_person()
    producer.send(topic, person)
    print(f'Sent: {person}')
    time.sleep(3)