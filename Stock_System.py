import pickle
import os

class Piso:

    __proximo_id = 1

    def __init__(self, nome, quantidade_unitaria, comprimento_mm, largura_mm):
        self.__id = Piso.__proximo_id
        Piso.__proximo_id += 1
        self.__nome = nome
        self.__quantidade_unitaria = quantidade_unitaria
        self.__comprimento_mm = comprimento_mm
        self.__largura_mm = largura_mm

    def get_id(self):
        return self.__id

    def get_nome(self):
        return self.__nome

    def get_quantidade_unitaria(self):
        return self.__quantidade_unitaria

    def set_quantidade_unitaria(self, quantidade):
        self.__quantidade_unitaria = quantidade

    def set_nome(self, nome):
        self.__nome = nome

    def get_comprimento(self):
        return self.__comprimento_mm

    def set_comprimento(self, comprimento):
        self.__comprimento_mm = comprimento

    def get_largura(self):
        return self.__largura_mm

    def set_largura(self, largura):
        self.__largura_mm = largura

    def area_unitaria_em_metro_quadrado(self):
        return (self.__comprimento_mm * self.__largura_mm) / 1000000

    def area_total_no_estoque(self):
        return self.area_unitaria_em_metro_quadrado() * self.get_quantidade_unitaria()

    def mostrar(self):
        print(f"Codigo(id): {self.get_id()}")
        print(f"Nome: {self.get_nome()}")
        print(f"Dimensão(Comprimento x Largura): {self.__comprimento_mm}mm x {self.__largura_mm}mm")
        print(f"Quantidade unitária disponível no estoque: {self.get_quantidade_unitaria()}")
        print(f"Quantidade total em estoque em m²: {self.area_total_no_estoque():.2f}m²")

class Estoque:
    def __init__(self, arquivo="estoque.pkl"):
        self.arquivo = arquivo
        self.pisos = self.carregar()

        if self.pisos:
            Piso._Piso__proximo_id = max(
                piso.get_id() for piso in self.pisos
            ) + 1

    def adicionar_piso(self, piso):
        self.pisos.append(piso)
        self.salvar()

    def remover_piso(self, piso):
        self.pisos.remove(piso)
        self.salvar()

    def listar_pisos(self):
        return self.pisos

    def salvar(self):
        with open(self.arquivo, "wb") as arquivo:
            pickle.dump(self.pisos, arquivo)

    def carregar(self):
        if os.path.exists(self.arquivo):
            with open(self.arquivo, "rb") as arquivo:
                return pickle.load(arquivo)
        return []

    def buscar_por_id(self, id_piso):
        for piso in self.pisos:
            if piso.get_id() == id_piso:
                return piso
        return None

    def buscar_por_nome(self, nome):
        for piso in self.pisos:
            if nome.lower() in piso.get_nome().lower():
                return piso
        return None

estoque = Estoque()

