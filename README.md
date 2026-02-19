# Banco de Horas - pt-BR

Esse software foi desenvolvido para estudo e para um possível uso interno na Indústria de Calçados Wirth LTDA.
Desenvolvido com o objetivo de permitir que o usuário consulte o saldo de banco de horas de funcionários, seja pelo nome ou pelo número do crachá, com conexão direta ao banco de dados Oracle.

## ✅ Principais vantagens

A principal vantagem da utilização desse software é a privacidade que o usuário possui ao usar um sistema offline que roda localmente em sua máquina, consultando diretamente o banco de dados Oracle da empresa sem expor dados em serviços externos.
Além disso, o sistema conta com um **modo de testes** que permite executar e validar a interface sem necessidade de conexão com o banco de dados.

## 🚀 Começando

Essas instruções permitirão que você obtenha uma cópia do projeto em operação na sua máquina local para fins de desenvolvimento e teste.

## 📝 Como executar o software

Caso deseje somente executar o sistema, o executável está localizado em:

-> Banco de Horas <br>
-> dist <br>
-> Banco de Horas.exe

Basta salvar o arquivo em sua área de trabalho e ele estará pronto para uso!

> ⚠️ **Atenção:** antes de usar em produção, abra o arquivo `banco_dados.py` e configure suas credenciais Oracle e altere `MODO_TESTE = False`.

## 🔨 Como foi feito

O software foi feito usando Python e bibliotecas como oracledb e Tkinter.
Abaixo você encontra um passo a passo de como instalar as bibliotecas, rodar o código e criar um executável.

***1*** - Instale o Python (link disponível no trecho "Construído com"). <br>
***2*** - Instale a sua IDE de preferência. <br>
***3*** - Instale a biblioteca oracledb abrindo o CMD ou o terminal de sua IDE e digitando o comando `pip install oracledb`. <br>
***4*** - Instale o PyInstaller com o comando `pip install pyinstaller`. <br>
***5*** - Após as etapas acima, configure suas credenciais no arquivo `banco_dados.py` (usuário, senha, DSN) e defina `MODO_TESTE = True` para testar sem banco de dados, ou `False` para conectar ao Oracle. <br>
***6*** - Para testar se o código e a interface estão como desejado, abra o terminal de sua IDE ou o CMD e execute o comando `python main.py`. <br>
***7*** - Para gerar o executável, certifique-se de que o arquivo `Banco de Horas.spec` está na mesma pasta dos demais arquivos do projeto e execute o comando `pyinstaller "Banco de Horas.spec"`. <br>
***8*** - O executável gerado estará disponível na pasta `dist/` com o nome `Banco de Horas.exe`. <br>

## ⚙️ Estrutura do projeto

```
src/
├── main.py              # Ponto de entrada da aplicação
├── interface.py         # Interface gráfica (Tkinter)
├── banco_dados.py       # Conexão e consultas ao Oracle
├── Banco de Horas.spec  # Configuração do PyInstaller
└── requirements.txt     # Dependências do projeto
```

## 🛠 Construído com

* [VSCode](https://code.visualstudio.com/) - IDE usada.
* [Python](https://www.python.org/) - Linguagem de programação usada.
* [oracledb](https://python-oracledb.readthedocs.io/en/latest/) - Biblioteca usada para conexão com o banco de dados Oracle (modo Thin, sem necessidade de instalar o Instant Client).
* [Tkinter](https://docs.python.org/3/library/tkinter.html) - Biblioteca usada para a interface gráfica.
* [PyInstaller](https://pyinstaller.org/en/stable/) - Utilizado para criar o executável em Python.

## ✒ Autores

* **Luis Henrique Lehr** - *Desenvolvimento* - [LuisLehr](https://github.com/LuisLehr)

---

# Banco de Horas - en-US

This software was developed for study and for possible internal use at Wirth LTDA Footwear Industry.
It was designed to allow users to check employee work-hour bank balances, either by name or badge number, with a direct connection to the Oracle database.

## ✅ Main Advantages

The main advantage of using this software is the privacy afforded by an offline system that runs locally on the user's machine, querying the company's Oracle database directly without exposing data to external services.
Additionally, the system includes a **test mode** that allows the interface to be run and validated without requiring a database connection.

## 🚀 Getting Started

These instructions will allow you to get a working copy of the project on your local machine for development and testing purposes.

## 📝 How to run the software

If you just want to run the system, the executable is located at:

-> Banco de Horas <br>
-> dist <br>
-> Banco de Horas.exe

Simply save the file to your desktop and it will be ready to use!

> ⚠️ **Note:** Before using in production, open `banco_dados.py`, configure your Oracle credentials, and set `MODO_TESTE = False`.

## 🔨 How it was made

The software was built using Python and libraries such as oracledb and Tkinter.
Below you will find a step-by-step guide on how to install the libraries, run the code, and create an executable file.

***1*** - Install Python (link available in the "Built with" section). <br>
***2*** - Install your preferred IDE. <br>
***3*** - Install the oracledb library by opening CMD or your IDE's terminal and typing `pip install oracledb`. <br>
***4*** - Install PyInstaller using the command `pip install pyinstaller`. <br>
***5*** - After the steps above, configure your credentials in `banco_dados.py` (user, password, DSN) and set `MODO_TESTE = True` to test without a database, or `False` to connect to Oracle. <br>
***6*** - To test if the code and interface are working as expected, open your IDE's terminal or CMD and run `python main.py`. <br>
***7*** - To generate the executable, make sure the `Banco de Horas.spec` file is in the same folder as the other project files, then run `pyinstaller "Banco de Horas.spec"`. <br>
***8*** - The generated executable will be available in the `dist/` folder as `Banco de Horas.exe`. <br>

## ⚙️ Project structure

```
src/
├── main.py              # Application entry point
├── interface.py         # Graphical interface (Tkinter)
├── banco_dados.py       # Oracle connection and queries
├── Banco de Horas.spec  # PyInstaller configuration
└── requirements.txt     # Project dependencies
```

## 🛠 Built with

* [VSCode](https://code.visualstudio.com/) - IDE used.
* [Python](https://www.python.org/) - Programming language used.
* [oracledb](https://python-oracledb.readthedocs.io/en/latest/) - Library used for Oracle database connection (Thin mode, no Instant Client required).
* [Tkinter](https://docs.python.org/3/library/tkinter.html) - Library used for the graphical interface.
* [PyInstaller](https://pyinstaller.org/en/stable/) - Used to create a Python executable.

## ✒ Authors

* **Luis Henrique Lehr** - *Development* - [LuisLehr](https://github.com/LuisLehr)
