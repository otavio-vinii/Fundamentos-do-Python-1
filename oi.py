hour = int(input("Digite o horário (horas): "))
min = int(input("Digite o horário (minutos): "))
dura = int(input("Duração do evento (minutos): "))

hour += (min + dura) // 60
hour %= 24
min = (min + dura) % 60

print("sua festa vai acabar ás",  hour, min, sep=":")

#O código recebe a hora e o minuto de início, além da duração do evento em minutos. 
#Ele calcula a nova hora somando as horas de início com as horas que se passaram durante o evento.
#Depois, usa o operador **módulo (`%`)** para garantir que a hora não passe de 23 
#E que os minutos fiquem entre 0 e 59, garantindo que o horário final seja exibido corretamente.

