import sys
import random
import matplotlib.pyplot as plt
import pandas as pd

# 1. Árvore Binária de Pesquisa (Sem Balanceamento).
class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        # Implementação iterativa para evitar estourar a pilha de recursão
        # quando inserimos 100.000 itens já ordenados.
        if self.root is None:
            self.root = Node(key)
            return
        curr = self.root
        while True:
            if key < curr.key:
                if curr.left is None:
                    curr.left = Node(key)
                    break
                curr = curr.left
            elif key > curr.key:
                if curr.right is None:
                    curr.right = Node(key)
                    break
                curr = curr.right
            else:
                break # Ignora chaves duplicadas

    def search(self, key):
        curr = self.root
        comparisons = 0
        while curr is not None:
            comparisons += 1
            if key == curr.key:
                return comparisons
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return comparisons


# 2. Árvore AVL
class AVL:
    def __init__(self):
        self.root = None

    def height(self, node):
        if not node: return 0
        return node.height

    def get_balance(self, node):
        if not node: return 0
        return self.height(node.left) - self.height(node.right)

    def right_rotate(self, y):
        x = y.left
        T2 = x.right
        x.right = y
        y.left = T2
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))
        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left
        y.left = x
        x.right = T2
        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))
        return y

    def _insert(self, node, key):
        if not node: return Node(key)
        elif key < node.key: node.left = self._insert(node.left, key)
        elif key > node.key: node.right = self._insert(node.right, key)
        else: return node

        node.height = 1 + max(self.height(node.left), self.height(node.right))
        balance = self.get_balance(node)

        # Rotações de Balanceamento
        if balance > 1 and key < node.left.key: return self.right_rotate(node)
        if balance < -1 and key > node.right.key: return self.left_rotate(node)
        if balance > 1 and key > node.left.key:
            node.left = self.left_rotate(node.left)
            return self.right_rotate(node)
        if balance < -1 and key < node.right.key:
            node.right = self.right_rotate(node.right)
            return self.left_rotate(node)

        return node

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def search(self, key):
        curr = self.root
        comparisons = 0
        while curr is not None:
            comparisons += 1
            if key == curr.key:
                return comparisons
            elif key < curr.key:
                curr = curr.left
            else:
                curr = curr.right
        return comparisons


# 3. Experimentos
def run_experiments():
    n_values = list(range(10000, 100001, 10000))
    target = 100001
    
    results = {
        "N (Tamanho)": n_values,
        "BST Ordenada": [],
        "BST Aleatória": [],
        "AVL Ordenada": [],
        "AVL Aleatória": []
    }

    print("Iniciando bateria de testes. Isso pode levar alguns minutos...")
    for n in n_values:
        print(f"-> Processando para N = {n}...")
        
        # Gerando dados
        ordered_data = list(range(1, n + 1))
        # Seleciona N números aleatórios garantindo que target não esteja na lista para testar pior caso/pesquisa falha
        random_data = random.sample(range(1, 200000), n) 
        if target in random_data: random_data.remove(target)

        # 3.1.1. BST Ordenada
        bst_ord = BST()
        for val in ordered_data: bst_ord.insert(val)
        results["BST Ordenada"].append(bst_ord.search(target))

        # 3.1.2. BST Aleatória
        bst_rand = BST()
        for val in random_data: bst_rand.insert(val)
        results["BST Aleatória"].append(bst_rand.search(target))

        # 3.2.1. AVL Ordenada
        avl_ord = AVL()
        for val in ordered_data: avl_ord.insert(val)
        results["AVL Ordenada"].append(avl_ord.search(target))

        # 3.2.2. AVL Aleatória
        avl_rand = AVL()
        for val in random_data: avl_rand.insert(val)
        results["AVL Aleatória"].append(avl_rand.search(target))

    # 3.1.4 e 3.2.4. Tabelas
    df = pd.DataFrame(results)
    print("\n--- Tabela de Comparações (Tópicos 3.1.4 e 3.2.4) ---")
    print(df.to_string(index=False))

    # 3.1.3 Gráfico BST Ordenada
    plt.figure(figsize=(8, 5))
    plt.plot(df["N (Tamanho)"], df["BST Ordenada"], marker='o', color='red')
    plt.title('Árvore Binária sem Balanceamento: Comparações (Inserção Ordenada)')
    plt.xlabel('Número de Elementos (n)')
    plt.ylabel('Número de Comparações')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('grafico_3_1_3_bst.png')
    plt.close()

    # 3.2.3 Gráfico AVL Ordenada
    plt.figure(figsize=(8, 5))
    plt.plot(df["N (Tamanho)"], df["AVL Ordenada"], marker='o', color='blue')
    plt.title('Árvore AVL: Comparações (Inserção Ordenada)')
    plt.xlabel('Número de Elementos (n)')
    plt.ylabel('Número de Comparações')
    plt.grid(True)
    plt.tight_layout()
    plt.savefig('grafico_3_2_3_avl.png')
    plt.close()
    
    print("\nGráficos salvos com sucesso na mesma pasta do script!")

if __name__ == "__main__":
    run_experiments()