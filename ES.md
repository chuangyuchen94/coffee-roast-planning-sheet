# ¿Bastan dos tandas para diez bolsas de café?

Un cliente cambia una bolsa de filtro a espresso. El pedido sigue pesando **1,5 kg**, pero en la mesa de envasado faltan 50 g de un perfil y sobran 250 g del otro.

[Probar con 0 g y 50 g de existencias](https://bag-to-batch.garden-mite-6103.chatgpt.site/#dos-tandas) · [Imprimir la ficha A4](Dos-tandas-ES.pdf) · [English](README.md)

## Qué cambia al mover una bolsa

Son diez bolsas de 150 g netos, todas en grano. Espresso y filtro son dos perfiles de tueste distintos. En este ejemplo, cada tanda completa de 1 kg de café verde rinde 850 g tras una merma del 15 %.

| Pedido | Espresso | Filtro | Tandas completas |
| --- | ---: | ---: | ---: |
| Original | 5 bolsas · 750 g | 5 bolsas · 750 g | 1 + 1 = 2 |
| Tras el cambio | 6 bolsas · 900 g | 4 bolsas · 600 g | 2 + 1 = 3 |
| Mismo cambio con 50 g de espresso disponibles | 900 g menos 50 g | 600 g | 1 + 1 = 2 |

Abre el ejercicio y pulsa **Probar con 50 g**. La cifra de **Full batches** baja de 3 a 2. Con **Volver a 0 g** puedes repetirlo. El ejercicio está en español y los controles generales están en inglés.

¿Y si solo quedan 49 g? Pulsa **Adjust** en la fila de espresso. En **Ready stock** escribe **49**, elige **g** y pulsa **Update plan**. Quedan 851 g por tostar. Si solo se permiten tandas completas, hace falta la tercera por un gramo. Antes de decidir, comprueba la merma real, la cantidad reservada, el reposo y las cargas que admite tu equipo.

## Cómo usar un pedido propio

1. Pulsa **Use my orders**. Copia las dos líneas de abajo y sustituye los datos por los de un pedido ya completado. Usa un nombre distinto para cada perfil. Omite nombres de clientes, direcciones y notas.

```csv
Tueste espresso,6,150,g,En grano
Tueste filtro,4,150,g,En grano
```

2. Pulsa **Check rows** y comprueba el total antes de elegir **Use these orders**. Cada línea indica el perfil, el número de bolsas, el peso neto de café tostado por bolsa, la unidad y la molienda.
3. En **Check settings**, confirma el peso de café verde por tanda y la merma. En **Adjust**, descuenta solo el café tostado ya disponible para ese pedido.
4. Compara **Roast plan** con lo que tostaste y **Pack list** con las bolsas que preparaste. Si cambia solo la molienda de un mismo tueste, conserva el nombre del perfil en ambas líneas.

Los datos de este ejemplo son ficticios. Si solo probaste el ejemplo y decides enviar una opinión, elige **Only looked at the sample**. Para explicar una diferencia, usa cantidades inventadas y nunca publiques pedidos reales.

La calculadora de Bag to Batch permite probar hasta 12 líneas gratis y sin registro. Los pedidos se procesan en tu navegador. [La edición sin conexión](https://bag-to-batch.garden-mite-6103.chatgpt.site/#offline) tiene un precio propuesto de 39 USD en un solo pago por tostador. De momento no se cobra ni se reserva nada.
