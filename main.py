

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

sns.set(style="whitegrid")


df = pd.read_csv('dados-2019.csv')

print("Amostra dos dados:")
print(df.head())


df['event_time'] = pd.to_datetime(df['event_time'])

df['hour'] = df['event_time'].dt.hour
df['date'] = df['event_time'].dt.date


plt.figure(figsize=(8, 5))
sns.countplot(data=df, x='event_type', order=df['event_type'].value_counts().index)
plt.title('Distribuição dos Tipos de Evento')
plt.xlabel('Tipo de Evento')
plt.ylabel('Quantidade')
plt.tight_layout()
plt.show()


eventos_por_dia = df.groupby(['date', 'event_type']).size().reset_index(name='count')

fig = px.line(eventos_por_dia, x='date', y='count', color='event_type',
              title='Evolução dos Eventos ao Longo do Tempo')
fig.show()


funil = df['event_type'].value_counts()
funil = funil.reindex(['view', 'cart', 'purchase'])

plt.figure(figsize=(8, 5))
sns.barplot(x=funil.index, y=funil.values)
plt.title('Funil de Conversão')
plt.ylabel('Quantidade')
plt.xlabel('Etapa')
plt.tight_layout()
plt.show()


df_purchase = df[df['event_type'] == 'purchase']
heatmap_data = df_purchase.groupby(['day', 'hour']).size().unstack(fill_value=0)

plt.figure(figsize=(12, 6))
sns.heatmap(heatmap_data, cmap="YlGnBu")
plt.title('Heatmap de Compras (Dia da Semana x Hora do Dia)')
plt.xlabel('Hora do Dia')
plt.ylabel('Dia da Semana (0=Segunda)')
plt.tight_layout()
plt.show()


if 'category_code' in df.columns:
    compras_categoria = df[df['event_type'] == 'purchase']['category_code'].value_counts().head(10)

    plt.figure(figsize=(10, 5))
    sns.barplot(x=compras_categoria.values, y=compras_categoria.index)
    plt.title('Top 10 Categorias com Mais Compras')
    plt.xlabel('Número de Compras')
    plt.ylabel('Categoria')
    plt.tight_layout()
    plt.show()
else:
    print("Coluna 'category_code' não encontrada no dataset.")
