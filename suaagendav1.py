#Trabalho "Sua Agenda", grupo 11
#Integrantes: Artur Garrêto, João Neto, Paulo, Enzzo
#Matrículas (respectivamente):
#K = 58

#Autor: Artur
DIAS = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta'] #Lista com os dias úteis da semana.
HORARIOS = [f'{hora:02d}:00' for hora in range(14, 23)] #Definição do formato dos horários, que está limitado a dois algarismos e em um limite entre 14 e 22.

#(IA) Estrutura das matrizes, definindo os espaços vazios dos horários para "Livres", quando o dia é diferente de Quinta. Quando os horários pertencerem ao dia "Quinta", os espaços vazios serão "Bloqueados"
agendas = {
    'Artur': [['0' for _ in HORARIOS] if dia != 'Quinta' else ['Bloqueado' for _ in HORARIOS] for dia in DIAS],
    'João Neto': [['0' for _ in HORARIOS] if dia != 'Quinta' else ['Bloqueado' for _ in HORARIOS] for dia in DIAS],
    'Paulo': [['0' for _ in HORARIOS] if dia != 'Quinta' else ['Bloqueado' for _ in HORARIOS] for dia in DIAS],
    'Enzzo': [['0' for _ in HORARIOS] if dia != 'Quinta' else ['Bloqueado' for _ in HORARIOS] for dia in DIAS],
}

#Autor: Artur
def agendaA():
    texto = 'AGENDA DE ARTUR'

    #Três linhas para criar o cabeçalho da agenda.
    print("=" * 110)
    print(texto.center(100))
    print("=" * 110)

    print(f"{'Dia':<10} | " + '|'.join(f'{hora:<9}' for hora in HORARIOS)) #Definição da estética da matriz, com a palavra "Dia" se posicionando dez caracteres à esquerda. O ".join" serve para juntar a variável hora na linha da palavra "Dia".
    print('-' * 110) #Separador dos horários e as grades de horários disponíveis e bloqueados.

    #(IA) Agora, a atribuição dos dias das semanas com as grades.
    for i, dia in enumerate(DIAS): #"enumerate" irá percorrer a lista, e atribuir a posição da agenda de acordo com seu indíce na lista, e com o "i" definindo suas posições. (0 = segunda, 1 = terça, etc.)
        linha = f'{dia:<10} | ' + "|".join(f'{agendas['Artur'][i][j]:<9}' for j in range(len(HORARIOS))) #Posição das variáveis e espaços nas linhas. "range(len" irá contar a quantidade de elementos em "HORARIOS", e "j" irá assumir esse valor em sequência.
        print(linha)

    print('Legenda:   0 - Livre    1 - Ocupado')

#Autor: Artur
def agendaJ():
    texto = 'AGENDA DE JOÂO'
    print("=" * 110)
    print(texto.center(100))
    print("=" * 110)
    print(f"{'Dia':<10} | " + '|'.join(f'{hora:<9}' for hora in HORARIOS))
    print('-' * 110)
    for i, dia in enumerate(DIAS):
        linha = f'{dia:<10} | ' + "|".join(f'{agendas['João Neto'][i][j]:<9}' for j in range(len(HORARIOS)))
        print(linha)

    print('\nLegenda:   0 - Livre    1 - Ocupado')

#Autor: Artur
def agendaP():
    texto = 'AGENDA DE PAULO'
    print("=" * 110)
    print(texto.center(100))
    print("=" * 110)
    print(f"{'Dia':<10} | " + '|'.join(f'{hora:<9}' for hora in HORARIOS))
    print('-' * 110)
    for i, dia in enumerate(DIAS):
        linha = f'{dia:<10} | ' + "|".join(f'{agendas['Paulo'][i][j]:<9}' for j in range(len(HORARIOS)))
        print(linha)

    print('Legenda:   0 - Livre    1 - Ocupado')

