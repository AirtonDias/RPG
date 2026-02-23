#---------------------------#
import time
import pygame
import random
import ctypes
#---------------------------#

pygame.mixer.init()

class Personagem:
    def __init__(self, nome : str, idade : int, raca : str, nivel : int):
        self.idade = idade
        self.nome = nome.casefold().capitalize()
        self.raca = raca.casefold().capitalize()
        self.atributo_forca = 10
        self.atributo_inteligencia = 10
        self.atributo_destreza = 10
        
    def Rolar_ataque(self, vantagem = 0, desvantagem = 0):
        if vantagem == 1:
            primeiro_valor = random.randint(1,20)
            segundo_valor = random.randint(1,20)
            return max(primeiro_valor, segundo_valor)
        
        if desvantagem == 1:
            primeiro_valor = random.randint(1,20)
            segundo_valor = random.randint(1,20)
            return min(primeiro_valor, segundo_valor) 
        
        return random.randint(1,20)

        
class Mago(Personagem):
    def __init__(self, nome, idade, raca, nivel):
        super().__init__(nome, idade, raca, nivel)
        
        self.nivel = nivel
        self.classe = "Mago"
        self.atributo_inteligencia += 10
        
    def Ataque(self, valor_ataque, defesa_alvo):
        pygame.mixer.init()
        musica_suspense = pygame.mixer.Sound("Musicas/Suspense.mp3")
        ataque_sucesso = pygame.mixer.Sound("Musicas/Ataque-sucesso.mp3")
        ataque_falha = pygame.mixer.Sound("Musicas/Ataque-falha.mp3")
        ###pequeno delay e musica para saber o resultado
        pygame.mixer.Sound.play(musica_suspense).set_volume(0.3)
        time.sleep(3)
        
        if ((((self.atributo_inteligencia -10) // 2) + valor_ataque) > defesa_alvo):
            ##Somzinho de sucesso
            pygame.mixer.Sound.play(ataque_sucesso).set_volume(0.3)
            
            ###Windows only
            ctypes.windll.user32.MessageBoxW(0, "Ataque bem sucedido", "Resultado do ataque", 0) # 0 for OK button only
        else:
            print("Falha no ataque")
            ###Somzinho de falha

            pygame.mixer.Sound.play(ataque_falha).set_volume(0.3)
            
            ###Windons only
            ctypes.windll.user32.MessageBoxW(0, "Falha no ataque", "Resultado do ataque", 0) # 0 for OK button only
        
class Bruxo(Personagem):
    def __init__(self, nome, idade, raca, nivel):
        super().__init__(nome, idade, raca, nivel)
        
        self.nivel = nivel
        self.classe = "Bruxo"
        self.atributo_inteligencia += 5
        self.atributo_forca += 5
            
class Guerreiro(Personagem):
    def __init__(self, nome, idade, raca, nivel):
        super().__init__(nome, idade, raca, nivel)
        
        self.nivel = nivel
        self.classe = "Guerreiro"
        self.atributo_forca += 10
        
    def Ataque(self, valor_ataque, defesa_alvo):
        ###pequeno delay e musica para saber o resultado
        if ((((self.atributo_forca -10) // 2) + valor_ataque) > defesa_alvo):
            print("Ataque bem sucedido")
            ###Somzinho de sucesso
        else:
            print("Falha no ataque")
            ###Somzinho de falha
        
personagem = Mago("Joao", 13, "Humano", nivel= 1)
personagem.Ataque(personagem.Rolar_ataque(), 20)