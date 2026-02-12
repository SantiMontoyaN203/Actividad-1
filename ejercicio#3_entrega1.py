salario_hora=5000
hora_semanal=48
salario_semanal=salario_hora*hora_semanal
retencion=salario_semanal*0.125
salario_neto=salario_semanal-retencion
print(f"El salario neto es: {salario_neto}, el salario bruto es: {salario_semanal}, La retención a la fuente es: {retencion}")