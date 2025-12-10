def menu():
    menu = """\n

    [d]\tDepositar
    [s]\tSacar
    [e]\tExtrato
    [nc]\tNova conta
    [lc]\tListar contas
    [nu]\tNovo usuário
    [q] Sair

    => """
    return input(menu)

#Variáveis da conta corrente dos clientes
LIMITE_SAQUES = 3
agencia = "0001"

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
usuarios = []
contas = []


#Função para sacar
def sacar(valor):
    global saldo
    global limite
    global numero_saques
    global extrato

    if valor > saldo:
        print("Você não tem saldo suficiente")
    elif valor > limite:
        print("Você não possui limite suficiente")
    elif numero_saques >= LIMITE_SAQUES:
        print("Você não possui saques restantes")
    elif valor > 0:
        saldo -= valor
        extrato += f"Saque: R$ {valor:.2f}\n"
        numero_saques += 1
    else:
        print("Operação falhou! O valor informado é inválido.")

#Função para depositar
def depositar(valor):
    global saldo
    global extrato

    if valor > 0:
        saldo += valor
        extrato += f"Deposito: R$ {valor:.2f}\n"
    else:
        print("Operação falhou! O valor informado é inválido.")

#Função para depositar
def deposito():
    global saldo
    global extrato

    print("\n================ EXTRATO ================")
    print("Não foram realizadas movimentações." if not extrato else extrato)
    print(f"\nSaldo: R$ {saldo:.2f}")
    print("==========================================")

def criar_usuario(usuarios):
    cpf = input("Informe o CPF: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n@@@ Já existe um usuário com este CPF! @@@")
        return
    nome = input("Informe o nome: ")
    data_nascimento = input("Informe o data de nascimento: ")
    endereco = input("Insira seu endereço")

    usuarios.append({"nome": nome, "data_nascimento": data_nascimento,"cpf" : cpf, "endereco": endereco})
    print("Usuário criado")

def filtrar_usuario(cpf, usuarios):
    usuarios_filtrados = [usuario for usuario in usuarios if usuario["cpf"] == cpf]
    return usuarios_filtrados[0] if usuarios_filtrados else None

def criar_conta(agencia,numero_conta,usuarios):
    cpf = input("Informe o CPF: ")
    usuario = filtrar_usuario(cpf, usuarios)

    if usuario:
        print("\n Conta criada com sucesso!")
        return {"agencia":agencia, "numero_conta":numero_conta, "usuario":usuario}

    print("\n@@@ Usuário não encontrado @@@")

def listar_contas(contas):
    for conta in contas:
        linha = f"""\
            Agência:\t {conta['agencia']}
            C/C\t\t {conta['numero_conta']}
            Titular\t\t {conta['usuario']['nome']}
        """
        print("=" * 100)
        print(linha)

while True:

    opcao = menu()

    match opcao:
        case "d":
            valor = float(input("Informe o valor do depósito: "))
            depositar(valor)
        case "s":
            valor = float(input("Informe o valor do saque: "))
            sacar(valor)
        case "e":
            deposito()
        case "nu":
            criar_usuario(usuarios)
        case "nc":
            numero_conta = len(contas) + 1
            conta = criar_conta(agencia,numero_conta,usuarios)

            if conta:
                contas.append(conta)
        case "lc":
            listar_contas(contas)
        case "q":
            break
        case _:
            print("Operação inválida, por favor selecione novamente a operação desejada.")



