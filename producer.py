import json
import time
import random
from kafka import KafkaProducer

# Conexão com o Kafka
producer = KafkaProducer(
    bootstrap_servers="localhost:9092",
    value_serializer=lambda v: json.dumps(v).encode("utf-8")
)

# Simulando pedidos
produtos = ["Notebook", "Celular", "Mouse", "Teclado", "Fone"]

for i in range(1, 11):
    pedido = {
        "id": i,
        "produto": random.choice(produtos),
        "quantidade": random.randint(1, 5)
    }
    producer.send("pedidos", pedido)  # envia para o tópico "pedidos"
    print(f"Pedido enviado: {pedido}")
    time.sleep(1)  # 1s entre pedidos

producer.flush()
