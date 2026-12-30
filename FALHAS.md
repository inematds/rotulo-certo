# Falhas

| data | o que quebrou | menor correção | prompt \| infra |
|---|---|---|---|
| 30/12/2026 | o pedido não perguntava se o post já tinha rótulo, e o conferidor respondia FALTA PREENCHER | uma pergunta a mais no item 1 do pedido | prompt |
| 30/12/2026 | vídeo real com voz de IA passava como "sem IA" | o pedido separa cena e voz, uma linha para cada | prompt |
| 30/12/2026 | exemplos de EN/ES estavam só em português | `posts-antes.en.csv` e `.es.csv`, com teste | prompt |
