from player import Player
from mission import Mission

vitor = Player("Vitor")

missoes = [
    Mission("Ler 10 páginas", 50),
    Mission("Estudar programação 1h", 80),
    Mission("Treinar", 80),
    Mission("Fazer devocional", 50),
    Mission("Criar 1 commit", 60),
]

vitor.status()

missoes[0].complete(vitor)
missoes[1].complete(vitor)
missoes[0].complete(vitor)  # tentando completar de novo

vitor.status()