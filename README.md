# Arvores-AVL
## AED II - Comparação de Árvores: BST vs AVL
Este projeto consiste na implementação e análise comparativa de desempenho entre a Árvore Binária de Pesquisa (BST) sem balanceamento e a Árvore AVL. O trabalho foi desenvolvido como parte da 1ª Avaliação Prática da disciplina de Algoritmos e Estruturas de Dados II do CEFET-MG.

## 📋 Descrição do Projeto
O objetivo principal é medir o impacto do balanceamento de árvores no número de comparações realizadas durante a busca de um elemento, considerando diferentes cenários de inserção (dados ordenados e aleatórios).

Funcionalidades Implementadas:

- Árvore Binária de Pesquisa (BST): Métodos de inserção e busca para elementos inteiros.


- Árvore AVL: Métodos de inserção com rotações de balanceamento e busca para elementos inteiros.


- Bateria de Experimentos: Geração automática de 10 árvores de cada tipo com n variando de 10.000 a 100.000 elementos.


- Geração de Resultados: Criação automática de tabelas de comparações e gráficos de desempenho (n x número de comparações).


## 🚀 Como Executar
O projeto foi desenvolvido em Python devido à sua eficiência na manipulação de dados e geração de gráficos.

Pré-requisitos:

Certifique-se de ter o Python 3.x instalado e as bibliotecas necessárias:

- pip install matplotlib pandas

Execução:

- Clone o repositório ou baixe os arquivos.

No terminal, execute o script principal:

- python main.py

## 📊 Experimentos Realizados
Conforme os requisitos da avaliação, foram realizados os seguintes testes para ambos os tipos de árvore:Inserção Ordenada: Simulação do pior caso para a BST comum.Inserção Aleatória: Simulação de uso em cenários comuns.Busca de Elemento Inexistente: Pesquisa pelo valor 100.001 para verificar o custo máximo de busca em cada estrutura.

## 📁 Estrutura de Arquivos
- main.py: Código-fonte com as implementações e lógica dos experimentos.
- grafico_3_1_3_bst.png: Gráfico de desempenho da BST com inserções ordenadas.
- grafico_3_2_3_avl.png: Gráfico de desempenho da AVL com inserções ordenadas.
- Relatorio.pdf: Relatório contendo a análise dos dados e nomes dos membros.

## 👨‍💻 Autores

Marcos Gabriel Ferreira Miranda  
Instituição: Centro Federal de Educação Tecnológica de Minas Gerais (CEFET-MG).
Disciplina: Algoritmos e Estruturas de Dados II.
Professor: Thiago de Souza Rodrigues.
