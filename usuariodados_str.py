# Quando o usuário digita algo no input(), o Python sempre receberá em string  (texto)
# Quando recebe 1,64 m, o replace troca "," por "." por causa do float que recebe em ().()

nome = input("Digite seu nome: ")
idade = int(input("Digite sua idade: "))

altura_str = input("Digite a sua altura (ex: 1.75 ou 1,75): ")
altura_str = altura_str.replace(",", ".")
altura = float(altura_str)

print(f"0lá {nome}, você tem {idade} anos e {altura} m de altura")