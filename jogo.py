numero_secreto = 7

print("=== Jogo da Adivinhação ===")

palpite = int(input("Digite um número de 1 a 10: "))

if palpite == numero_secreto:
    print("Parabéns! Você acertou!")
elif palpite < numero_secreto:
    print("Você errou! O número secreto é maior.")
else:
    print("Você errou! O número secreto é menor.")