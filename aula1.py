import pyautogui
import time
import pandas as pd
import keyboard

pyautogui.FAILSAFE = True

pyautogui.PAUSE = 0.5

# abrir o Chrome
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")
time.sleep(3)

# acessar o site
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")
time.sleep(3)

# login
pyautogui.click(629, 511)
pyautogui.write("marcos@email.com")
pyautogui.press("tab")
pyautogui.write("sua_senha")
pyautogui.press("tab")
pyautogui.press("enter")
time.sleep(3)

# ler os produtos
tabela = pd.read_csv("produtos.csv")

for linha in tabela.index:

    if keyboard.is_pressed("esc"):
        print("Automação interrompida pelo usuário 🚨")
        break

    pyautogui.click(593, 362)

    pyautogui.write(str(tabela.loc[linha, "codigo"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "marca"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "tipo"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "categoria"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "preco_unitario"]))
    pyautogui.press("tab")

    pyautogui.write(str(tabela.loc[linha, "custo"]))
    pyautogui.press("tab")

    obs = tabela.loc[linha, "obs"]
    if not pd.isna(obs):
        pyautogui.write(str(obs))

    pyautogui.press("tab")
    pyautogui.press("enter")

    time.sleep(0.5)
    pyautogui.scroll(5000)
