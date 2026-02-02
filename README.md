# Gerenciador de Contatos em Python

Este é um projeto prático de um **Gerenciador de Contatos** via linha de comando. O foco principal é a aplicação de conceitos de manipulação de arquivos (I/O), modularização de código e tratamento de dados em memória utilizando listas e dicionários.

## 🚀 Funcionalidades

- **Persistência de Dados**: Os contatos são armazenados em um arquivo `contatos.txt`, garantindo que as informações sejam mantidas entre diferentes sessões de uso.
- **Visualização**: Exibição organizada de todos os nomes e números de telefone cadastrados.
- **Cadastro Dinâmico**: Interface simples para inserção de novos contatos em tempo de execução.
- **Interface Organizada**: Limpeza automática do console para melhorar a experiência de navegação no menu.

## 🛠️ Tecnologias Utilizadas

- **Python 3.x**
- **Módulo `os`**: Utilizado para gerenciar a limpeza da interface no terminal.
- **Persistência em TXT**: Estrutura de dados persistida com delimitadores para fácil leitura e escrita.

## 📂 Estrutura do Projeto

- `main.py`: O ponto de entrada da aplicação. Contém o loop principal e a lógica de navegação do menu.
- `funcoes.py`: Módulo responsável pela lógica de negócio, incluindo o carregamento, exibição, adição e salvamento dos dados.
- `contatos.txt`: Base de dados local onde os registros são salvos no formato `nome;numero`.

## 📋 Menu de Opções

O sistema opera através de um menu numérico intuitivo:
1. **Ver lista**: Lista todos os contatos atualmente carregados no sistema.
2. **Adicionar contato**: Permite a entrada de novos dados (Nome e Telefone).
3. **Salvar e sair**: Persiste todas as alterações feitas durante a sessão no arquivo local e encerra o programa.

---

### ⚠️ Observação Técnica
O projeto foi configurado com o comando `os.system("cls")`, voltado para ambientes **Windows**. Para usuários de sistemas **Unix (Linux/macOS)**, recomenda-se a alteração para `os.system("clear")` para garantir a limpeza correta da tela.

---
*Projeto desenvolvido para fins de estudo e aprimoramento em lógica de programação e manipulação de arquivos.*