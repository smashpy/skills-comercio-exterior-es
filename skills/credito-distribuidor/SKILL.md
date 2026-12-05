---
name: credito-distribuidor
description: Usar para calcular la exposición de crédito de un distribuidor, revisar deuda vencida y planificar facturación sin pasarse del límite aprobado.
---

# Crédito de distribuidores

## Regla de exposición
La exposición es la cartera facturada y no cobrada: vencida más no vencida. No se cuentan pedidos sin confirmar ni mercadería en preparación que aún no se facturó. Si la política de la empresa es otra, el usuario la define al principio y se aplica esa.

## Cálculo
1. Cartera facturada no cobrada, separada en vencida y por vencer (con fechas).
2. Límite de crédito aprobado y quién lo aprobó.
3. Disponible = límite − exposición.
4. Pedidos pendientes de facturar, por monto, para ver si entran en el disponible.
5. Fecha en que vence cada factura, para saber cuánto libera cada cobro.

## Planificar facturación
Ordená los pedidos por prioridad comercial y mostrá una secuencia de facturación en la que la exposición nunca supere el límite, usando los cobros esperados como liberación de cupo. Si no alcanza, indicá cuánto falta y qué opciones hay: adelantar un cobro, partir el pedido, pedir ampliación temporal.

## Límites de decisión
Quien analiza puede sugerir un límite, pero la aprobación es de la persona con autoridad de crédito. Dejá siempre escrito "sugerencia, pendiente de aprobación".

## Salida
Una tabla corta (distribuidor, límite, exposición, vencido, disponible) y dos líneas con lo que requiere acción. Moneda siempre indicada; no mezclar monedas sin tipo de cambio explícito.