class Funcionario:

    def __init__(self, nome):
        self.nome = nome

    def acessar_menu_de_estoque(self, estoque):
        while True:
            print(f"\n==================== Menu ({self.nome}) ==============================")
            print("1 - Cadastrar um novo piso no estoque")
            print("2 - Procurar pisos em estoque")
            print("3 - Listar todos os pisos em estoque")
            print("4 - Atualizar piso em estoque (apenas correção)")
            print("5 - Deletar pisos em estoque")
            print("6 - Registrar SAIDA de piso do estoque")
            print("7 - Registrar ENTRADA de piso do estoque")
            print("8 - Salvar estoque")
            print("9 - Sair do Menu")

            opcao = input_int("\nEscolha a opção: ")

            if opcao == 1: # -- cadastrar novo piso no sistema
                self.cadastrar_piso(estoque)

            if opcao == 2: # -- procurar piso no sistema
                self.procurar_piso(estoque)

            if opcao == 3: # -- listar pisos cadastrados no sistema
                self.listar_piso(estoque)

            if opcao == 4: # -- atualizar piso do sistema
                self.atualizar_piso(estoque)

            if opcao == 5: # -- deletar piso do sistema
                self.deletar_piso(estoque)

            if opcao == 6: # -- registrar SAIDA de piso no sistema
                self.registrar_saida_de_piso_do_estoque(estoque)

            if opcao == 7: # -- registrar ENTRADA de piso no sistema
                self.registrar_entrada_de_piso_do_estoque(estoque)

            if opcao == 8:
                self.salvar_estoque()

            if opcao == 9: # -- sair do menu
                self.sair_do_menu()
                break

    def cadastrar_piso(self, estoque): # -- opcao 1
        while True:
            nome = input("\nDigite o nome: ")
            quantidade_unitaria = input_int("Digite a quantidade em unidades: ")
            comprimento_mm = input_int("Digite o comprimento em milímetros: ")
            largura_mm = input_int("Digite a largura em milímetros: ")

            piso = Piso(nome, quantidade_unitaria, comprimento_mm, largura_mm)
            estoque.adicionar_piso(piso)
            print("Produto Cadastrado!")

            if not continuar_na_operacao("\nContinuar cadastrando?(s/n): "):
                break

    def procurar_piso(self, estoque): # -- opcao 2
        while True:
            piso = buscar_piso(estoque, "\nColoque o código do piso a ser procurado: ")

            if piso:
                piso.mostrar()

            if not continuar_na_operacao("\nContinuar procurando piso?(s/n): "):
                break

    def listar_piso(self, estoque): # -- opcao 3
            if not estoque.listar_pisos():
                print("\nNenhum piso cadastrado no estoque.")
            else:
                print(f"\n{len(estoque.listar_pisos())} piso(s) encontrado(s) no estoque:\n")
                for piso in estoque.listar_pisos():
                    print("--------------------------------------------------------")
                    piso.mostrar()
                print("========================================================")

    def atualizar_piso(self, estoque): # -- opcao 4
        while True:
            piso = buscar_piso(estoque, "\nColoque o código do piso a ser atualizado: ")

            if piso:
                print("\nPiso encontrado:")
                piso.mostrar()

                print("\nO que deseja corrigir?")
                print("1 - Nome")
                print("2 - Comprimento")
                print("3 - Largura")
                campo = input_int("\nEscolha o campo: ")

                if campo == 1:
                    piso.set_nome(input("Novo nome: "))
                    estoque.salvar()
                    print("Nome atualizado!")
                elif campo == 2:
                    piso.set_comprimento(input_int("Novo comprimento em milímetros: "))
                    estoque.salvar()
                    print("Comprimento atualizado!")
                elif campo == 3:
                    piso.set_largura(input_int("Nova largura em milímetros: "))
                    estoque.salvar()
                    print("Largura atualizada!")
                else:
                    print("Campo inválido.")

            if not continuar_na_operacao("\nContinuar atualizando?(s/n): "):
                break

    def deletar_piso(self, estoque): # -- opcao 5
        while True:
            piso = buscar_piso(estoque, "\nColoque o código do piso a ser deletado: ")

            if piso:
                print("\nPiso encontrado:")
                piso.mostrar()

                confirmacao = input("\nTem certeza que deseja deletar esse piso?(s/n): ")
                if confirmacao.lower() == "s":
                    estoque.remover_piso(piso)
                    print("Piso deletado com sucesso!")
                else:
                    print("Operação cancelada.")

            if not continuar_na_operacao("\nContinuar deletando?(s/n): "):
                break

    def registrar_saida_de_piso_do_estoque(self, estoque): # -- opcao 6
        while True:
            piso = buscar_piso(estoque, "\nColoque o código do piso para registrar a saída(em unidades): ")

            if piso:
                print(f"\nEstoque atual: {piso.get_quantidade_unitaria()} unidade(s)")
                quantidade_saida = input_int("Quantidade de saída: ")

                if quantidade_saida <= piso.get_quantidade_unitaria():
                    piso.set_quantidade_unitaria(piso.get_quantidade_unitaria() - quantidade_saida)
                    estoque.salvar()
                    print(f"Saída registrada! Novo estoque: {piso.get_quantidade_unitaria()} unidade(s)")
                else:
                    print(f"Estoque insuficiente. Disponível: {piso.get_quantidade_unitaria()} unidade(s).")

            if not continuar_na_operacao("\nContinuar registrando saída?(s/n): "):
                break

    def registrar_entrada_de_piso_do_estoque(self, estoque): # -- opcao 7
        while True:
            piso = buscar_piso(estoque, "\nColoque o código do piso para registrar a entrada(em unidades): ")

            if piso:
                print(f"\nEstoque atual: {piso.get_quantidade_unitaria()} unidade(s)")
                quantidade_entrada = input_int("Quantidade de entrada: ")

                piso.set_quantidade_unitaria(piso.get_quantidade_unitaria() + quantidade_entrada)
                estoque.salvar()
                print(f"Entrada registrada! Novo estoque: {piso.get_quantidade_unitaria()} unidade(s)")

            if not continuar_na_operacao("\nContinuar registrando entrada?(s/n): "):
                break

    def salvar_estoque(self): # -- opcao 8
        estoque.salvar()
        print("Estoque salvo com sucesso!")

    def sair_do_menu(self): # -- opcao 9
        print("\nSaindo do menu...")

