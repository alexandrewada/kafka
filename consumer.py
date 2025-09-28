import json
from kafka import KafkaConsumer

# Conexão com o Kafka
consumer = KafkaConsumer(
    "pedidos",
    bootstrap_servers="localhost:9092",
    auto_offset_reset="earliest",   # lê desde o início
    enable_auto_commit=True,
    group_id="processador-pedidos",
    value_deserializer=lambda v: json.loads(v.decode("utf-8"))
)

print("Aguardando pedidos...")

for mensagem in consumer:
    pedido = mensagem.value
    print(f"📦 Processando pedido #{pedido['id']}: "
          f"{pedido['quantidade']}x {pedido['produto']}")
