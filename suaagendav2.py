#Trabalho "Sua Agenda", grupo 11
#Integrantes: Artur Garrêto, João Neto, Paulo, Enzzo
#Matrículas (respectivamente): 126100485, 126100382, 126100784, 126100047
#K = 58

#Autor: Artur
DIAS = ['Segunda', 'Terça', 'Quarta', 'Quinta', 'Sexta'] #Lista com os dias úteis da semana.
HORARIOS = [f'{hora:02d}:00' for hora in range(14, 23)] #Definição do formato dos horários, que está limitado a dois algarismos e em um limite entre 14 e 22.

#(IA) Estrutura das matrizes, definindo os espaços vazios dos horários para "Livres".
agendas = {
    'Artur': [['0' for _ in HORARIOS] for dia in DIAS],
    'João Neto': [['0' for _ in HORARIOS] for dia in DIAS],
    'Paulo': [['0' for _ in HORARIOS] for dia in DIAS],
    'Enzzo': [['0' for _ in HORARIOS] for dia in DIAS],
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
    while True:
        #Menu das escolhas que das agendas que o usuário irá escolher.
        print("\nEscolha a agenda:")
        print("1 - Artur")
        print("2 - João Neto")
        print("3 - Paulo")
        print("4 - Enzzo")
        print('5 - Retornar ao menu')

        #Código onde o usuário irá digitar a opção desejada, sendo elas as agendas já definidas, e assosciando as opções aos nomes das agendas.
        opcao = input("Digite sua opção: ").strip()
        agendas_por_opcao = {
            "1": "Artur",
            "2": "João Neto",
            "3": "Paulo",
            "4": "Enzzo",
        }

        #Usuário voltará ao menu.
        if opcao == '5':
            return None

        # Se a opçãoo digitada não estiver na "agendas", o sistema exibirá "Opção inválida", e volta como vazio. Depois, retorna ao usuário a escolha das oopções.
        if opcao not in agendas_por_opcao:
            print("Opção inválida!")
            continue

        return agendas_por_opcao[opcao]

# Autor: Paullo
def exibir_dias():
    # Mostra ao usuário os dias da semana que podem ser escolhidos.
    print("\nDias disponíveis para agendamento:")

    # Calcula qual dia ficará bloqueado usando o resto da divisão de K por 5.
    dia_bloqueado = 58 % 5

    # Percorre as cinco posições da lista de dias.
    for i in range(5):
        # Se a posição atual for a posição bloqueada, informa isso na tela.
        if i == dia_bloqueado:
            print(f"{i + 1} - {DIAS[i]} (BLOQUEADO)")
        # Caso contrário, mostra o dia normalmente como disponível.
        else:
            print(f"{i + 1} - {DIAS[i]}")

# Autor: Paullo
def exibir_horarios(dia, agenda_pessoa):
    # Exibe o nome do dia escolhido, usando seu índice na lista DIAS.
    print(f"\nHorários de {DIAS[dia]}:")

    # Percorre todos os horários cadastrados na lista HORARIOS.
    for i in range(len(HORARIOS)):
        # Consulta a matriz da pessoa: o valor '0' representa horário livre.
        if agendas[agenda_pessoa][dia][i] == '0':
            situacao = "LIVRE"
        # Qualquer outro valor indica que o horário não está livre.
        else:
            situacao = "OCUPADO"

        # Mostra o horário e sua situação.
        print(f"{HORARIOS[i]} ({situacao})")


# Autor: Paullo
def identificar_horario(dia, horario):
    # Remove espaços extras que possam ter sido digitados antes ou depois do horário.
    horario = horario.strip()

    # Permite que o usuário digite somente a hora, por exemplo: 14.
    if horario.isdecimal() and len(horario) <= 2:
        # Converte o número para o formato HH:00, por exemplo, 14 vira 14:00.
        horario = f"{int(horario):02d}:00"

    # Percorre a lista de horários procurando aquele que foi informado.
    for i, h in enumerate(HORARIOS):
        # Quando encontra o horário, retorna sua posição na lista.
        if h == horario:
            return i

    # Retorna -1 quando o horário digitado não existe na lista.
    return -1

# [IA] Sugestão revisada pelo grupo.
# Autor: Paullo
def selecionar_dia():
    # Mostra os dias da semana e informa qual deles está bloqueado.
    exibir_dias()

    # Repete a solicitação enquanto o usuário precisar escolher um dia.
    while True:
        try:
            # Recebe o número escolhido e subtrai 1 para usar como índice da lista.
            dia = int(input("Escolha o dia (1 a 5): ")) - 1
        except ValueError:
            # Trata o caso em que o usuário digita letras ou outro valor não numérico.
            print("Digite um número válido!")
            continue

        # Verifica se o índice está dentro das cinco posições válidas (0 a 4).
        if dia < 0 or dia >= 5:
            print("Dia inválido!")
            continue

        # Impede a seleção do dia bloqueado, calculado a partir do valor K.
        if dia == 58 % 5:
            print("Esse dia está bloqueado para reuniões!")
            continue

        # Retorna o índice do dia escolhido para ser usado nas outras funções.
        return dia


# [IA] Sugestão revisada pelo grupo.
# Autor: Paullo
def agendar_reuniao():
    # Permite escolher de qual integrante será a agenda utilizada.
    agenda_pessoa = selecionar_agenda()

    # Se o usuário voltar ao menu sem escolher uma pessoa, encerra esta função.
    if agenda_pessoa is None:
        return

    # Solicita o dia da reunião e recebe seu índice na lista DIAS.
    dia = selecionar_dia()

    # Mostra quais horários estão livres ou ocupados no dia escolhido.
    exibir_horarios(dia, agenda_pessoa)

    # Loop da escolha de horários.
    while True:
        # Recebe o horário que o usuário deseja reservar.
        horario = input("\nDigite o horário (exemplo: 14:00 ou 14): ")

        # Converte o horário digitado em sua posição correspondente na lista HORARIOS.
        indice = identificar_horario(dia, horario)

        # Se o horário for inválido, pede outro.
        if indice == -1:
            print("Horário inválido!")
            continue

        # Verifica se o espaço escolhido já está ocupado.
        if agendas[agenda_pessoa][dia][indice] != '0':
            print("Esse horário já está ocupado!")
            continue
        else:
            # Altera o valor da matriz para '1', indicando que o horário foi ocupado.
            agendas[agenda_pessoa][dia][indice] = '1'
            print("Reunião agendada com sucesso!")

        return

# Autor: Paullo
def cancelar_reuniao():
    # Permite escolher de qual integrante será a agenda utilizada.
    agenda_pessoa = selecionar_agenda()

    # Se nenhuma pessoa for selecionada, retorna ao fluxo anterior.
    if agenda_pessoa is None:
        return

    # Solicita o dia em que a reunião está marcada.
    dia = selecionar_dia()

    # Exibe os horários do dia para ajudar o usuário a localizar a reunião.
    exibir_horarios(dia, agenda_pessoa)

    while True:
        horario = input("\nDigite o horário que deseja cancelar (exemplo: 14:00 ou 14): ")
        indice = identificar_horario(dia, horario)

        if indice != -1:
            break

        print("Horário inválido!")

    # Verifica se o horário já estava livre antes de tentar cancelar.
    if agendas[agenda_pessoa][dia][indice] == '0':
        print("Esse horário já está livre!")
    else:
        # Altera o valor para '0', deixando o horário disponível novamente.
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
        opcaoa = input("Digite sua opção: ").strip()
        if opcaoa == '1':
            agendaA()
        elif opcaoa == '2':
            agendaJ()
        elif opcaoa == '3':
            agendaP()
        elif opcaoa == '4':
            agendaE()
        elif opcaoa == '5':
            break
        else:
            print('Opção inválida!')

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

        #Atribuição das funções criadas a sua respectiva opção. Além de exibir "Opção inválida" se o valor que o usuário digitar for inválido.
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
