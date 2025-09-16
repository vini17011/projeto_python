import openpyxl
import pyautogui

workbook = openpyxl.load_workbook('vendas_de_produtos.xlsx')
vendas_sheet = workbook['vendas']

for linha in vendas_sheet.iter_rows(min_row=2):
    # nome
    pyautogui.click(1055,45, duration=1.5)
    pyautogui.write(linha[0].value)
    pyautogui.write(linha[0].value)
    #  produto
    pyautogui.click(1055,79, duration=1.5)
    pyautogui.write(linha[1].value)
    # :quantidade
    pyautogui.click(1046,95, duration=1.5)
    pyautogui.write(str(linha[2].value))
    # categoria
    pyautogui.click(1106,129, duration=1.5)
    pyautogui.write(linha[3].value)
    pyautogui.click(987,152, duration=1.5)
    pyautogui.click(811,568, duration=1.5)
