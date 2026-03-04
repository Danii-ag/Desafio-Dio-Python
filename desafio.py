import time

def menu():
    print("""
    <<<<<<<<<<<<<<<<< MENU >>>>>>>>>>>>>>>>
    [1] DEPOSITAR;
    [2] SACAR;
    [3] CRIAR USUÁRIO;
    [4] CRIAR CONTA;
    [5] EXTRATO;
    [6] LISTA DE CONTAS;    
    [7] SAIR
    """)

    return int(input("Selecione a opção desejada:"))

def depositar(saldo, valor, extrato, /):
    if valor >0:
        saldo += valor
        extrato += f" Valor deposito: R${valor:.2f}\n"
        print("Aguarde alguns instantes...")
        time.sleep(3)
        print("Deposito realizado com sucesso!")
        time.sleep(3)

    else:
        print("""!!! FALHA NA OPERAÇÃO!!!
              Opcao selecionada é inválida""")
        time.sleep(3)
    return saldo, extrato

def sacar(*, saldo, valor, extrato, limite, numero_saque,limite_saque, ):

    if valor > saldo:
        print ("FALHA NA OPERAÇÃO! Valor solicitado e maior que o seu saldo disponível!")
        time.sleep(3)

    elif valor > limite:
        print(" FALHA NA OPERAÇÃO! Valor de saque excede o limite!")
        time.sleep(3)
    
    elif numero_saque >= limite_saque:
        print("FALHA NA OPERAÇÃO! Numeros de saques excedidos!")
        time.sleep(3)
    
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque efetuado: R$ {valor:.2f}\n"
        numero_saque += 1
        print ("Aguarde alguns instantes...")
        time.sleep(3)
        print("Saque realizado com sucesso!")
        time.sleep(3)
    
    else:
        print ( " FALHA NA OPERAÇÃO! Valor informado e inválido")
        time.sleep(3)

    return saldo, extrato, numero_saque

def emitir_extrato(saldo, / , extrato):
    print ("Aguarde alguns instantes...")
    time.sleep(3)
    print(" <<<<<<<<<<<<<<<<<<<<<< EXTRATO >>>>>>>>>>>>>>>>>>>>")

    if not extrato:
        print(f"""Não ocorreram movimentações em sua conta! 
              Saldo: {saldo:.2f}""")
        time.sleep(3)
    
    else:
        print(f""" Essas foram as movimentações em sua conta:
              {extrato}
              Saldo: {saldo:.2f} \n""")
        time.sleep(3)

def cria_usuario(usuarios):
    cpf =  int(input( "Informe o número do seu CPF: (não deve conter caracteres especiais)"))
    print("aguarde alguns instantes...")
    time.sleep(2)
    
    usuario = filtro_usuarios(cpf, usuarios)
    if usuario:
        print ( f" O portador do CPF: {cpf} já se encontra cadastrado!")
        time.sleep(3)
        return

    print("Iniciando cadastramento de usuário...")
    time.sleep(3)
    nome = str(input(" Insira seu nome completo:"))
    time.sleep(2)
    idade = input( "Informe sua data de nascimento:(dd/mm/aaaa)")
    time.sleep(2)
    endereco = input ("Informe o seu endereço: (logradouro - N - bairro - cidade - sigla estado)")

    usuarios.append({"nome":nome, "idade":idade, "cpf":cpf, "endereco": endereco })

    print("Aguarde alguns instantes...")
    time.sleep(2)
    print("Usuário cadastrado com sucesso!!")
    time.sleep(3)


def filtro_usuarios( cpf, usuarios):
    for usuario in usuarios:
        if usuario["cpf"] == cpf:
            return usuario
    return None
   
  
def criar_conta (agencia, numero_conta, usuarios):
    cpf = int(input(" Por favor informe seu CPF:"))
    time.sleep(2)
    usuario = filtro_usuarios(cpf, usuarios)

    if usuario:
        print ( f" O portador do CPF: {cpf} já se encontra cadastrado!")
        return {"agencia": agencia, "numero_conta": numero_conta, "usuario": usuario}

    else:
        print(" Usuário não está cadastrado! ")

def lista_conta (contas):
    for conta in contas:
        linha = f"""\
        Agência:\t{conta ["agencia"]}
        C/C:\t\t{conta["numero_conta"]}
        Titular:\t{conta["usuario"] ["nome"]}"""
        print(">" * 50)
        print(linha)
        time.sleep(2)

def main():
    limite_saques = 4
    agencia = "0001" 

    saldo = 0
    limite = 1000
    extrato = ""
    numero_saque = 0
    usuarios = []
    contas = []


    while True:
        opcao = menu()
        
        if opcao == 1:
            print(f"A opção selecionada foi {opcao} !")
            time.sleep(2)

            valor = float(input("Por favor informe o valor a ser depositado: R$"))
            time.sleep(2)

            saldo, extrato = depositar (saldo, valor, extrato)

        elif opcao == 2:
             print(f"A opção selecionada foi {opcao} !")
             time.sleep(2)

             valor = float ( input( "Por favor informe o valor a ser sacado: R$"))
             time.sleep(2)

             saldo, extrato, numero_saque = sacar ( 
                 saldo = saldo, 
                 valor = valor, 
                 extrato = extrato, 
                 limite = limite, 
                 numero_saque = numero_saque, 
                 limite_saque = limite_saques,)

        elif opcao == 3:
            cria_usuario(usuarios)

        elif opcao ==4:
            numero_conta = len (contas) +1
            conta = criar_conta(agencia, numero_conta, usuarios)
            if conta:
                contas.append(conta)

        elif opcao == 5:
            emitir_extrato(saldo, extrato = extrato)

        elif opcao == 6:
            lista_conta(contas)

        elif opcao == 7:
            break

        else:
            print("Operação invalida, selecione a opção desejada!")
            time.sleep(2)


if __name__ == "__main__":
    main()
    