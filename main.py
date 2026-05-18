tarefas = []


def adicionar_tarefa(descricao, urgencia="Média"):
    """
    Adiciona uma nova tarefa à lista.

    Parâmetros:
    descricao (str): descrição da tarefa
    urgencia (str): nível de urgência

    Retorno:
    dict: tarefa criada
    """

    tarefa = {
        "id": len(tarefas) + 1,
        "descricao": descricao,
        "status": "Pendente",
        "urgencia": urgencia
    }

    tarefas.append(tarefa)

    return tarefa


def listar_tarefas():
    """
    Lista todas as tarefas cadastradas.
    """

    if not tarefas:
        print("\nNenhuma tarefa cadastrada.")
        return

    print("\n===== LISTA DE TAREFAS =====")

    for tarefa in tarefas:
        print(
            f'ID: {tarefa["id"]} | '
            f'Descrição: {tarefa["descricao"]} | '
            f'Status: {tarefa["status"]} | '
            f'Urgência: {tarefa["urgencia"]}'
        )


def concluir_tarefa(id_tarefa):
    """
    Marca uma tarefa como concluída.
    """

    for tarefa in tarefas:

        if tarefa["id"] == id_tarefa:
            tarefa["status"] = "Concluída"

            print("\nTarefa concluída.")
            return

    print("\nTarefa não encontrada.")


def remover_tarefa(id_tarefa):
    """
    Remove uma tarefa da lista.
    """

    for tarefa in tarefas:

        if tarefa["id"] == id_tarefa:
            tarefas.remove(tarefa)

            print("\nTarefa removida.")
            return

    print("\nTarefa não encontrada.")


def menu():
    """
    Exibe o menu principal do sistema.
    """

    while True:

        print("\n===== GERENCIADOR DE TAREFAS =====")
        print("1 - Adicionar tarefa")
        print("2 - Listar tarefas")
        print("3 - Concluir tarefa")
        print("4 - Remover tarefa")
        print("5 - Sair")

        opcao = input("\nEscolha uma opção: ")

        if opcao == "1":

            descricao = input("Descrição da tarefa: ")
            urgencia = input("Urgência (Baixa/Média/Alta): ")

            adicionar_tarefa(
                descricao=descricao,
                urgencia=urgencia
            )

            print("\nTarefa adicionada com sucesso.")

        elif opcao == "2":

            listar_tarefas()

        elif opcao == "3":

            id_tarefa = int(input("Digite o ID da tarefa: "))

            concluir_tarefa(id_tarefa)

        elif opcao == "4":

            id_tarefa = int(input("Digite o ID da tarefa: "))

            remover_tarefa(id_tarefa)

        elif opcao == "5":

            print("\nEncerrando sistema...")
            break

        else:

            print("\nOpção inválida.")



menu()
