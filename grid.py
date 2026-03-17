from typing import List, Tuple
from enum import Enum
import random


class TipoCelula(Enum):
    VAZIA = 0
    OBSTACULO = 1
    INICIO = 2
    OBJETIVO = 3


class Grade:
    def __init__(self, largura: int, altura: int):
        self.largura = largura
        self.altura = altura
        self._grade = [[TipoCelula.VAZIA for _ in range(largura)] for _ in range(altura)]
        self.posicao_inicio: Tuple[int, int] = None
        self.posicao_objetivo: Tuple[int, int] = None
    
    def definir_celula(self, linha: int, coluna: int, tipo_celula: TipoCelula) -> None:
        if self._eh_posicao_valida(linha, coluna):
            self._grade[linha][coluna] = tipo_celula
            
            if tipo_celula == TipoCelula.INICIO:
                self.posicao_inicio = (linha, coluna)
            elif tipo_celula == TipoCelula.OBJETIVO:
                self.posicao_objetivo = (linha, coluna)
    
    def obter_celula(self, linha: int, coluna: int) -> TipoCelula:
        if self._eh_posicao_valida(linha, coluna):
            return self._grade[linha][coluna]
        return None
    
    def eh_obstaculo(self, linha: int, coluna: int) -> bool:
        return self.obter_celula(linha, coluna) == TipoCelula.OBSTACULO
    
    def eh_posicao_valida(self, linha: int, coluna: int) -> bool:
        return self._eh_posicao_valida(linha, coluna)
    
    def _eh_posicao_valida(self, linha: int, coluna: int) -> bool:
        return 0 <= linha < self.altura and 0 <= coluna < self.largura
    
    def obter_vizinhos_caminhaveis(self, linha: int, coluna: int) -> List[Tuple[int, int]]:
        direcoes = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
        return [
            (linha + dl, coluna + dc)
            for dl, dc in direcoes
            if self._eh_posicao_valida(linha + dl, coluna + dc) and not self.eh_obstaculo(linha + dl, coluna + dc)
        ]
    
    def adicionar_obstaculos_aleatorios(self, quantidade_obstaculos: int) -> None:
        random.seed()
        
        adicionados = 0
        tentativas = 0
        max_tentativas = quantidade_obstaculos * 20
        
        posicoes_proibidas = set()
        if self.posicao_inicio:
            posicoes_proibidas.add(self.posicao_inicio)
        if self.posicao_objetivo:
            posicoes_proibidas.add(self.posicao_objetivo)
        
        while adicionados < quantidade_obstaculos and tentativas < max_tentativas:
            linha = random.randint(0, self.altura - 1)
            coluna = random.randint(0, self.largura - 1)
            
            if (linha, coluna) in posicoes_proibidas:
                tentativas += 1
                continue
            
            celula_atual = self.obter_celula(linha, coluna)
            if celula_atual == TipoCelula.VAZIA:
                self.definir_celula(linha, coluna, TipoCelula.OBSTACULO)
                adicionados += 1
            
            tentativas += 1