#Autor: Artur
def agendaE():
    texto = 'AGENDA DE ENZZO'
    print("=" * 110)
    print(texto.center(100))
    print("=" * 110)
    print(f"{'Dia':<10} | " + '|'.join(f'{hora:<9}' for hora in HORARIOS))
    print('-' * 110)
    for i, dia in enumerate(DIAS):
        linha = f'{dia:<10} | ' + "|".join(f'{agendas['Enzzo'][i][j]:<9}' for j in range(len(HORARIOS)))
        print(linha)

    print('Legenda:   0 - Livre    1 - Ocupado')

#[IA]
# Autor: Artur
def selecionar_agenda():

    #Menu das escolhas que das agenas que o usuário irá escolher.
    print("\nEscolha a agenda:")
    print("1 - Artur")
    print("2 - João Neto")
    print("3 - Paulo")
    print("4 - Enzzo")

    #Código onde o usuário irá digitar a opção desejada, sendo elas as agendas já definidas, e assosciando as opções aos nomes das agendas.
    opcao = input("Digite sua opção: ").strip()
    agendas_por_opcao = {
        "1": "Artur",
        "2": "João Neto",
        "3": "Paulo",
        "4": "Enzzo",
    }

    #Se a opçãoo digitada não estiver na "agendas", o sistema exibirá "Opção inválida", e volta como vazio. Depois, retorna ao usuário a escolha das oopções.
    if opcao not in agendas_por_opcao:
        print("Opção inválida!")
        return None

    return agendas_por_opcao[opcao]

# Autor: Paullo
def exibir_dias():
    print("\nDias disponíveis para agendamento:")

    dia_bloqueado = 58 % 5

    for i in range(5):
        if i == dia_bloqueado:
            print(f"{i + 1} - {DIAS[i]} (BLOQUEADO)")
        else:
            print(f"{i + 1} - {DIAS[i]}")

# Autor: Paullo
def exibir_horarios(dia, agenda_pessoa):
    print(f"\nHorários de {DIAS[dia]}:")

    for i in range(len(HORARIOS)):
        if agendas[agenda_pessoa][dia][i] == '0':
            situacao = "LIVRE"
        else:
            situacao = "OCUPADO"

        print(f"{i + 1} - {HORARIOS[i]} ({situacao})")


# Autor: Paullo
def identificar_horario(dia, horario):

    # Remove espaços e padroniza o horário digitado.
    horario = horario.strip()

    # Permite digitar apenas a hora, como 14.
    if horario.isdigit():
        horario = f"{int(horario):02d}:00"

    # Procura o horário na lista.
    for i, h in enumerate(HORARIOS):
        if h == horario:
            return i

    return -1

# [IA] Sugestão revisada pelo grupo.
# Autor: Paullo
def selecionar_dia():
    exibir_dias()

    try:
        dia = int(input("\nEscolha o dia (1 a 5): ")) - 1
    except ValueError:
        print("Digite um número válido!")
        return -1

    if dia < 0 or dia >= 5:
        print("Dia inválido!")
        return -1

    if dia == 58 % 5:
        print("Esse dia está bloqueado para reuniões!")
        return -1

    return dia


# [IA] Sugestão revisada pelo grupo.
# Autor: Paullo
def agendar_reuniao():
    agenda_pessoa = selecionar_agenda()

    if agenda_pessoa is None:
        return

    dia = selecionar_dia()

    if dia == -1:
        return

    exibir_horarios(dia, agenda_pessoa)

    horario = input("\nDigite o horário (exemplo: 14:00 ou 14): ")

    indice = identificar_horario(dia, horario)

    if indice == -1:
        print("Horário inválido!")
        return

    if agendas[agenda_pessoa][dia][indice] != '0':
        print("Esse horário já está ocupado!")
    else:
        agendas[agenda_pessoa][dia][indice] = '1'
        print("Reunião agendada com sucesso!")

