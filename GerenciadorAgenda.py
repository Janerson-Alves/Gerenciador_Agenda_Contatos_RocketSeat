"""
Neste desafio, você reforçará de forma prática os conceitos que aprendemos no módulo "Introdução ao Python". Como se trata de um desafio, 
ele necessita de alguns conhecimentos além dos abordados nesse módulo, então é importante ter autonomia para conseguir pesquisar essas coisas caso não saiba como resolver. 
Por isso, lembre-se, tenha calma e acredite no seu processo.
"""

def adicionar_contato_agenda(contatos, nome_contato, telefone_contato):
    #Passando as informações do contato atravês de um dicionario
    contatos = {"Nome": nome_contato, "Numero de telefone" : telefone_contato, "Favorito" : False}
    #Adicionando o valor a lista
    agenda_telefonica.append(contatos)
    #Mostra na tela o contato salvo
    print(f"Contato {nome_contato} adicionado com sucesso a Agenda")
    return


def listar_agenda_contato():
    print("Lista de Contatos")
    for indice, contato in enumerate(agenda_telefonica, start=1):
        #Vefificando se o favorito e True, caso for ele coloca um check, caso contrario ele deixa vazio
        status = "✅" if contato["Favorito"] else " "
        #Pegando o nome do contato
        nome_contato = contato["Nome"]
        telefone_contato = contato["Numero de telefone"]
        #Mostrando as informações na tela.
        print(f"{indice} [{status}] {nome_contato} - {telefone_contato}")
    return

def editar_telefone_agenda(contatos, indice_contatos, novo_telefone):
    #Acessar o indice certo da agenda
    indice_contato_ajustado = int(indice_contatos) - 1
    #Adiciona o novo numero de telefone ao indice certo
    contatos[indice_contato_ajustado]["Numero de telefone"] = novo_telefone
    #Mostrando na tela o mensagem
    print(f"Contato {indice_contatos} atualizado para {novo_telefone}")

def deletar_contato_lista(agenda_telefonica):
    #Iterando sobre cada valor da lista
    for agenda in agenda_telefonica:
        #Verificia se o contato favorito esta como False
        if agenda["Favorito"] == False:
            #Remove o contato
            agenda_telefonica.remove(agenda)
    #Mostra na tela.
    print("Contatos não favoritados foram deletados com sucesso!")
    return

def marcar_contato_favorito(contatos, indice_contatos):
    #Acessar o indice certo da agenda
    indice_contato_ajustado = int(indice_contatos) - 1
    #Mudando o valor de Favoritos para True
    contatos[indice_contato_ajustado]["Favorito"] = True
    #Mostrando mensagem na tela
    print(f"Contato {indice_contato} marcado como favorito.")


#Lista de Agenda
agenda_telefonica = []

while True:
    print("####################Gerenciador de Agenda####################")
    print("1 - Adicionar Contato na Agenda")
    print("2 - Listar Contatos")
    print("3 - Editar Contato da Agenda")
    print("4 - Deletar Contato da Agenda")
    print("5 - Marcar Contato da Agenda Como Favorito")
    print("6 - Sair do Sistema")

    escolha = int(input("Digite a opção desejada: "))


    if escolha == 1:
        nome = input("Digite o nome do contato a ser adicionado: ")
        telefone = input("Digite o numero de telefone do contato: ")
        adicionar_contato_agenda(agenda_telefonica, nome, telefone)
    elif escolha == 2:
        listar_agenda_contato()
    elif escolha == 3:
        indice_contato = input("Digite o numero do contato na lista que deseja atualizar: ")
        novo_telefone = input("Digite o novo numero de telefone: ")
        editar_telefone_agenda(agenda_telefonica, indice_contato, novo_telefone)
        listar_agenda_contato()
    elif escolha == 4:
        deletar_contato_lista(agenda_telefonica)
        listar_agenda_contato()
    elif escolha == 5:
        indice_contato = input("Digite o numero do contato que deseja adicionar como favorito: ")
        marcar_contato_favorito(agenda_telefonica, indice_contato)
    elif escolha == 6:
        break