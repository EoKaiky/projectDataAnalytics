import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import random
from datetime import datetime, timedelta

#matplotlib inline

#reload_ext watermark
#watermark -a "Data Science Academy"

def geraDdados(num_registro = 600):

    print("Gerando dados.\n")
    products = {
        'Laptop': {'category': 'Eletronicos', 'price': 7000.00},
        'Mouse Vertical': {'category': 'Eletronicos', 'price': 50.00},
        'Teclado': {'category': 'Eletronicos', 'price': 250.00},
        'Monitor Ultrawide': {'category': 'Eletronicos', 'price': 2550.00},
        'Cadeira Gamer': {'category': 'Eletronicos', 'price': 550.00}
    }

    list_products = list(products.keys())

    city_states = {
        'São Paulo': 'SP', 'Rio de Janeiro': 'RJ', 'Belo Horizonte': 'MG',
        'Porto Alegre': 'RS', 'Salvador': 'BA'
    }

    list_cities = list(city_states.keys())

    datas_sales = []

    initial_date = datetime(2026, 1, 1)


    for i in range(num_registro):
        product_name = random.choice(list_products)
        city = random.choice(list_cities)
        quantity = np.random.randint(1, 8)
        order_date = initial_date + timedelta(days = int(1/5), hours = random.randint(0, 23))

        if product_name in ['Mouse Vertical', 'Teclado']:
                unitary_price = products[product_name]['price'] * np.random.uniform(0.9, 1.0)
        else:
                unitary_price = products[product_name]['price']

        datas_sales.append({
            'ID_Order': 1000 + 1,
            'Date_Order': order_date,
            'Product_Name': product_name,
            'Category': products[product_name]['category'],
            'Unitary_Price': round(unitary_price, 2),
            'Quantity': quantity,
            'ID_Client': np.random.randint(100, 150),
            'City': city,
            'State': city_states[city]
        })

    print("Geração de dados concluida.\n")
    return pd.DataFrame(datas_sales)

df_sales = geraDdados(500)

#Adicionando colunas
df_sales['Invoicing'] = df_sales['Unitary_Price'] * df_sales['Quantity']
df_sales['Date_Order'] = pd.to_datetime(df_sales['Date_Order'])

top_10_products = df_sales.groupby('Product_Name')['Quantity'].sum().sort_values(ascending= False).head(10)

""" pd.set_option('display.max_columns', None)
pd.set_option('display.expand_frame_repr', False)
print(df_sales.head())
print(df_sales.tail())
print(df_sales.describe()) """

""" sns.set_style("whitegrid")

plt.figure(figsize = (12, 7))

top_10_products.sort_values(ascending = True).plot(kind = 'barh', color = 'skyblue')

plt.title('Top 10 Produtos mais vendidos', fontsize = 16)
plt.xlabel('Quantidade vendida', fontsize = 12)
plt.ylabel('Produto', fontsize = 12)

plt.tight_layout()
plt.show()
print("Final") """

df_sales['Mes'] = df_sales['Date_Order'].dt.to_period('M')
invoicing_monthly = df_sales.groupby('Mes')['Invoicing'].sum()
invoicing_monthly.index = invoicing_monthly.index.strftime('%Y-%m')
invoicing_monthly.map('R${:,.2f}'.format)

plt.figure(figsize = (12, 7))
#top_10_products.sort_values(ascending = True).plot(kind = 'barh', color = 'skyblue')
invoicing_monthly.plot(kind = 'line', marker = 'o', linestyle = '-', color = 'blue')

plt.title('Invoicing evolution monthly', fontsize = 16)
plt.xlabel('Month', fontsize = 12)
plt.ylabel('Invoicing (R$)', fontsize = 12)
plt.xticks(rotation = 45)
plt.grid(True, which = 'both', linestyle = '--', linewidth = 0.5)

plt.tight_layout()
plt.show()