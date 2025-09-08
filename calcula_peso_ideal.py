altura = float(input('Forneça a altura: ')) #Entrada da altura
sexo = input('Forneça o sexo, M ou F: ') #Entrada de qual sexo

if sexo == 'M': # verifica qual sexo para calacular peso ideal
    peso_ideal = (72.7*altura)-58 #Calculo pedo ideal M
else:
    peso_ideal = (62.1*altura)-44.7 #Calculo peso ideal F

#Mostra resultado
print(f'{peso_ideal:.2f}')
