
**main.py**
```python
import pandas as pd

clientes = pd.DataFrame({'id': [1, 2, 3], 'nome': ['Ana', 'Bruno', 'Carla']})
compras = pd.DataFrame({'id_cliente': [1, 1, 3, 2], 'valor': [100, 200, 150, 300]})

merge = clientes.merge(compras, left_on='id', right_on='id_cliente')
total_gasto = merge.groupby('nome')['valor'].sum().reset_index()
print(total_gasto)