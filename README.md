# Automação de Cadastro de Produtos com Python

Este projeto realiza a **automação do cadastro de produtos em um sistema web**, utilizando **Python**, **PyAutoGUI** e **Pandas**.

A automação acessa o site, faz login automaticamente e preenche o formulário de cadastro de produtos com base nos dados de um arquivo CSV.

---

## 🚀 Tecnologias Utilizadas

- Python 3
- PyAutoGUI
- Pandas
- VS Code

---

## 📂 Estrutura do Projeto

automacao-cadastro-produtos-python/
├── aula1.py
├── produtos.csv
├── README.md


---

## ⚙️ Como funciona a automação

1. Abre o navegador Google Chrome
2. Acessa o site de login
3. Preenche email e senha automaticamente
4. Acessa o formulário de cadastro
5. Lê os dados do arquivo `produtos.csv`
6. Preenche cada campo do formulário usando teclado e TAB
7. Envia os dados automaticamente
8. Repete o processo até o final da planilha

---

## 🛑 Tecla de Emergência

Para **interromper a automação a qualquer momento**, mova o mouse rapidamente para o **canto superior esquerdo da tela**  
(PyAutoGUI FailSafe).

---

## 📌 Observação Importante

As **coordenadas de clique (x, y)** podem variar de acordo com a resolução da tela.  
Caso necessário, utilize:

```python
pyautogui.position()
👨‍💻 Autor

para descobrir novas coordenadas.

👨‍💻 Autor

Marcos Rogerio David
Projeto desenvolvido para fins de estudo e aprendizado em automação com Python.

