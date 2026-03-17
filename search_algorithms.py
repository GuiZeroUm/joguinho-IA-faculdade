from typing import List, Tuple, Optional, Dict
from dataclasses import dataclass
from heapq import heappush, heappop
from grid import Grade


@dataclass
class No:
    linha: int
    coluna: int
    custo_g: float
    custo_h: float
    pai: Optional['No'] = None
    
    @property
    def custo_f(self) -> float:
        return self.custo_g + self.custo_h
    
    def __lt__(self, other):
        return self.custo_f < other.custo_f or (self.custo_f == other.custo_f and self.custo_h < other.custo_h)


class BuscaAEstrela:
    def __init__(self, grade: Grade):
        self.grade = grade
    
    def _heuristica(self, l1: int, c1: int, l2: int, c2: int) -> float:
        return ((l1 - l2) ** 2 + (c1 - c2) ** 2) ** 0.5
    
    def _distancia(self, l1: int, c1: int, l2: int, c2: int) -> float:
        return 1.414 if abs(l1 - l2) == 1 and abs(c1 - c2) == 1 else 1.0
    
    def _reconstruir_caminho(self, no: No) -> List[Tuple[int, int]]:
        caminho = []
        atual = no
        
        while atual is not None:
            caminho.append((atual.linha, atual.coluna))
            atual = atual.pai
        
        caminho.reverse()
        return caminho
    
    def encontrar_caminho(self, inicio: Tuple[int, int], objetivo: Tuple[int, int]) -> Tuple[Optional[List[Tuple[int, int]]], List[Tuple[int, int]]]:
        if not self.grade.eh_posicao_valida(*inicio) or not self.grade.eh_posicao_valida(*objetivo):
            return None, []
        
        if self.grade.eh_obstaculo(*inicio) or self.grade.eh_obstaculo(*objetivo):
            return None, []
        
        conjunto_aberto = []
        no_inicial = No(
            linha=inicio[0],
            coluna=inicio[1],
            custo_g=0.0,
            custo_h=self._heuristica(inicio[0], inicio[1], objetivo[0], objetivo[1])
        )
        heappush(conjunto_aberto, no_inicial)
        
        conjunto_fechado: Dict[Tuple[int, int], No] = {}
        conjunto_aberto_dict: Dict[Tuple[int, int], No] = {(inicio[0], inicio[1]): no_inicial}
        nos_explorados: List[Tuple[int, int]] = []
        
        linha_objetivo, coluna_objetivo = objetivo
        
        while conjunto_aberto:
            atual = heappop(conjunto_aberto)
            posicao_atual = (atual.linha, atual.coluna)
            
            if posicao_atual in conjunto_fechado:
                continue
            
            if atual.linha == linha_objetivo and atual.coluna == coluna_objetivo:
                nos_explorados.append(posicao_atual)
                return self._reconstruir_caminho(atual), nos_explorados
            
            conjunto_fechado[posicao_atual] = atual
            nos_explorados.append(posicao_atual)
            
            vizinhos = self.grade.obter_vizinhos_caminhaveis(atual.linha, atual.coluna)
            
            for linha_vizinho, coluna_vizinho in vizinhos:
                posicao_vizinho = (linha_vizinho, coluna_vizinho)
                
                if posicao_vizinho in conjunto_fechado:
                    continue
                
                distancia = self._distancia(atual.linha, atual.coluna, linha_vizinho, coluna_vizinho)
                custo_g_tentativo = atual.custo_g + distancia
                
                if posicao_vizinho in conjunto_aberto_dict:
                    no_existente = conjunto_aberto_dict[posicao_vizinho]
                    if custo_g_tentativo < no_existente.custo_g:
                        no_existente.custo_g = custo_g_tentativo
                        no_existente.pai = atual
                        heappush(conjunto_aberto, no_existente)
                else:
                    custo_h = self._heuristica(linha_vizinho, coluna_vizinho, linha_objetivo, coluna_objetivo)
                    no_vizinho = No(
                        linha=linha_vizinho,
                        coluna=coluna_vizinho,
                        custo_g=custo_g_tentativo,
                        custo_h=custo_h,
                        pai=atual
                    )
                    conjunto_aberto_dict[posicao_vizinho] = no_vizinho
                    heappush(conjunto_aberto, no_vizinho)
        
        return None, nos_explorados
