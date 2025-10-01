def celciusFahrenheit(celcius):
    return celcius * 9/5 +32

def fahrenheitCelcius(fahrenheit):
    return (fahrenheit -32) * 5 / 9

celcius = float(input('Proporcione su valor en celcius: '))
resultado = celciusFahrenheit(celcius)
print(f'{celcius} C a F: {resultado:.2f}')  # :.2f imprime solo 2 decimales

fahrenheit = float(input('Proporcione su valor en fahrenheit: '))
resultado = fahrenheitCelcius(fahrenheit)
print(f'{fahrenheit} F a C: {resultado:.2f}')