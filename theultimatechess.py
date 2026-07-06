import pygame 

class Chess: 
    def __init__(self): 
        self.azulescuro = (110, 140, 180) 
        self.azulclaro = (200, 220, 240)
        self.pretotranslucido = (0, 0, 0, 50)
        self.tela = pygame.display.set_mode((800, 800))
        pygame.display.set_caption('The Ultimate Chess')
        pygame.font.init()
        self.fonte = pygame.font.SysFont("Arial", 25, bold = True)
        self.relogio = pygame.time.Clock()
        self.ultimoclique = (False, False, False)
        self.posicaodoclique = None
        self.ultimaposicaodoclique = None
        self.visaodojogador = 'claro'
        self.vezdojogador = 'claro'
        self.vencedor = ''
        self.pecaselecionada = None
        self.ultimapecaselecionada = None
        self.enpassant = None
        self.condicaoroqueclaras = [True, True, True]
        self.condicaoroqueescuras = [True, True, True]
        self.mapatabuleiro = [['e_tr','e_cv','e_bp','e_ra','e_re','e_bp','e_cv','e_tr'],
                               ['e_pe','e_pe','e_pe','e_pe','e_pe','e_pe','e_pe','e_pe'],
                               [  '',    '',    '',    '',    '',    '',    '',    ''],
                               [  '',    '',    '',    '',    '',    '',    '',    ''],
                               [  '',    '',    '',    '',    '',    '',    '',    ''],
                               [  '',    '',    '',    '',    '',    '',    '',    ''],
                               ['c_pe','c_pe','c_pe','c_pe','c_pe','c_pe','c_pe','c_pe'],
                               ['c_tr','c_cv','c_bp','c_ra','c_re','c_bp','c_cv','c_tr']]
        self.mapaacoes = [['','','','','','','',''],
                           ['','','','','','','',''],
                           ['','','','','','','',''],
                           ['','','','','','','',''],
                           ['','','','','','','',''],
                           ['','','','','','','',''],
                           ['','','','','','','',''],
                           ['','','','','','','','']]
        peaoescuro = pygame.image.load('./peao_escuro.png')
        peaoclaro = pygame.image.load('./peao_claro.png')
        torreescura = pygame.image.load('./torre_escura.png')
        torreclara = pygame.image.load('./torre_clara.png')
        cavaloescuro = pygame.image.load('./cavalo_escuro.png')
        cavaloclaro = pygame.image.load('./cavalo_claro.png')
        bispoescuro = pygame.image.load('./bispo_escuro.png')
        bispoclaro = pygame.image.load('./bispo_claro.png')
        rainhaescura = pygame.image.load('./rainha_escura.png')
        rainhaclara = pygame.image.load('./rainha_clara.png')
        reiescuro = pygame.image.load('./rei_escuro.png')
        reiclaro = pygame.image.load('./rei_claro.png')
        self.peaoescuro = pygame.transform.scale(peaoescuro , (100, 100))
        self.peaoclaro = pygame.transform.scale(peaoclaro , (100, 100))
        self.torreescura = pygame.transform.scale(torreescura , (100, 100))
        self.torreclara = pygame.transform.scale(torreclara , (100, 100))
        self.cavaloescuro = pygame.transform.scale(cavaloescuro , (100, 100))
        self.cavaloclaro = pygame.transform.scale(cavaloclaro , (100, 100))
        self.bispoescuro = pygame.transform.scale(bispoescuro , (100, 100))
        self.bispoclaro = pygame.transform.scale(bispoclaro , (100, 100))
        self.rainhaescura = pygame.transform.scale(rainhaescura , (100, 100))
        self.rainhaclara = pygame.transform.scale(rainhaclara , (100, 100))
        self.reiescuro = pygame.transform.scale(reiescuro , (100, 100))
        self.reiclaro = pygame.transform.scale(reiclaro , (100, 100))

        self.novojogo()

    def mouseclicado(self, estadoatual): 
        if self.ultimoclique == estadoatual:
            return (False, False, False)
        else:
            botaoesquerdo = False
            botaomeio = False
            botaodireito = False
            if self.ultimoclique[0] == False and estadoatual[0] == True:
                botaoesquerdo = True
            if self.ultimoclique[1] == False and estadoatual[1] == True:
                botaomeio = True
            if self.ultimoclique[2] == False and estadoatual[2] == True:
                botaodireito = True
            return (botaoesquerdo, botaomeio, botaodireito)

    def posicionarpecas(self): 
        for i in range(8):
            for j in range(8):
                if self.mapatabuleiro[i][j] == 'e_pe':
                    self.tela.blit(self.peaoescuro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'e_tr':
                    self.tela.blit(self.torreescura, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'e_cv':
                    self.tela.blit(self.cavaloescuro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'e_bp':
                    self.tela.blit(self.bispoescuro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'e_ra':
                    self.tela.blit(self.rainhaescura, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'e_re':
                    self.tela.blit(self.reiescuro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'c_pe':
                    self.tela.blit(self.peaoclaro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'c_tr':
                    self.tela.blit(self.torreclara, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'c_cv':
                    self.tela.blit(self.cavaloclaro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'c_bp':
                    self.tela.blit(self.bispoclaro, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'c_ra':
                    self.tela.blit(self.rainhaclara, (j*100, i*100))
                elif self.mapatabuleiro[i][j] == 'c_re':
                    self.tela.blit(self.reiclaro, (j*100, i*100))

    def possiveismovimentos(self):
        superficiecirculo = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.circle(superficiecirculo, self.pretotranslucido, (50, 50), 50, 10) 
        superficieponto = pygame.Surface((100, 100), pygame.SRCALPHA)
        pygame.draw.circle(superficieponto, self.pretotranslucido, (50,50), 15)
        for i in range(8):
            for j in range(8):
                if self.mapaacoes[i][j] == 'o':
                    self.tela.blit(superficiecirculo, (j*100, i*100))
                elif self.mapaacoes[i][j] == '.':
                    self.tela.blit(superficieponto, (j*100, i*100))

    def tabuleiro(self): 
        colunas = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H'] 

        for i in range(8):
            for j in range(8):

                if (i % 2) == 0 and (j % 2) == 0 or (i % 2) != 0 and (j % 2) != 0:
                        pygame.draw.rect(self.tela, self.azulclaro, (j * 100, i * 100, 100, 100))
                elif (i % 2) != 0 and (j % 2) == 0 or (i % 2) == 0 and (j % 2) != 0: 
                        pygame.draw.rect(self.tela, self.azulescuro, (j * 100, i * 100, 100, 100)) 
                if j == 0 and i % 2 == 0:
                    if self.visaodojogador == 'claras': 
                        texto_pontuacao = self.fonte.render(str(8-i), 1, self.azulescuro)
                        self.tela.blit(texto_pontuacao, (5, (i * 100) + 5))
                    else:
                        texto_pontuacao = self.fonte.render(str(i+1), 1, self.azulescuro)
                        self.tela.blit(texto_pontuacao, (5, (i * 100) + 5))          
                elif j == 0 and i % 2 == 1:
                    if self.visaodojogador == 'claras': 
                        texto_pontuacao = self.fonte.render(str(8-i), 1, self.azulclaro)
                        self.tela.blit(texto_pontuacao, (5, (i * 100) + 5))
                    else:
                        texto_pontuacao = self.fonte.render(str(i+1), 1, self.azulclaro)
                        self.tela.blit(texto_pontuacao, (5, (i * 100) + 5))
                if i == 7 and j % 2 == 1: 
                    if self.visaodojogador == 'claras':
                        texto_pontuacao = self.fonte.render(colunas[j], 1, self.azulescuro) 
                        self.tela.blit(texto_pontuacao, ((j * 100) + 80, 775))
                    else:
                        texto_pontuacao = self.fonte.render(colunas[7-j], 1, self.azulescuro) 
                        self.tela.blit(texto_pontuacao, ((j * 100) + 80, 775)) 
                elif i == 7 and j % 2 == 0: 
                    if self.visaodojogador == 'claras':
                        texto_pontuacao = self.fonte.render(colunas[j], 1, self.azulclaro) 
                        self.tela.blit(texto_pontuacao, ((j * 100) + 80, 775))
                    else:
                        texto_pontuacao = self.fonte.render(colunas[7-j], 1, self.azulclaro) 
                        self.tela.blit(texto_pontuacao, ((j * 100) + 80, 775))

        self.posicionarpecas() 
        self.possiveismovimentos() 

    def promocaodepeao (self):
        j = self.posicaodoclique[0]
        i = self.posicaodoclique[1]
        #Regras pro peão claro
        if self.mapatabuleiro[i][j] == 'c_pe':
            if self.visaodojogador == 'claras' and i == 0:
                self.mapatabuleiro[i][j] = 'c_ra'
            if self.visaodojogador == 'escuras' and i == 7:
                self.mapatabuleiro[i][j] = 'c_ra'      
        elif self.mapatabuleiro[i][j] == 'e_pe':
            if self.visaodojogador == 'claras' and i == 7:
                self.mapatabuleiro[i][j] = 'e_ra'
            if self.visaodojogador == 'escuras' and i == 0:
                self.mapatabuleiro[i][j] = 'e_ra'

    def memoriaenpassant(self): 
        j = self.posicaodoclique[0] 
        i = self.posicaodoclique[1] 
        ultimoi = self.ultimaposicaodoclique[1]
        if self.pecaselecionada[2:] == 'pe':
            if i == 3 and ultimoi == 1:
                self.enpassant = [j, ultimoi + 1]      
            elif i == 4 and ultimoi == 6:
                self.enpassant = [j, ultimoi - 1]

    def roque(self): 
        j = self.posicaodoclique[0]
        i = self.posicaodoclique[1]
        ultimo_j = self.ultimaposicaodoclique[0] 
        ultimo_i = self.ultimaposicaodoclique[1] 
        
        ultima_peca_selecionada = self.mapatabuleiro[ultimo_i][ultimo_j]
        
        if self.visaodojogador == 'claras' and self.vezdojogador == 'claras' and ultima_peca_selecionada == 'c_re':
            
            if j == 6 and i == 7 and ultimo_j == 4 and ultimo_i == 7:
                self.mapatabuleiro[7][7] = '' 
                self.mapatabuleiro[7][5] = 'c_tr' 
                self.condicaoroqueclaras[2] = False 
                self.condicaoroqueclaras[1] = False
                
            elif j == 2 and i == 7 and ultimo_j == 4 and ultimo_i == 7:
                self.mapatabuleiro[7][0] = '' 
                self.mapatabuleiro[7][3] = 'c_tr' 
                self.condicaoroqueclaras[0] = False 
                self.condicaoroqueclaras[1] = False

        elif self.visaodojogador == 'claras' and self.vezdojogador == 'escuras' and ultima_peca_selecionada == 'e_re':
            
            if j == 6 and i == 0 and ultimo_j == 4 and ultimo_i == 0:
                self.mapatabuleiro[0][7] = ''
                self.mapatabuleiro[0][5] = 'e_tr'
                self.condicaoroqueescuras[2] = False
                self.condicaoroqueescuras[1] = False
            elif j == 2 and i == 0 and ultimo_j == 4 and ultimo_i == 0:
                self.mapatabuleiro[0][0] = ''
                self.mapatabuleiro[0][3] = 'e_tr'
                self.condicaoroqueescuras[0] = False
                self.condicaoroqueescuras[1] = False

        elif self.visaodojogador == 'escuras' and self.vezdojogador == 'claras' and ultima_peca_selecionada == 'c_re':
            if j == 5 and i == 0 and ultimo_j == 3 and ultimo_i == 0:
                self.mapatabuleiro[0][7] = ''
                self.mapatabuleiro[0][4] = 'c_tr'
                self.condicaoroqueclaras[2] = False
                self.condicaoroqueclaras[1] = False
            elif j == 1 and i == 0 and ultimo_j == 3 and ultimo_i == 0:
                self.mapatabuleiro[0][0] = ''
                self.mapatabuleiro[0][2] = 'c_tr'
                self.condicaoroqueclaras[0] = False
                self.condicaoroqueclaras[1] = False

        elif self.visaodojogador == 'escuras' and self.vezdojogador == 'escuras' and ultima_peca_selecionada == 'e_re':
            if j == 5 and i == 7 and ultimo_j == 3 and ultimo_i == 7:
                self.mapatabuleiro[7][7] = ''
                self.mapatabuleiro[7][4] = 'e_tr'
                self.condicaoroqueescuras[2] = False
                self.condicaoroqueescuras[1] = False
            elif j == 1 and i == 7 and ultimo_j == 3 and ultimo_i == 7:
                self.mapatabuleiro[7][0] = ''
                self.mapatabuleiro[7][2] = 'e_tr'
                self.condicaoroqueescuras[0] = False
                self.condicaoroqueescuras[1] = False

    def caminhosroque(self):
        j = self.posicaodoclique[0]
        i = self.posicaodoclique[1]
        ultima_peca_selecionada = self.mapatabuleiro[i][j]

        if self.visaodojogador == 'claras' and self.vezdojogador == 'claras' and ultima_peca_selecionada == 'c_re':
            if self.condicaoroqueclaras[1]: 
                if self.condicaoroqueclaras[0]:
                    if self.mapatabuleiro[7][3] == '' and self.mapatabuleiro[7][2] == '' and self.mapatabuleiro[7][1] == '':   
                        if self.reiemxeque('e', 4, 7) == False and self.reiemxeque('e', 3, 7) == False and self.reiemxeque('e', 2, 7) == False:
                            self.mapaacoes[7][2] = '.' 
                if self.condicaoroqueclaras[2]: 
                    if self.mapatabuleiro[7][5] == '' and self.mapatabuleiro[7][6] == '':
                        if self.reiemxeque('e', 4, 7) == False and self.reiemxeque('e', 5, 7) == False and self.reiemxeque('e', 6, 7) == False:
                            self.mapaacoes[7][6] = '.' 
        elif self.visaodojogador == 'claras' and self.vezdojogador == 'escuras' and ultima_peca_selecionada == 'e_re':
            if self.condicaoroqueescuras[1]:
                if self.condicaoroqueescuras[0]:
                    if self.mapatabuleiro[0][3] == '' and self.mapatabuleiro[0][2] == '' and self.mapatabuleiro[0][1] == '':
                        if self.reiemxeque('c', 4, 0) == False and self.reiemxeque('c', 3, 0) == False and self.reiemxeque('c', 2, 0) == False:
                            self.mapaacoes[0][2] = '.'
                if self.condicaoroqueescuras[2]:
                    if self.mapatabuleiro[0][5] == '' and self.mapatabuleiro[0][6] == '':
                        if self.reiemxeque('c', 4, 0) == False and self.reiemxeque('c', 5, 0) == False and self.reiemxeque('c', 6, 0) == False:
                            self.mapaacoes[0][6] = '.'
        elif self.visaodojogador == 'escuras' and self.vezdojogador == 'claras' and ultima_peca_selecionada == 'c_re':
            if self.condicaoroqueclaras[1]:
                if self.condicaoroqueclaras[0]:
                    if self.mapatabuleiro[0][2] == '' and self.mapatabuleiro[0][1] == '':
                        if self.reiemxeque('e', 3, 0) == False and self.reiemxeque('e', 2, 0) == False and self.reiemxeque('e', 1, 0) == False:
                            self.mapaacoes[0][1] = '.'
                if self.condicaoroqueclaras[2]:
                    if self.mapatabuleiro[0][4] == '' and self.mapatabuleiro[0][5] == '' and self.mapatabuleiro[0][6] == '':
                        if self.reiemxeque('e', 3, 0) == False and self.reiemxeque('e', 4, 0) == False and self.reiemxeque('e', 5, 0) == False:
                            self.mapaacoes[0][5] = '.'
        elif self.visaodojogador == 'escuras' and self.vezdojogador == 'escuras' and ultima_peca_selecionada == 'e_re':
            if self.condicaoroqueescuras[1]:
                if self.condicaoroqueescuras[0]:
                    if self.mapatabuleiro[7][2] == '' and self.mapatabuleiro[7][1] == '':
                        if self.reiemxeque('c', 3, 7) == False and self.reiemxeque('c', 2, 7) == False and self.reiemxeque('c', 1, 7) == False:
                            self.mapaacoes[7][1] = '.'
                if self.condicaoroqueescuras[2]:
                    if self.mapatabuleiro[7][4] == '' and self.mapatabuleiro[7][5] == '' and self.mapatabuleiro[7][6] == '':
                        if self.reiemxeque('c', 3, 7) == False and self.reiemxeque('c', 4, 7) == False and self.reiemxeque('c', 5, 7) == False:
                            self.mapaacoes[7][5] = '.'

    def novasvariaveisroque(self):
        j = self.posicaodoclique[0]
        i = self.posicaodoclique[1]
        ultimo_j = self.ultimaposicaodoclique[0]
        ultimo_i = self.ultimaposicaodoclique[1]
        
        peca_movida = self.mapatabuleiro[ultimo_i][ultimo_j]
        
        # O fatiamento [2:] pega as duas últimas letras. Checamos se a peça que se moveu foi Torre ('tr') ou Rei ('re')
        if peca_movida[2:] in ['tr', 're']:
            
            # 1. VISÃO DAS CLARAS NA BASE / TURNO DAS CLARAS
            if self.visaodojogador == 'claras' and self.vezdojogador == 'claras':
                
                # A Torre da Esquerda (coluna 0) se moveu? Queima a condição 0.
                if self.condicaoroqueclaras[0] == True and ultimo_j == 0 and ultimo_i == 7:
                    self.condicaoroqueclaras[0] = False
                    
                # O Rei (coluna 4) se moveu? 
                elif self.condicaoroqueclaras[1] == True and ultimo_j == 4 and ultimo_i == 7:
                    # Se ele andou para as casas imediatamente ao redor dele (movimento normal), queima a condição 1.
                    if j >= 3 and i >= 6 and j <= 5: 
                        self.condicaoroqueclaras[1] = False
                        
                # A Torre da Direita (coluna 7) se moveu? Queima a condição 2.
                elif self.condicaoroqueclaras[2] == True and ultimo_j == 7 and ultimo_i == 7:
                    self.condicaoroqueclaras[2] = False
                    
            # 2. VISÃO DAS CLARAS NA BASE / TURNO DAS ESCURAS
            elif self.visaodojogador == 'claras' and self.vezdojogador == 'escuras':
                if self.condicaoroqueescuras[0] == True and ultimo_j == 0 and ultimo_i == 0:
                    self.condicaoroqueescuras[0] = False
                elif self.condicaoroqueescuras[1] == True and ultimo_j == 4 and ultimo_i == 0:
                    if j >= 3 and i <= 1 and j <= 5:
                        self.condicaoroqueescuras[1] = False
                elif self.condicaoroqueescuras[2] == True and ultimo_j == 7 and ultimo_i == 0:
                    self.condicaoroqueescuras[2] = False
                    
            # 3. VISÃO DAS ESCURAS NA BASE (Tabuleiro Invertido) / TURNO DAS CLARAS
            elif self.visaodojogador == 'escuras' and self.vezdojogador == 'claras':
                if self.condicaoroqueclaras[0] == True and ultimo_j == 0 and ultimo_i == 0:
                    self.condicaoroqueclaras[0] = False
                elif self.condicaoroqueclaras[1] == True and ultimo_j == 3 and ultimo_i == 0:
                    if j >= 2 and i >= 1 and j <= 4:
                        self.condicaoroqueclaras[1] = False
                elif self.condicaoroqueclaras[2] == True and ultimo_j == 7 and ultimo_i == 0:
                    self.condicaoroqueclaras[2] = False
                    
            # 4. VISÃO DAS ESCURAS NA BASE (Tabuleiro Invertido) / TURNO DAS ESCURAS
            elif self.visaodojogador == 'escuras' and self.vezdojogador == 'escuras':
                if self.condicaoroqueescuras[0] == True and ultimo_j == 0 and ultimo_i == 7:
                    self.condicaoroqueescuras[0] = False
                elif self.condicaoroqueescuras[1] == True and ultimo_j == 3 and ultimo_i == 7:
                    if j >= 2 and i <= 6 and j <= 4:
                        self.condicaoroqueescuras[1] = False
                elif self.condicaoroqueescuras[2] == True and ultimo_j == 7 and ultimo_i == 7:
                    self.condicaoroqueescuras[2] = False

    def moveroucapturar(self): 
        if self.pecaselecionada != None and self.ultimaposicaodoclique != None:
            j = self.posicaodoclique[0]
            i = self.posicaodoclique[1]
            ultimo_j = self.ultimaposicaodoclique[0]
            ultimo_i = self.ultimaposicaodoclique[1]
            peca_movida = self.mapatabuleiro[ultimo_i][ultimo_j]
            if self.mapaacoes[i][j] == '.' or self.mapaacoes[i][j] == 'o':
                self.novasvariaveisroque()
                self.roque()
                self.mapatabuleiro[i][j] = peca_movida
                self.pecaselecionada = peca_movida
                self.mapatabuleiro[ultimo_i][ultimo_j] = '' 
                if peca_movida[2:] == 'pe':
                    if self.enpassant != None: 
                        j_ep = self.enpassant[0]
                        i_ep = self.enpassant[1]
                        if j_ep == j and i_ep == i:
                            if ultimo_i > i:
                                self.mapatabuleiro[i+1][j] = ''
                            elif ultimo_i < i:
                                self.mapatabuleiro[i-1][j] = ''
                self.promocaodepeao()
                if self.vezdojogador == 'claras':
                    self.vezdojogador = 'escuras'
                    self.enpassant = None
                elif self.vezdojogador == 'escuras':
                    self.vezdojogador = 'claras'
                    self.enpassant = None
                self.memoriaenpassant()
                if self.semjogadasvalidas():
                    self.vencedor = 'Claras' if self.vezdojogador == 'escuras' else 'Escuras'
                    self.estadofinal = True

    def caminhopeca(self, caminho_livre, peca_inimiga, passo_j, passo_i): 
        j = self.posicaodoclique[0]
        i = self.posicaodoclique[1]
        if j + passo_j <= -1 or i + passo_i <= -1:
            return False
        try:
            if caminho_livre == True:
                if self.mapatabuleiro[i + passo_i][j + passo_j] == '':
                    if self.jogadasegura(j, i, j + passo_j, i + passo_i):
                        self.mapaacoes[i + passo_i][j + passo_j] = '.'
                    return True 
                elif self.mapatabuleiro[i + passo_i][j + passo_j][0:1] == peca_inimiga:
                    if self.jogadasegura(j, i, j + passo_j, i + passo_i):
                        self.mapaacoes[i + passo_i][j + passo_j] = 'o' 
                    return False          
            else:
                return False  
        except:
            return False
        
    def limparmapaacoes(self):
            for i in range(8):
                for j in range(8):
                    self.mapaacoes[i][j] = '' 

    def movimentopeao(self):
        if self.pecaselecionada != None:
            if self.pecaselecionada[2:] == 'pe': 
                j = self.posicaodoclique[0]
                i = self.posicaodoclique[1]
                
                # --- CENÁRIO 1: VISÃO DAS CLARAS / JOGAM CLARAS (Peão Claro subindo) ---
                if self.visaodojogador == 'claras' and self.vezdojogador == 'claras' and self.pecaselecionada[0:1] == 'c':
                    if i >= 1: # Proteção contra o topo da tela
                        
                        # Ataque Diagonal Esquerda
                        if j > 0 and self.mapatabuleiro[i-1][j-1][0:1] == 'e': 
                            if self.jogadasegura(j, i, j-1, i-1): # <--- SIMULADOR
                                self.mapaacoes[i-1][j-1] = 'o'
                            
                        # Movimento Reto
                        if self.mapatabuleiro[i-1][j] == '':
                            if self.jogadasegura(j, i, j, i-1): # <--- SIMULADOR (1 Casa)
                                self.mapaacoes[i-1][j] = '.' 
                            if i == 6 and self.mapatabuleiro[i-2][j] == '' and self.mapatabuleiro[i-1][j] == '':
                                if self.jogadasegura(j, i, j, i-2): # <--- SIMULADOR (2 Casas)
                                    self.mapaacoes[i-2][j] = '.' 
                                
                        # Ataque Diagonal Direita
                        if j < 7 and self.mapatabuleiro[i-1][j+1][0:1] == 'e':
                            if self.jogadasegura(j, i, j+1, i-1): # <--- SIMULADOR
                                self.mapaacoes[i-1][j+1] = 'o'
                            
                        # Checagem do En Passant
                        if self.enpassant != None:
                            j_ep = self.enpassant[0]
                            i_ep = self.enpassant[1]
                            if i_ep == i-1 and j_ep == j-1:
                                if self.jogadasegura(j, i, j-1, i-1): # <--- SIMULADOR
                                    self.mapaacoes[i-1][j-1] = 'o'
                            elif i_ep == i-1 and j_ep == j+1:
                                if self.jogadasegura(j, i, j+1, i-1): # <--- SIMULADOR
                                    self.mapaacoes[i-1][j+1] = 'o'

                # --- CENÁRIO 2: VISÃO DAS CLARAS / JOGAM ESCURAS (Peão Escuro descendo) ---
                elif self.visaodojogador == 'claras' and self.vezdojogador == 'escuras' and self.pecaselecionada[0:1] == 'e':
                    if i <= 6:
                        # Ataque Diagonal Esquerda
                        if j > 0 and self.mapatabuleiro[i+1][j-1][0:1] == 'c':
                            if self.jogadasegura(j, i, j-1, i+1): # <--- SIMULADOR
                                self.mapaacoes[i+1][j-1] = 'o'
                        # Movimento Reto
                        if self.mapatabuleiro[i+1][j] == '':
                            if self.jogadasegura(j, i, j, i+1): # <--- SIMULADOR (1 Casa)
                                self.mapaacoes[i+1][j] = '.'
                            if i == 1 and self.mapatabuleiro[i+2][j] == '' and self.mapatabuleiro[i+1][j] == '':
                                if self.jogadasegura(j, i, j, i+2): # <--- SIMULADOR (2 Casas)
                                    self.mapaacoes[i+2][j] = '.'
                        # Ataque Diagonal Direita
                        if j < 7 and self.mapatabuleiro[i+1][j+1][0:1] == 'c':
                            if self.jogadasegura(j, i, j+1, i+1): # <--- SIMULADOR
                                self.mapaacoes[i+1][j+1] = 'o'
                        # Checagem do En Passant
                        if self.enpassant != None:
                            j_ep = self.enpassant[0]
                            i_ep = self.enpassant[1]
                            if i_ep == i+1 and j_ep == j-1:
                                if self.jogadasegura(j, i, j-1, i+1): # <--- SIMULADOR
                                    self.mapaacoes[i+1][j-1] = 'o'
                            elif i_ep == i+1 and j_ep == j+1:
                                if self.jogadasegura(j, i, j+1, i+1): # <--- SIMULADOR
                                    self.mapaacoes[i+1][j+1] = 'o'

                # --- CENÁRIO 3: VISÃO DAS ESCURAS / JOGAM ESCURAS (Peão Escuro subindo) ---
                elif self.visaodojogador == 'escuras' and self.vezdojogador == 'escuras' and self.pecaselecionada[0:1] == 'e':
                    if i >= 1:
                        # Ataque Diagonal Esquerda
                        if j > 0 and self.mapatabuleiro[i-1][j-1][0:1] == 'c':
                            if self.jogadasegura(j, i, j-1, i-1): # <--- SIMULADOR
                                self.mapaacoes[i-1][j-1] = 'o'
                        # Movimento Reto
                        if self.mapatabuleiro[i-1][j] == '':
                            if self.jogadasegura(j, i, j, i-1): # <--- SIMULADOR (1 Casa)
                                self.mapaacoes[i-1][j] = '.'
                            if i == 6 and self.mapatabuleiro[i-2][j] == '' and self.mapatabuleiro[i-1][j] == '':
                                if self.jogadasegura(j, i, j, i-2): # <--- SIMULADOR (2 Casas)
                                    self.mapaacoes[i-2][j] = '.'
                        # Ataque Diagonal Direita
                        if j < 7 and self.mapatabuleiro[i-1][j+1][0:1] == 'c':
                            if self.jogadasegura(j, i, j+1, i-1): # <--- SIMULADOR
                                self.mapaacoes[i-1][j+1] = 'o'
                        # Checagem do En Passant
                        if self.enpassant != None:
                            j_ep = self.enpassant[0]
                            i_ep = self.enpassant[1]
                            if i_ep == i-1 and j_ep == j-1:
                                if self.jogadasegura(j, i, j-1, i-1): # <--- SIMULADOR
                                    self.mapaacoes[i-1][j-1] = 'o'
                            elif i_ep == i-1 and j_ep == j+1:
                                if self.jogadasegura(j, i, j+1, i-1): # <--- SIMULADOR
                                    self.mapaacoes[i-1][j+1] = 'o'

                # --- CENÁRIO 4: VISÃO DAS ESCURAS / JOGAM CLARAS (Peão Claro descendo) ---
                elif self.visaodojogador == 'escuras' and self.vezdojogador == 'claras' and self.pecaselecionada[0:1] == 'c':
                    if i <= 6:
                        # Ataque Diagonal Esquerda
                        if j > 0 and self.mapatabuleiro[i+1][j-1][0:1] == 'e':
                            if self.jogadasegura(j, i, j-1, i+1): # <--- SIMULADOR
                                self.mapaacoes[i+1][j-1] = 'o'
                        # Movimento Reto
                        if self.mapatabuleiro[i+1][j] == '':
                            if self.jogadasegura(j, i, j, i+1): # <--- SIMULADOR (1 Casa)
                                self.mapaacoes[i+1][j] = '.'
                            if i == 1 and self.mapatabuleiro[i+2][j] == '' and self.mapatabuleiro[i+1][j] == '':
                                if self.jogadasegura(j, i, j, i+2): # <--- SIMULADOR (2 Casas)
                                    self.mapaacoes[i+2][j] = '.'
                        # Ataque Diagonal Direita
                        if j < 7 and self.mapatabuleiro[i+1][j+1][0:1] == 'e':
                            if self.jogadasegura(j, i, j+1, i+1): # <--- SIMULADOR
                                self.mapaacoes[i+1][j+1] = 'o'
                        # Checagem do En Passant
                        if self.enpassant != None:
                            j_ep = self.enpassant[0]
                            i_ep = self.enpassant[1]
                            if i_ep == i+1 and j_ep == j-1:
                                if self.jogadasegura(j, i, j-1, i+1): # <--- SIMULADOR
                                    self.mapaacoes[i+1][j-1] = 'o'
                            elif i_ep == i+1 and j_ep == j+1:
                                if self.jogadasegura(j, i, j+1, i+1): # <--- SIMULADOR
                                    self.mapaacoes[i+1][j+1] = 'o'

    def movimentocavalo(self):
        if self.pecaselecionada != None:
            if self.pecaselecionada[2:] == 'cv':
                j = self.posicaodoclique[0]
                i = self.posicaodoclique[1]
                direcao = True
                movimentos = [[1, 2], [2, 1], [2, -1], [1, -2], [-1, -2], [-2, -1], [-2, 1], [-1, 2]]
                for movimento in movimentos:
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        _ = self.caminhopeca(direcao, 'e', movimento[0], movimento[1])
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        _ = self.caminhopeca(direcao, 'c', movimento[0], movimento[1])

    def movimentobispo(self): 
        if self.pecaselecionada != None:
            if self.pecaselecionada[2:] == 'bp':
                j = self.posicaodoclique[0]
                i = self.posicaodoclique[1]
                direcao = [True, True, True, True]
                for passo in range(1, 8):
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[0] = self.caminhopeca(direcao[0], 'e', passo, -passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[0] = self.caminhopeca(direcao[0], 'c', passo, -passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[1] = self.caminhopeca(direcao[1], 'e', passo, passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[1] = self.caminhopeca(direcao[1], 'c', passo, passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[2] = self.caminhopeca(direcao[2], 'e', -passo, passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[2] = self.caminhopeca(direcao[2], 'c', -passo, passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[3] = self.caminhopeca(direcao[3], 'e', -passo, -passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[3] = self.caminhopeca(direcao[3], 'c', -passo, -passo)

    def movimentotorre(self):
        if self.pecaselecionada != None:
            if self.pecaselecionada[2:] == 'tr':
                j = self.posicaodoclique[0]
                i = self.posicaodoclique[1]
                direcao = [True, True, True, True]
                for passo in range(1, 8):
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[0] = self.caminhopeca(direcao[0], 'e', 0, -passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[0] = self.caminhopeca(direcao[0], 'c', 0, -passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[1] = self.caminhopeca(direcao[1], 'e', passo, 0)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[1] = self.caminhopeca(direcao[1], 'c', passo, 0)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[2] = self.caminhopeca(direcao[2], 'e', 0, passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[2] = self.caminhopeca(direcao[2], 'c', 0, passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[3] = self.caminhopeca(direcao[3], 'e', -passo, 0)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[3] = self.caminhopeca(direcao[3], 'c', -passo, 0)

    def movimentorainha(self):
        if self.pecaselecionada != None:
            if self.pecaselecionada[2:] == 'ra':
                j = self.posicaodoclique[0]
                i = self.posicaodoclique[1]
                direcao = [True, True, True, True, True, True, True, True]
                for passo in range(1, 8):
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[0] = self.caminhopeca(direcao[0], 'e', 0, -passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[0] = self.caminhopeca(direcao[0], 'c', 0, -passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[1] = self.caminhopeca(direcao[1], 'e', passo, -passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[1] = self.caminhopeca(direcao[1], 'c', passo, -passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[2] = self.caminhopeca(direcao[2], 'e', passo, 0)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[2] = self.caminhopeca(direcao[2], 'c', passo, 0)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[3] = self.caminhopeca(direcao[3], 'e', passo, passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[3] = self.caminhopeca(direcao[3], 'c', passo, passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[4] = self.caminhopeca(direcao[4], 'e', 0, passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[4] = self.caminhopeca(direcao[4], 'c', 0, passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[5] = self.caminhopeca(direcao[5], 'e', -passo, passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[5] = self.caminhopeca(direcao[5], 'c', -passo, passo)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[6] = self.caminhopeca(direcao[6], 'e', -passo, 0)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[6] = self.caminhopeca(direcao[6], 'c', -passo, 0)
                    if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                        direcao[7] = self.caminhopeca(direcao[7], 'e', -passo, -passo)
                    elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                        direcao[7] = self.caminhopeca(direcao[7], 'c', -passo, -passo)

    def inimigochecando(self, caminholivre, pecainimiga, j, i, passo_j, passo_i):
        if j + passo_j <= -1 or i + passo_i <= -1:
            return False, False
        elif j + passo_j >= 8 or i + passo_i >= 8:
            return False, False
        if pecainimiga[0:1] == 'c':
            rei = 'e_re'
        else:
            rei = 'c_re'
        if caminholivre:
            if self.mapatabuleiro[i + passo_i][j + passo_j] == pecainimiga:
                return False, True 
            elif self.mapatabuleiro[i + passo_i][j + passo_j] == rei:
                return True, False 
            elif self.mapatabuleiro[i + passo_i][j + passo_j] == '':
                return True, False
            elif self.mapatabuleiro[i + passo_i][j + passo_j] != '':
                return False, False 
        else:
            return False, False

    def reiemxeque(self, cor_inimiga, j, i):
        movimentos_cavalo = [[1, 2], [2, 1], [2, -1], [1, -2], [-1, -2], [-2, -1], [-2, 1], [-1, 2]]
        for mov in movimentos_cavalo:
            if 0 <= i + mov[1] <= 7 and 0 <= j + mov[0] <= 7:
                if self.mapatabuleiro[i + mov[1]][j + mov[0]] == cor_inimiga + '_cv':
                    return True 
        for passo_i in range(-1, 2):
            for passo_j in range(-1, 2):
                if 0 <= i + passo_i <= 7 and 0 <= j + passo_j <= 7:
                    if self.mapatabuleiro[i + passo_i][j + passo_j] == cor_inimiga + '_re':
                        return True 
        if (self.visaodojogador == 'claras' and cor_inimiga == 'e') or (self.visaodojogador == 'escuras' and cor_inimiga == 'c'):
            dir_peao = -1 
        else:
            dir_peao = 1  
        if 0 <= i + dir_peao <= 7:
            if j - 1 >= 0 and self.mapatabuleiro[i + dir_peao][j - 1] == cor_inimiga + '_pe':
                return True 
            if j + 1 <= 7 and self.mapatabuleiro[i + dir_peao][j + 1] == cor_inimiga + '_pe':
                return True 
        diagonais = [[1, 1], [1, -1], [-1, 1], [-1, -1]]
        for dir_j, dir_i in diagonais:
            livre_bp = True
            livre_ra = True
            for passo in range(1, 8):
                if livre_bp:
                    livre_bp, xeque = self.inimigochecando(livre_bp, cor_inimiga + '_bp', j, i, dir_j * passo, dir_i * passo)
                    if xeque: return True
                if livre_ra:
                    livre_ra, xeque = self.inimigochecando(livre_ra, cor_inimiga + '_ra', j, i, dir_j * passo, dir_i * passo)
                    if xeque: return True
        retas = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        for dir_j, dir_i in retas:
            livre_tr = True
            livre_ra = True
            for passo in range(1, 8):
                if livre_tr:
                    livre_tr, xeque = self.inimigochecando(livre_tr, cor_inimiga + '_tr', j, i, dir_j * passo, dir_i * passo)
                    if xeque: return True
                if livre_ra:
                    livre_ra, xeque = self.inimigochecando(livre_ra, cor_inimiga + '_ra', j, i, dir_j * passo, dir_i * passo)
                    if xeque: return True
        return False 

    def jogadasegura(self, j_origem, i_origem, j_destino, i_destino):
        peca_movida = self.mapatabuleiro[i_origem][j_origem]
        peca_alvo = self.mapatabuleiro[i_destino][j_destino]
        self.mapatabuleiro[i_destino][j_destino] = peca_movida
        self.mapatabuleiro[i_origem][j_origem] = ''
        cor_aliada = peca_movida[0:1]
        rei_aliado = cor_aliada + '_re'
        cor_inimiga = 'e' if cor_aliada == 'c' else 'c'  
        rei_j, rei_i = 0, 0
        for linha in range(8):
            for coluna in range(8):
                if self.mapatabuleiro[linha][coluna] == rei_aliado:
                    rei_j = coluna
                    rei_i = linha
        em_perigo = self.reiemxeque(cor_inimiga, rei_j, rei_i)
        self.mapatabuleiro[i_origem][j_origem] = peca_movida
        self.mapatabuleiro[i_destino][j_destino] = peca_alvo
        return not em_perigo

    def semjogadasvalidas(self):
        cor_atual = 'c' if self.vezdojogador == 'claras' else 'e'
        cor_inimiga = 'e' if cor_atual == 'c' else 'c'
        rei_j, rei_i = 0, 0
        for i in range(8):
            for j in range(8):
                if self.mapatabuleiro[i][j] == cor_atual + '_re':
                    rei_j, rei_i = j, i
        if not self.reiemxeque(cor_inimiga, rei_j, rei_i):
            return False
        for i in range(8):
            for j in range(8):
                peca = self.mapatabuleiro[i][j]
                if peca != '' and peca[0:1] == cor_atual:
                    tipo = peca[2:]
                    for dest_i in range(8):
                        for dest_j in range(8):
                            if self.mapatabuleiro[dest_i][dest_j][0:1] == cor_atual:
                                continue
                            movimento_valido = False
                            if tipo == 're':
                                if abs(dest_j - j) <= 1 and abs(dest_i - i) <= 1:
                                    movimento_valido = True
                            elif tipo == 'cv':
                                if (abs(dest_j - j) == 1 and abs(dest_i - i) == 2) or (abs(dest_j - j) == 2 and abs(dest_i - i) == 1):
                                    movimento_valido = True
                            elif tipo == 'pe':
                                dir_peao = -1 if (self.visaodojogador == 'claras' and cor_atual == 'c') or (self.visaodojogador == 'escuras' and cor_atual == 'e') else 1
                                if dest_j == j and dest_i == i + dir_peao and self.mapatabuleiro[dest_i][dest_j] == '':
                                    movimento_valido = True
                                elif abs(dest_j - j) == 1 and dest_i == i + dir_peao and self.mapatabuleiro[dest_i][dest_j] != '':
                                    movimento_valido = True 
                            elif tipo in ['tr', 'bp', 'ra']:
                                passo_j = 0 if dest_j == j else (1 if dest_j > j else -1)
                                passo_i = 0 if dest_i == i else (1 if dest_i > i else -1)
                                is_reta = (passo_j == 0 or passo_i == 0)
                                is_diag = (abs(dest_j - j) == abs(dest_i - i))
                                if (tipo == 'tr' and is_reta) or (tipo == 'bp' and is_diag) or (tipo == 'ra' and (is_reta or is_diag)):
                                    caminho_livre = True
                                    cj, ci = j + passo_j, i + passo_i
                                    while cj != dest_j or ci != dest_i:
                                        if self.mapatabuleiro[ci][cj] != '':
                                            caminho_livre = False
                                            break
                                        cj += passo_j
                                        ci += passo_i
                                    if caminho_livre:
                                        movimento_valido = True
                            if movimento_valido:
                                if self.jogadasegura(j, i, dest_j, dest_i):
                                    return False                     
        return True 

    def movimentorei(self): 
        if self.pecaselecionada != None:
            if self.pecaselecionada[2:] == 're':
                j = self.posicaodoclique[0]
                i = self.posicaodoclique[1]
                direcoes = [[0, -1], [1, -1], [1, 0], [1, 1], [0, 1], [-1, 1], [-1, 0], [-1, -1]]
                for passo_j, passo_i in direcoes:
                    if 0 <= i + passo_i <= 7 and 0 <= j + passo_j <= 7:
                        if self.vezdojogador == 'claras' and self.mapatabuleiro[i][j][0:1] == 'c':
                            if self.reiemxeque('e', j + passo_j, i + passo_i) == False:
                                _ = self.caminhopeca(True, 'e', passo_j, passo_i)
                        elif self.vezdojogador == 'escuras' and self.mapatabuleiro[i][j][0:1] == 'e':
                            if self.reiemxeque('c', j + passo_j, i + passo_i) == False:
                                _ = self.caminhopeca(True, 'c', passo_j, passo_i)
                self.caminhosroque()   

    def acoesmouse(self, mouse):
        if mouse[2][0] == True:
            for i in range(8):
                for j in range(8):
                    if mouse[0][0] >= (j * 100) and mouse[0][0] <= (j * 100) + 100 and mouse[0][1] >= (i * 100) and mouse[0][1] <= (i * 100) + 100:
                        if self.posicaodoclique != None:
                            ultimo_j = self.posicaodoclique[0]
                            ultimo_i = self.posicaodoclique[1]
                            self.ultimaposicaodoclique = [ultimo_j, ultimo_i]
                            self.ultimapecaselecionada = self.mapatabuleiro[ultimo_i][ultimo_j]
                        self.pecaselecionada = self.mapatabuleiro[i][j]
                        self.posicaodoclique = [j, i]      

    def novojogo(self): 

        self.visaodojogador = 'claras'
        self.vezdojogador = 'claras'

        self.pecaselecionada = None
        self.ultimapecaselecionada = None
        self.posicaodoclique = None
        self.ultimaposicaodoclique = None

        self.enpassant = None
        self.condicaoroqueclaras = [True, True, True]
        self.condicaoroqueescuras = [True, True, True]

        self.vencedor = ''
        self.estadofinal = False

        self.mapatabuleiro = [['e_tr','e_cv','e_bp','e_ra','e_re','e_bp','e_cv','e_tr'],
                              ['e_pe','e_pe','e_pe','e_pe','e_pe','e_pe','e_pe','e_pe'],
                              [  '',    '',    '',    '',    '',    '',    '',    ''],
                              [  '',    '',    '',    '',    '',    '',    '',    ''],
                              [  '',    '',    '',    '',    '',    '',    '',    ''],
                              [  '',    '',    '',    '',    '',    '',    '',    ''],
                              ['c_pe','c_pe','c_pe','c_pe','c_pe','c_pe','c_pe','c_pe'],
                              ['c_tr','c_cv','c_bp','c_ra','c_re','c_bp','c_cv','c_tr']]

        self.mapaacoes = [['','','','','','','',''],
                          ['','','','','','','',''],
                          ['','','','','','','',''],
                          ['','','','','','','',''],
                          ['','','','','','','',''],
                          ['','','','','','','',''],
                          ['','','','','','','',''],
                          ['','','','','','','','']]

    def girartabuleiro(self):
        self.mapatabuleiro = [linha[::-1] for linha in self.mapatabuleiro[::-1]]
        if self.posicaodoclique != None:
            self.posicaodoclique = [7 - self.posicaodoclique[0], 7 - self.posicaodoclique[1]]    
        if self.ultimaposicaodoclique != None:
            self.ultimaposicaodoclique = [7 - self.ultimaposicaodoclique[0], 7 - self.ultimaposicaodoclique[1]]   
        if self.enpassant != None:
            self.enpassant = [7 - self.enpassant[0], 7 - self.enpassant[1]]    
        pivo = self.condicaoroqueclaras[0]
        self.condicaoroqueclaras[0] = self.condicaoroqueclaras[2]
        self.condicaoroqueclaras[2] = pivo
        pivo = self.condicaoroqueescuras[0]
        self.condicaoroqueescuras[0] = self.condicaoroqueescuras[2]
        self.condicaoroqueescuras[2] = pivo
        if self.visaodojogador == 'claras':
            self.visaodojogador = 'escuras'
        elif self.visaodojogador == 'escuras':
            self.visaodojogador = 'claras'     

    def teclas(self, tecla):
        if tecla == 'r':
            self.girartabuleiro()    
        if tecla == 'n':
            self.novojogo()

jogo = Chess() 
telatual = 'menu' 

fonte_titulo = pygame.font.SysFont("Arial", 60, bold=True)
fonte_botao = pygame.font.SysFont("Arial", 40, bold=True)
cor_fundo = jogo.azulclaro 
cor_botao = jogo.azulescuro
cor_texto = (255, 255, 255) 

while True:

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT: 
            pygame.quit()
            quit()
            
        if evento.type == pygame.MOUSEBUTTONDOWN and telatual == 'menu':
            if evento.button == 1: 
                mouse_x, mouse_y = pygame.mouse.get_pos()
                if 250 <= mouse_x <= 550 and 350 <= mouse_y <= 450:
                    telatual = 'jogo' 

        if evento.type == pygame.KEYDOWN and telatual == 'jogo': 
            tecla = pygame.key.name(evento.key)
            jogo.teclas(tecla) 
            if tecla == 'escape': 
                pygame.quit()
                quit()
                
            if tecla == 'x':
                jogo.vencedor = 'Claras'
                telatual = 'xequemate'

            if tecla == 'y':
                jogo.vencedor = 'Escuras'
                jogo.estadofinal = True
                telatual = 'xequemate'    

        if evento.type == pygame.KEYDOWN and telatual == 'xequemate': 
            tecla = pygame.key.name(evento.key)
            if tecla == 'n':
                jogo.novojogo()
                telatual = 'jogo'
            if tecla == 'escape': 
                pygame.quit()
                quit()

    if telatual == 'menu':
        jogo.tela.fill(cor_fundo) 
        
        texto_titulo = fonte_titulo.render("THE ULTIMATE CHESS", True, cor_botao)
        jogo.tela.blit(texto_titulo, (85, 150)) 
        
        pygame.draw.rect(jogo.tela, cor_botao, (250, 350, 300, 100), border_radius=20)
        
        texto_jogar = fonte_botao.render("JOGAR", True, cor_texto)
        jogo.tela.blit(texto_jogar, (335, 375))
        
        pygame.display.update() 

    elif telatual == 'jogo':
        
        posicao_mouse = pygame.mouse.get_pos() 
        botoes_pressionados = pygame.mouse.get_pressed() 
        gatilho_clique = jogo.mouseclicado(botoes_pressionados) 
        info_mouse = (posicao_mouse, botoes_pressionados, gatilho_clique)

        jogo.relogio.tick(60) 
        
        jogo.tabuleiro() 
        jogo.acoesmouse(info_mouse) 
        
        jogo.moveroucapturar() 
        
        if jogo.estadofinal == True:
            telatual = 'xequemate'
            
        jogo.limparmapaacoes() 
       
        jogo.movimentopeao()
        jogo.movimentocavalo()
        jogo.movimentobispo()
        jogo.movimentotorre()
        jogo.movimentorainha()
        jogo.movimentorei()

        jogo.ultimoclique = botoes_pressionados 
        
        pygame.display.update() 
        
    elif telatual == 'xequemate':
        
        jogo.tela.fill(cor_fundo) 
        
        texto_xm = fonte_titulo.render("XEQUEMATE!", True, (255, 80, 80)) # Vermelho para impacto
        texto_vitoria = fonte_titulo.render(f"Vitória das {jogo.vencedor}!", True, cor_botao)
        
        jogo.tela.blit(texto_xm, (220, 200))
        jogo.tela.blit(texto_vitoria, (150, 280))

        pygame.draw.rect(jogo.tela, cor_botao, (210, 450, 380, 100), border_radius=20)
        
        texto_novo = fonte_botao.render("NOVO JOGO [N]", True, cor_texto)
        jogo.tela.blit(texto_novo, (235, 475))
        
        pygame.display.update()
        