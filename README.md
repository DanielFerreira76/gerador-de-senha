# Gerador de Senhas em Python

Um gerador de senhas aleatórias desenvolvido em **Python**, com opções de personalização e validação de entradas. O projeto permite criar senhas de acordo com as preferências do usuário, escolhendo o tamanho e os tipos de caracteres que deseja incluir.

## Sobre o projeto

Este projeto foi desenvolvido com o objetivo de praticar conceitos fundamentais da linguagem Python por meio de uma aplicação interativa executada no terminal.

O programa permite configurar o tamanho da senha, selecionar os tipos de caracteres utilizados e gerar novas senhas sem precisar reiniciar a aplicação. Além disso, oferece um sistema de gerenciamento de preferências, permitindo modificar individualmente as configurações durante a execução, como o comprimento da senha e as categorias de caracteres incluídas.

A interface utiliza a biblioteca Rich para apresentar as informações de maneira mais organizada e visualmente agradável, proporcionando uma experiência de interação mais intuitiva.

## Funcionalidades

- **Tamanho personalizado:** geração de senhas com comprimento entre 6 e 50 caracteres.
- **Seleção de caracteres:** escolha entre letras minúsculas, letras maiúsculas, números e caracteres especiais.
- **Geração aleatória:** utilização do módulo `random` para selecionar os caracteres.
- **Validação de entradas:** tratamento de valores inválidos e opções fora dos limites permitidos.
- **Verificação de caracteres:** garante a presença de pelo menos um caractere de cada categoria selecionada.
- **Geração contínua:** possibilidade de criar várias senhas durante a mesma execução.
- **Alteração de preferências:** permite modificar individualmente as configurações antes de gerar uma nova senha.
- **Gerenciamento de configurações:** menu interativo para selecionar qual preferência será modificada, com opção para cancelar as alterações.
- **Interface personalizada:** utilização da biblioteca Rich para apresentar mensagens coloridas e senhas em painéis organizados no terminal.

## Tecnologias utilizadas

- **Python 3**
- **Módulo random** — geração de caracteres aleatórios.
- **Terminal** — interface de interação com o usuário.
- **Rich** — personalização da interface e apresentação das informações no terminal.

## Como executar

### Pré-requisitos

- Python 3 instalado em sua máquina.
- Git (opcional, para clonar o repositório).

### Instalação

1. Clone este repositório:

   ```bash
   git clone https://github.com/DanielFerreira76/gerador-de-senha.git
   ```

2. Acesse a pasta do projeto:

   ```bash
   cd gerador-de-senha
   ```

3. Instale a biblioteca Rich:

   ```bash
   pip install rich
   ```

4. Execute o programa:

   ```bash
   python __main__.py
   ```

   Caso necessário, utilize:

   ```bash
   python3 __main__.py
   ```

### Exemplo de utilização

Ao executar o programa, o usuário poderá configurar as características da senha e visualizar o resultado em um painel personalizado no terminal.

Após a geração, será possível solicitar outra senha, manter as configurações atuais ou acessar um menu para modificar individualmente as preferências.

```text
────────────────────────── GERADOR DE SENHAS ──────────────────────────

Tamanho da senha: [entre 6 e 50] 12
Incluir letras minúsculas? [0 = não / 1 = sim] 1
Incluir letras maiúsculas? [0 = não / 1 = sim] 1
Incluir números? [0 = não / 1 = sim] 1
Incluir caracteres especiais? [0 = não / 1 = sim] 1

╭────────────── Senha Gerada ──────────────╮
│                                          │
│              a8@K2#m9P$x1                │
│                                          │
╰──────────────────────────────────────────╯

Quer gerar outra senha? [0 = não / 1 = sim] 1
Quer mudar alguma preferência? [0 = não / 1 = sim] 1

Qual preferência quer mudar?
[ 1 ] Tamanho
[ 2 ] Incluir Letras Minúsculas
[ 3 ] Incluir Letras Maiúsculas
[ 4 ] Incluir Números
[ 5 ] Incluir Caracteres especiais
[ 6 ] Cancelar Mudança

Sua opção: 1
Tamanho da senha: [entre 6 e 50] 16

Quer alterar mais alguma preferência? [0 = não / 1 = sim] 0
```

*Exemplo ilustrativo de execução. Os valores e as senhas podem variar a cada utilização.*

## Conceitos praticados

Durante o desenvolvimento, foram aplicados conceitos importantes de programação:

- Definição e utilização de funções.
- Parâmetros e argumentos com valores padrão.
- Variáveis e manipulação de strings.
- Estruturas condicionais (`if`, `elif` e `else`).
- Estruturas de repetição (`while` e `for`).
- Tratamento de exceções com `try` e `except`.
- Utilização de módulos e funções da biblioteca padrão.
- Importação e organização de funções em diferentes arquivos.
- Validação e verificação de dados fornecidos pelo usuário.
- Utilização de operadores lógicos (`and`).
- Expressões geradoras e funções de verificação (`any`).
- Reutilização de código e modularização por meio de funções.
- Personalização da saída de dados no terminal com a biblioteca Rich.
- Construção de menus interativos e gerenciamento de preferências.

## Objetivo de aprendizado

Este projeto faz parte da minha jornada de aprendizado em programação e desenvolvimento de software. Seu desenvolvimento contribuiu para consolidar conhecimentos fundamentais de Python, praticar a resolução de problemas e exercitar a construção de aplicações interativas.

**Observação:** este projeto utiliza o módulo `random` para fins educacionais. Para geração de senhas destinadas à segurança real, recomenda-se utilizar o módulo `secrets`, desenvolvido especificamente para operações que exigem aleatoriedade criptograficamente segura.

---

**Desenvolvido por [Daniel Ferreira Vieira](https://github.com/DanielFerreira76)**

*Estudante de Engenharia de Software | Desenvolvedor em formação*
