import pygame
import sys
from typing import Optional, List, Tuple
from grid import Grade, TipoCelula
from search_algorithms import BuscaAEstrela


BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)
VERDE = (0, 255, 0)
AZUL = (0, 0, 255)
AMARELO = (255, 255, 0)
VERDE_ESCURO = (0, 128, 0)


class Jogo:
    def __init__(self, largura_grade: int = 20, altura_grade: int = 15, tamanho_celula: int = 40):
        pygame.init()
        
        self.largura_grade = largura_grade
        self.altura_grade = altura_grade
        self.tamanho_celula = tamanho_celula
        
        self.largura_tela = largura_grade * tamanho_celula
        self.altura_tela = altura_grade * tamanho_celula + 60
        
        self.tela = pygame.display.set_mode((self.largura_tela, self.altura_tela))
        pygame.display.set_caption("Jogo do Robô - Busca Heurística A*")
        
        self.relogio = pygame.time.Clock()
        self.fonte = pygame.font.Font(None, 24)
        
        self.grade = None
        self.algoritmo_busca = None
        self.caminho: Optional[List[Tuple[int, int]]] = None
        self.nos_explorados: List[Tuple[int, int]] = []
        self.indice_exploracao = 0
        self.busca_concluida = False
        self.mostrar_caminho = False
        
        self._nova_grade()
    
    def _nova_grade(self) -> None:
        self.grade = Grade(self.largura_grade, self.altura_grade)
        self.grade.definir_celula(0, 0, TipoCelula.INICIO)
        self.grade.definir_celula(self.altura_grade - 1, self.largura_grade - 1, TipoCelula.OBJETIVO)
        self.grade.adicionar_obstaculos_aleatorios(int(self.largura_grade * self.altura_grade * 0.2))
        self.algoritmo_busca = BuscaAEstrela(self.grade)
        self._executar_busca()
    
    def _executar_busca(self) -> None:
        self.caminho, self.nos_explorados = self.algoritmo_busca.encontrar_caminho(
            self.grade.posicao_inicio, self.grade.posicao_objetivo
        )
        self.indice_exploracao = 0
        self.busca_concluida = False
        self.mostrar_caminho = False
    
    def _desenhar_celula(self, linha: int, coluna: int, cor: tuple) -> None:
        x, y = coluna * self.tamanho_celula, linha * self.tamanho_celula
        rect = pygame.Rect(x, y, self.tamanho_celula, self.tamanho_celula)
        pygame.draw.rect(self.tela, cor, rect)
        pygame.draw.rect(self.tela, PRETO, rect, 1)
    
    def _desenhar_grade(self) -> None:
        cores = {TipoCelula.INICIO: VERDE, TipoCelula.OBJETIVO: VERMELHO, TipoCelula.OBSTACULO: PRETO}
        for linha in range(self.altura_grade):
            for coluna in range(self.largura_grade):
                tipo = self.grade.obter_celula(linha, coluna)
                self._desenhar_celula(linha, coluna, cores.get(tipo, BRANCO))
    
    def _desenhar_busca(self) -> None:
        tipos_especiais = {TipoCelula.INICIO, TipoCelula.OBJETIVO, TipoCelula.OBSTACULO}
        for i in range(min(self.indice_exploracao, len(self.nos_explorados))):
            linha, coluna = self.nos_explorados[i]
            if self.grade.obter_celula(linha, coluna) not in tipos_especiais:
                self._desenhar_celula(linha, coluna, AMARELO)
    
    def _desenhar_caminho(self) -> None:
        if not self.caminho or not self.mostrar_caminho:
            return
        tipos_especiais = {TipoCelula.INICIO, TipoCelula.OBJETIVO}
        for linha, coluna in self.caminho:
            if self.grade.obter_celula(linha, coluna) not in tipos_especiais:
                self._desenhar_celula(linha, coluna, AZUL)
    
    def _desenhar_ui(self) -> None:
        y = self.altura_grade * self.tamanho_celula + 10
        if self.busca_concluida:
            texto = f"Caminho encontrado! ({len(self.caminho)} passos)" if self.caminho else "Caminho não encontrado!"
            cor = VERDE_ESCURO if self.caminho else VERMELHO
        else:
            texto = f"Buscando... ({self.indice_exploracao}/{len(self.nos_explorados)} nós explorados)"
            cor = PRETO
        self.tela.blit(self.fonte.render(texto, True, cor), (10, y))
    
    def executar(self) -> None:
        executando = True
        timer_exploracao = 0
        intervalo_exploracao = 20
        
        while executando:
            delta_tempo = self.relogio.tick(60)
            timer_exploracao += delta_tempo
            
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    executando = False
                elif evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_ESCAPE:
                        executando = False
                    elif evento.key == pygame.K_SPACE or evento.key == pygame.K_r:
                        self._nova_grade()
            
            if not self.busca_concluida and timer_exploracao >= intervalo_exploracao:
                if self.indice_exploracao < len(self.nos_explorados):
                    self.indice_exploracao += 1
                else:
                    self.busca_concluida = True
                    self.mostrar_caminho = True
                timer_exploracao = 0
            
            self.tela.fill(BRANCO)
            self._desenhar_grade()
            self._desenhar_busca()
            self._desenhar_caminho()
            self._desenhar_ui()
            
            pygame.display.flip()
        
        pygame.quit()
        sys.exit()


def main():
    jogo = Jogo(largura_grade=20, altura_grade=15, tamanho_celula=40)
    jogo.executar()


if __name__ == "__main__":
    main()