# Autor: Paullo
def cancelar_reuniao():
    agenda_pessoa = selecionar_agenda()

    if agenda_pessoa is None:
        return

    dia = selecionar_dia()

    if dia == -1:
        return

    exibir_horarios(dia, agenda_pessoa)

    horario = input("\nDigite o horário que deseja cancelar (exemplo: 14:00): ")

    indice = identificar_horario(dia, horario)

    if indice == -1:
        print("Horário inválido!")
        return

    if agendas[agenda_pessoa][dia][indice] == '0':
        print("Esse horário já está livre!")
    else:
        agendas[agenda_pessoa][dia][indice] = '0'
        print("Reunião cancelada com sucesso!")


#Autor: Artur
def exibir_agenda():
    #Criação do loop e do menu interativo.
    while True:
        print('''\nEscolha qual agenda visualizar:
        1 - Artur
        2 - João Neto
        3 - Paulo
        4 - Enzzo
        5 - Retornar ao menu''')

        #Usuário digita a opção desejada, com a alternativa de retornar ao menu principal. Além disso, se o usuário digitar o valor e uma opção inválida, o sistema avisará cada cenário de forma específica.
        opcaoa = int(input("Digite sua opção: "))
        try:
            if opcaoa == 1:
                agendaA()
            elif opcaoa == 2:
                agendaJ()
            elif opcaoa == 3:
                agendaP()
            elif opcaoa == 4:
                agendaE()
            elif opcaoa == 5:
                break
                menu()
            else:
                print('Opção inválida!')
        except ValueError:
            print("Valor invalido!")

#(IA)
#Autor: Artur
def horarios_comum(lista_nomes = ["Artur", "João Neto", "Paulo", "Enzzo"]): #Lista dos nomes das agendas

    #Visual da agenda, semelhante ao apresentado anteriormente
    print('=' * 110)
    text = (f"Horários livres em comum de {', '.join(lista_nomes)}")
    print(text.center(100))
    print('=' * 110)
    print(f'{'Dia':<10} | ' + ' | '.join(f'{hora:<9}' for hora in HORARIOS))
    print("-" * 110)

    for i, dia in enumerate(DIAS): #Armazena os valores dos horários de cada dia na semana
        valores = []
        for j in range(len(HORARIOS)):
            #Se for quinta-feira, dias aparecerão como bloqueados. "Continue" faz com que o código continue rodando para o código em seguida.
            if dia == 'Quinta':
                valores.append('Bloqueado')
                continue

            #Sistema assume que todos os horários estão livres
            em_comum = True
            for nome in lista_nomes:
                #Se uma das agendas estiver com um valor diferente de 0 (Livre), "em_comum" será falso.
                if agendas[nome][i][j] != '0':
                    em_comum = False
                    break

            if em_comum:
                valores.append('0') #Se os horários estiverem livres em comum, será 0.
            else:
                valores.append('1') #Se estiver ocupado por pelo menos um integrante, será 1.

        linha2 = f'{dia:<10} | ' + ' | '.join(f'{status:<9}' for status in valores) #Formatação da linha, juntando com o status dos valores já definidos pelos horários livres em comum.
        print(linha2)

    print("Legenda:    0 - Livre em comum    1 - Ocupado / Indisponível")

#Autor: Artur e Paullo
def menu():
    #Criação do loop, até o usuário digitar uma opção.
    while True:

        #Menu interativo com 5 opções.
        print('''Escolha a opção:
        1 - Exibir agendas
        2 - Agendar reuniões
        3 - Desmarcar reuniões
        4 - Exibir horários livres em comum
        5 - Sair''')

        #Atribuição das funções criadas a cada sua respectiva opção. Além de exibir "Opção inválida" se o valor que o usuário digitar for inválido.
        opcao = input("Digite sua opção: ").strip()
        if opcao == '1':
            exibir_agenda()
        elif opcao == '2':
            agendar_reuniao()
        elif opcao == '3':
            cancelar_reuniao()
        elif opcao == '4':
            horarios_comum()
        elif opcao == '5':
            print('Obrigado! Volte Sempre!')
            break
        else:
            print("Opção inválida!")

#Autor: Artur
#Serve para a função "menu" ser a primeira a ser executada.
if __name__ == '__main__':
    menu()
