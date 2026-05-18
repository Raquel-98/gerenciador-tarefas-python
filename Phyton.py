from datetime import datetime

# Lista que armazenará todas as tarefas
tarefas = []

# Variável global para gerar IDs automáticos
proximo_id = 1


def adicionar_tarefa(descricao, prazo_final="", urgencia="Média"):
    """
    Adiciona uma nova tarefa à lista de tarefas.

    Parâmetros:
    descricao (str): descrição da tarefa.
    prazo_final (str): prazo final da tarefa.
    urgencia (str): nível de urgência da tarefa.

    Retorno:
    dict: retorna a tarefa criada.
    """

    global proximo_id

    tarefa = {
        "id": proximo_id,
        "descricao": descricao,
        "data_criacao": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "status": "Pendente",
        "prazo_final": prazo_final,
        "urgencia": urgencia
    }

    tarefas.append(tarefa)

    proximo_id += 1

    return tarefa


def listar_tarefas():
    """
    Lista todas as tarefas cadastradas no sistema.
    """

    if len(tarefas) == 0:
        print("\nNenhuma tarefa cadastrada.\n")
        return

    print("\n========== LISTA DE TAREFAS ==========")

    for indice, tarefa in enumerate(tarefas, start=1):

        print(f"""
Tarefa #{indice}

ID: {tarefa['id']}
Descrição: {tarefa['descricao']}
Data de Criação: {tarefa['data_criacao']}
Status: {tarefa['status']}
Prazo Final: {tarefa['prazo_final']}
Urgência: {tarefa['urgencia']}

---------------------------------------
""")


def concluir_tarefa(id_tarefa):
    """
    Marca uma tarefa como concluída.

    Parâmetros:
    id_tarefa (int): ID da tarefa.
    """

    for tarefa in tarefas:

        if tarefa["id"] == id_tarefa:

            tarefa["status"] = "Concluída"

            print("\nTarefa concluída com sucesso!\n")

            return True

    print("\nTarefa não encontrada.\n")

    return False


def remover_tarefa(id_tarefa):
    """
    Remove uma tarefa da lista.

    Parâmetros:
    id_tarefa (int): ID da tarefa que será removida.
    """

    for tarefa in tarefas:

        if tarefa["id"] == id_tarefa:

            tarefas.remove(tarefa)

            print("\nTarefa removida com sucesso!\n")

            return True

    print("\nTarefa não encontrada.\n")

    return False


def menu():
    """
    Exibe o menu principal do sistema e controla as operações.
    """

    while True:

        print("""
=========== SISTEMA DE GESTÃO DE TAREFAS ===========

1 - Adicionar tarefa
2 - Listar tarefas
3 - Marcar tarefa como concluída
4 - Remover tarefa
5 - Sair

====================================================
""")

        opcao = input("Escolha uma opção: ")

        # Adicionar tarefa
        if opcao == "1":

            descricao = input(
                "Digite a descrição da tarefa: "
            )

            prazo = input(
                "Digite o prazo final da tarefa: "
            )

            urgencia = input(
                "Digite a urgência (Baixa/Média/Alta): "
            )

            tarefa = adicionar_tarefa(
                descricao,
                prazo_final=prazo,
                urgencia=urgencia
            )

            print("\nTarefa adicionada com sucesso!")
            print(f"ID da tarefa: {tarefa['id']}\n")

        # Listar tarefas
        elif opcao == "2":

            listar_tarefas()

        # Concluir tarefa
        elif opcao == "3":

            try:

                id_tarefa = int(
                    input("Digite o ID da tarefa: ")
                )

                concluir_tarefa(id_tarefa)

            except ValueError:

                print("\nDigite apenas números.\n")

        # Remover tarefa
        elif opcao == "4":

            try:

                id_tarefa = int(
                    input(
                        "Digite o ID da tarefa para remover: "
                    )
                )

                remover_tarefa(id_tarefa)

            except ValueError:

                print("\nDigite apenas números.\n")

        # Encerrar sistema
        elif opcao == "5":

            print("\nEncerrando o sistema...")

            break

        # Opção inválida
        else:

            print("\nOpção inválida. Tente novamente.\n")


# Inicialização do sistema
menu()