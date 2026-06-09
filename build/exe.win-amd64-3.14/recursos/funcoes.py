from multiprocessing.util import info
import os, time
import json
from datetime import datetime

def limpar_tela():
    os.system("cls")
    
def aguarde(segundos):
    time.sleep(segundos)
    
def inicializarBancoDeDados():

    try:
        banco = open("log.dat","r")
        banco.close()

    except:
        print("Banco de Dados Inexistente. Criando...")

        banco = open("log.dat","w")
        banco.close()
    
def escreverDados(nome, pontos):
    banco = open("log.dat","r")
    dados = banco.read()
    banco.close()
    if dados != "":
        dadosDict = json.loads(dados)
    else:
        dadosDict = {}
        
    agora = datetime.now()

    data_br = agora.strftime("%d/%m/%Y")
    hora = agora.strftime("%H:%M:%S")

    dadosDict[nome] = (
        pontos,
        data_br,
        hora
    )

    banco = open("log.dat","w")
    banco.write(json.dumps(dadosDict))
    banco.close()
    
def maior_pontuador():
    banco = open("log.dat","r")
    dados = banco.read()
    banco.close()
    if dados != "":
        dadosDict = json.loads(dados)
    else:
        dadosDict = {}

    nome_maior = None
    dataJogada =  None
    maior_pontos = -1

    for nome, info in dadosDict.items():

        pontos = info[0]
        
        if pontos > maior_pontos:
            maior_pontos = pontos
            nome_maior = nome
            if len(info) >= 3:
                dataJogada = info[1] + " - " + info[2]
            else:
                dataJogada = info[1]       
    
    return nome_maior, maior_pontos, dataJogada     