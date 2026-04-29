# A quantidade máxima permitida de peixes por dia é 100 quilos.
# Quando o limite é ultrapassado, o pescador deve pagar uma multa de R$ 4,00 por quilo excedente.
# Precisa desenvolver um programa simples que ele possa usar para informar o peso total de peixes pescados por dias e verificar se houve multa ou não.
# Caso o limite seja ultrapassado, o sistema deve calcular o valor da multa automaticamente.

def peso(kg):
    excedente =  kg - 100
    multa = excedente * 4 
    return multa


peso_pesca_dia = float(input('Entre com o peso total da pesca do dia: '))
if peso_pesca_dia > 100:
    valor_multa = peso(peso_pesca_dia)
    print(f'O peso passou do limite, então a multa é de {valor_multa}')
else:
    print("Sem multa")