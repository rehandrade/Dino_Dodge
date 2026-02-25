import pygame
import random
import sys

pygame.init()

LARGURA = 600
ALTURA = 800
tela = pygame.display.set_mode((LARGURA, ALTURA))
pygame.display.set_caption("Dino Dodge: Extinção Iminente")

PRETO = (10, 10, 10)
BRANCO = (255, 255, 255)
VERDE = (50, 205, 50)
CINZA = (100, 100, 100)
CINZA_ESCURO = (60, 60, 60)
VERMELHO_FOGO = (255, 69, 0)
AZUL_BOTAO = (0, 120, 215)

fonte_p = pygame.font.SysFont("Arial", 30, bold=True)
fonte_g = pygame.font.SysFont("Arial", 60, bold=True)

def desenhar_dino(x, y):
    pygame.draw.rect(tela, VERDE, (x + 10, y + 10, 30, 30))
    pygame.draw.rect(tela, VERDE, (x + 25, y, 25, 20))
    pygame.draw.rect(tela, PRETO, (x + 40, y + 5, 5, 5))
    pygame.draw.rect(tela, VERDE, (x, y + 20, 15, 15))
    pygame.draw.rect(tela, VERDE, (x + 15, y + 40, 8, 10))
    pygame.draw.rect(tela, VERDE, (x + 27, y + 40, 8, 10))

def desenhar_asteroide(x, y, tam):
    pygame.draw.line(tela, VERMELHO_FOGO, (x + tam//2, y), (x + tam//2, y - 40), 3)
    pygame.draw.circle(tela, CINZA, (x + tam//2, y + tam//2), tam//2)
    pygame.draw.circle(tela, CINZA_ESCURO, (x + tam//3, y + tam//3), tam//6)
    pygame.draw.circle(tela, CINZA_ESCURO, (x + tam//1.5, y + tam//1.8), tam//8)

class Asteroide:
    def __init__(self):
        self.reset()
        
    def reset(self):
        self.tam = random.randint(30, 50)
        self.x = random.randint(0, LARGURA - self.tam)
        self.y = random.randint(-600, -50)
        self.vel = random.randint(8, 14)
        
    def cair(self):
        self.y += self.vel
        if self.y > ALTURA:
            self.reset()
            return True
        return False
    
def reiniciar_jogo():
    global dino_pos, asteroides, score, game_over
    dino_pos = [LARGURA // 2 - 25, ALTURA - 70]
    asteroides = [Asteroide() for _ in range(6)] 
    score = 0
    game_over = False

reiniciar_jogo()
clock = pygame.time.Clock()

# --- LOOP PRINCIPAL ---
while True:
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        if evento.type == pygame.MOUSEBUTTONDOWN and game_over:
            mouse_pos = pygame.mouse.get_pos()
            if 200 <= mouse_pos[0] <= 400 and 500 <= mouse_pos[1] <= 560:
                reiniciar_jogo()

    if not game_over:
        teclas = pygame.key.get_pressed()
        if teclas[pygame.K_LEFT] and dino_pos[0] > 0:
            dino_pos[0] -= 12
        if teclas[pygame.K_RIGHT] and dino_pos[0] < LARGURA - 50:
            dino_pos[0] += 12

        tela.fill(PRETO)
        
        for a in asteroides:
            if a.cair(): 
                score += 1
            desenhar_asteroide(a.x, a.y, a.tam)
            
            dino_rect = pygame.Rect(dino_pos[0], dino_pos[1], 50, 50)
            ast_rect = pygame.Rect(a.x, a.y, a.tam, a.tam)
            if dino_rect.colliderect(ast_rect):
                game_over = True

        desenhar_dino(dino_pos[0], dino_pos[1])
        
        texto_score = fonte_p.render(f"SCORE: {score}", True, BRANCO)
        tela.blit(texto_score, (15, 15))
        
        pygame.draw.line(tela, BRANCO, (0, ALTURA - 20), (LARGURA, ALTURA - 20), 2)

    else:
        tela.fill(PRETO)
        
        txt_go = fonte_g.render("GAME OVER", True, VERMELHO_FOGO)
        txt_final = fonte_p.render(f"Pontuação Final: {score}", True, BRANCO)
        
        tela.blit(txt_go, (LARGURA//2 - txt_go.get_width()//2, 250))
        tela.blit(txt_final, (LARGURA//2 - txt_final.get_width()//2, 330))
        
        botao_rect = pygame.Rect(200, 500, 200, 60)
        pygame.draw.rect(tela, AZUL_BOTAO, botao_rect, border_radius=12)
        
        txt_btn = fonte_p.render("REINICIAR", True, BRANCO)
        tela.blit(txt_btn, (LARGURA//2 - txt_btn.get_width()//2, 512))

    pygame.display.update()
    clock.tick(30)