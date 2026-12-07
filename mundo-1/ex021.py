import pygame # importa a biblioteca Pygame para utilizar seus recursos multimídia 

pygame.init() # inicializa os módulos internos de Pygame (necessário antes de usar o áudio)

pygame.mixer.music.load('ex021.mp3') # carrega o arquivo mp3 na memória, preparando-o para reprodução
pygame.mixer.music.play() # inicia a reprodução da música em segundo plano

input('Pressione ENTER para encerrar a música...') # pausa o encerramento do programa até o usuário pressionar ENTER
