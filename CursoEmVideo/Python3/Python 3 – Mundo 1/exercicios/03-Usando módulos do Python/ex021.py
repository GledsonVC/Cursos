# Faça um programa em Python que abra e reproduza o áudio de um arquivo MP3.
# biblioteca sistema operacional com função para busca de arquivo
from os import path
# biblioteca pygame com função para mixar musicas
from pygame import mixer
mixer.init()
caminhoMP3 = path.join(path.dirname(__file__), 'ex021.mp3')
mixer.music.load(caminhoMP3)
mixer.music.play()
input('digite algo para finalizar')
