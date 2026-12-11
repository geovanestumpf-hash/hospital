# hospital
atividade hospital residencia
Hospital XPTO
----------------------
OBJETIVO 
1. Desenvolver um sistema de gerenciamento e faturamento hospitalar utilizando a linguagem Python. O exercício deverá explorar estruturas de listas, dicionários, funções, estruturas condicionais, laços de repetição e manipulação de dados.
2. O sistema deverá permitir o cadastro de consultas ambulatoriais, internações, altas hospitalares, consulta de disponibilidade dos quartos e cálculo do faturamento.
-------------------------
MENU PRINCIPAL
Desenvolva um menu interativo com as seguintes opções:
========================================
HOSPITAL XPTO
========================================
1 - Consulta Ambulatorial
2 - Internação
3 - Alta Hospitalar
4 - Listar Quartos
5 - Faturamento
6 - Sair do Programa
========================================
Escolha uma opção:
1. O menu deverá permanecer em execução até que o usuário escolha a opção 6.
----------------------------
INTERNAÇÃO
1. O hospital possui 20 quartos para internação. 
2. Na internação deverão ser preenchidos os dados do paciente(nome, telefone e data).
3. Deverá ser criada uma função internacao onde deverá ser verificado se o quarto está disponível para utilização, caso esteja disponível deverá ser atribuído o valor verdadeiro e exibir a mensagem “Quarto reservado com sucesso!” caso contrário deverá ser exibida a mensagem “Quarto Ocupado!”
4. Para cada internação cadastrada deverá ser armazenado em uma variável o número de pacientes internados e o total geral de internações para cálculo de faturamento. O valor da internação é de 500,00.
5. O sistema deverá permitir realizar a alta hospitalar de um paciente.
6. Ao realizar a alta, o quarto deverá voltar a ficar disponível.
7. Deverá ser armazenado o total de internações realizadas, mesmo após a liberação dos quartos.
-----------------------------
LISTAR QUARTOS
Listagem de todos os quartos exibindo os que estão ocupados e desocupados.
-----------------------------
CONSULTA
1. Deverá ser preenchido os dados do paciente (nome, telefone e especialidade da consulta).
2. Caso a especialidade da consulta for Pediatria o valor da consulta será de 150,00, caso seja
outra especialidade o valor da consulta será de 120,00.
3. Para cada consulta cadastrada deverá ser armazenado em uma variável o total geral de consultas e o número de pessoas consultadas.
-------------------------------
FATURAMENTO
1. Esta opção deverá listar o número de consultas, número de internações, total faturado de consultas e internações e total geral arrecadado.
-------------------------------
FUNÇÕES
1. Deverão ser criadas as seguintes funções:
2. Função para preencher dados do paciente. (nome, telefone, data e especialidade da consulta.
3. Uma função para verificação de quartos ocupados
4. Função para verificar se o número do quarto foi digitado corretamente.
5. Listagem de quartos
6. Verificação do número do quarto se está correto entre 1 e 20.
7. Listagem de vagas
8. Caso seja necessário poderão ser criadas outras funções.
------------------------------
VALIDAÇÃO
● Não deverá ser permitido cadastrar pacientes com nome vazio.