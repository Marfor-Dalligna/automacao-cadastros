'''
    (PASSO A PASSO) :
    1: abrir sistema/site empresa
    2: fzr login
    3: importar base de dados
    4: cadastrar produto
    5: repetir o 4 ate acabar produtos 
    
    (biblioteca PYAUTOGUI):                                    
    pyautogui.PAUSE     -> tempo p/ cada acao
    pyautogui.click     -> clica
    pyautogui.press     -> pressiona tecla
    pyautogui.write     -> escreve
    pyautogui.hotkey    -> abre atalho de tecla
    pyautogui.position  -> posicao do mouse
                           button ="left"/"right"
                   
    (biblioteca PANDAS):
    pandas.read         -> le arquivo

    (OBS):
    - usar 'str' quando variavel eh um numero
    - 'nan' eh um valor vazio em base de dados
                                
                                                '''


import pyautogui
import time

pyautogui.PAUSE = 0.5

pyautogui.press("win")                                                        
pyautogui.write("chrome")                                                     
pyautogui.press("enter")
pyautogui.write("https://dlp.hashtagtreinamentos.com/python/intensivao/login")
pyautogui.press("enter")

time.sleep(3)

pyautogui.click(x=189, y=444, button="left")
pyautogui.write("thomas_dalligna@hotmail.com")
pyautogui.press("tab")
pyautogui.write("Th@mas_Dallgna")
pyautogui.press("tab")
pyautogui.press("enter")

import pandas

tabelaProdutos = pandas.read_csv("produtos.csv")
print(tabelaProdutos)

time.sleep(3)

for linha in tabelaProdutos.index:
    pyautogui.doubleClick(x=223, y=315, button="left")

    codigo = tabelaProdutos.loc[linha, "codigo"]
    pyautogui.write(codigo)
    pyautogui.press("tab")

    marca = tabelaProdutos.loc[linha, "marca"]
    pyautogui.write(marca)
    pyautogui.press("tab")

    tipo = tabelaProdutos.loc[linha, "tipo"]
    pyautogui.write(tipo)
    pyautogui.press("tab")

    categoria = tabelaProdutos.loc[linha, "categoria"]
    pyautogui.write(str(categoria))
    pyautogui.press("tab")

    preco_unitario = tabelaProdutos.loc[linha, "preco_unitario"]
    pyautogui.write(str(preco_unitario))
    pyautogui.press("tab")

    custo = tabelaProdutos.loc[linha, "custo"]
    pyautogui.write(str(custo))
    pyautogui.press("tab")

    obs = tabelaProdutos.loc[linha, "obs"]
    if obs!="nan":
        pyautogui.write(str(obs))
    pyautogui.press("tab")

    pyautogui.press("enter")
    pyautogui.scroll(10000)