def calcularTotalPago(pagoSinImpuesto, impuesto):
    return pagoSinImpuesto + pagoSinImpuesto * (impuesto/100)

pagoSinImpuesto = float(input('Proporcione el pago sin impuesto: '))
impuesto = float(input('Proporcione el monto del impuesto: '))

pagoTotal = calcularTotalPago(pagoSinImpuesto, impuesto)
print(f'Pago con impuesto: {pagoTotal}')