class Administrador(Funcionario):
    def __init__(self, nome):
        super().__init__(nome)

    def acessar_menu_de_estoque(self, estoque):
        return super().acessar_menu_de_estoque(estoque)

    def cadastrar_piso(self, estoque):
        return super().cadastrar_piso(estoque)

    def procurar_piso(self, estoque):
        return super().procurar_piso(estoque)

    def listar_piso(self, estoque):
        return super().listar_piso(estoque)

    def atualizar_piso(self, estoque):
        return super().atualizar_piso(estoque)

    def deletar_piso(self, estoque):
        return super().deletar_piso(estoque)

    def registrar_saida_de_piso_do_estoque(self, estoque):
        return super().registrar_saida_de_piso_do_estoque(estoque)

    def registrar_entrada_de_piso_do_estoque(self, estoque):
        return super().registrar_entrada_de_piso_do_estoque(estoque)

    def sair_do_menu(self):
        return super().sair_do_menu()

class Operador(Funcionario):
    def __init__(self, nome):
        super().__init__(nome)

    def acessar_menu_de_estoque(self, estoque):
        return super().acessar_menu_de_estoque(estoque)

    def cadastrar_piso(self, estoque):
        print("============================================================================")
        print("\noperadores não tem permissão para acessar essa opcão!!!")
        print("opções permitidas: 6, 7 e 8")

    def procurar_piso(self, estoque):
        print("============================================================================")
        print("\noperadores não tem permissão para acessar essa opcão!!!")
        print("opções permitidas: 6, 7 e 8")

    def listar_piso(self, estoque):
        print("============================================================================")
        print("\noperadores não tem permissão para acessar essa opcão!!!")
        print("opções permitidas: 6, 7 e 8")

    def atualizar_piso(self, estoque):
        print("============================================================================")
        print("\noperadores não tem permissão para acessar essa opcão!!!")
        print("opções permitidas: 6, 7 e 8")

    def deletar_piso(self, estoque):
        print("============================================================================")
        print("\noperadores não tem permissão para acessar essa opcão!!!")
        print("opções permitidas: 6, 7 e 8")

    def registrar_saida_de_piso_do_estoque(self, estoque):
        return super().registrar_saida_de_piso_do_estoque(estoque)

    def registrar_entrada_de_piso_do_estoque(self, estoque):
        return super().registrar_entrada_de_piso_do_estoque(estoque)

    def sair_do_menu(self):
        return super().sair_do_menu()


# --- Funções Auxiliares para o programa

def input_int(mensagem): # --- assegura que em inputs q pede numero vai receber numero
    while True:
        try:
            return int(input(mensagem))
        except ValueError:
            print("Entrada inválida! Por favor, digite um número inteiro.")

def buscar_piso(estoque, mensagem_id): # --- funcao q busca o piso ou por nome ou id
    print("\nComo deseja buscar?")
    print("1 - Por Código (ID)")
    print("2 - Por Nome")
    tipo_busca = input_int("\nEscolha a opção: ")

    if tipo_busca == 1:
        busca_id = input_int(mensagem_id)
        for piso in estoque.listar_pisos():
            if piso.get_id() == busca_id:
                return piso

    elif tipo_busca == 2:
        busca_nome = input("\nDigite o nome do piso: ").strip().lower()
        for piso in estoque.listar_pisos():
            if busca_nome in piso.get_nome().lower():
                return piso

    else:
        print("\nOpção de busca inválida.")

    print("\nPiso não foi encontrado.")
    return None

def continuar_na_operacao(mensagem):
    vai_continuar = input(mensagem)
    if vai_continuar.lower() != "s":
        print("============================================================================")
        return False
    return True

# --- Criacao manual dos objetos para rodar o programa

admin1 = Administrador("Joao (admin)")
admin1.acessar_menu_de_estoque(estoque)

""" operador1 = Operador("Pedro (operador)")
operador1.acessar_menu_de_estoque(estoque) """