import pygame
import random

LARGURA_TELA = 800
ALTURA_TELA = 600
LADO = 50
FPS = 60
SNAKE_SPEED = 5  # blocos por segundo

rodando = True


COMEU = True

QUANTAS_COMEU = 0

comida_x = random.randint(0, LARGURA_TELA - LADO)
comida_y = random.randint(0, ALTURA_TELA - LADO)

def gerar_comida():
    global COMEU
    global comida_x
    global comida_y
    if COMEU:
        COMEU = False
        comida_x = random.randint(0, LARGURA_TELA - LADO)
        comida_y = random.randint(0, ALTURA_TELA - LADO)
    return pygame.Rect(comida_x, comida_y, LADO, LADO)




class Snake:
    
    def __init__(self, x, y):
        self.body = [pygame.Rect(x, y, LADO, LADO)]
        self.direction = pygame.K_RIGHT

    @property
    def head(self):
        return self.body[0]

    def move(self):
        # Calcula nova posição da cabeça
        new_x = self.head.x
        new_y = self.head.y

        if self.direction == pygame.K_UP:
            new_y -= LADO
        elif self.direction == pygame.K_DOWN:
            new_y += LADO
        elif self.direction == pygame.K_RIGHT:
            new_x += LADO
        elif self.direction == pygame.K_LEFT:
            new_x -= LADO

        # Cria nova cabeça
        new_head = pygame.Rect(new_x, new_y, LADO, LADO)

        # Insere no início
        self.body.insert(0, new_head)

        # Remove a cauda (movimento normal)
        self.body.pop()

    def draw(self, tela):
        for parte in self.body:
            pygame.draw.rect(tela, "#AE5555", parte)


def proc_eventos(snake):
    global rodando

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.KEYDOWN:
            # evita voltar para trás direto
            if evento.key == pygame.K_UP and snake.direction != pygame.K_DOWN:
                snake.direction = pygame.K_UP
            elif evento.key == pygame.K_DOWN and snake.direction != pygame.K_UP:
                snake.direction = pygame.K_DOWN
            elif evento.key == pygame.K_RIGHT and snake.direction != pygame.K_LEFT:
                snake.direction = pygame.K_RIGHT
            elif evento.key == pygame.K_LEFT and snake.direction != pygame.K_RIGHT:
                snake.direction = pygame.K_LEFT


def proc_colisoes_paredes(snake, die_when_colide=True):
    head = snake.head

    # Modo: NÃO morre (limita na tela)
    if not die_when_colide:
        if head.x < 0:
            head.x = 0
        elif head.x + LADO > LARGURA_TELA:
            head.x = LARGURA_TELA - LADO

        if head.y < 0:
            head.y = 0
        elif head.y + LADO > ALTURA_TELA:
            head.y = ALTURA_TELA - LADO

        return False  # importante manter consistência

    # Modo: MORRE ao colidir
    if (
        head.x < 0 or
        head.x + LADO > LARGURA_TELA or
        head.y < 0 or
        head.y + LADO > ALTURA_TELA
    ):
        return True

    return False


    


def proc_colisoes_objetos(snake, comida):
    global COMEU
    if snake.head.colliderect(comida):
        print("Comeu!")

        # cresce: adiciona um novo segmento no final
        tail = snake.body[-1]
        novo = pygame.Rect(tail.x, tail.y, LADO, LADO)
        snake.body.append(novo)
        COMEU = True

        # reposiciona comida

def proc_colisao_snake(snake: Snake):
    for rect in snake.body[2:]:
        if snake.head.colliderect(rect):
            return True
    
        
        


if __name__ == "__main__":
    pygame.init()
    tela = pygame.display.set_mode((LARGURA_TELA, ALTURA_TELA))
    pygame.display.set_caption("Snake")
    relogio = pygame.time.Clock()

    snake = Snake(0, 0)
    

    move_delay = FPS // SNAKE_SPEED
    frame_count = 0

    while rodando:
        comida = gerar_comida()
        tela.fill("#5593AE")

        proc_eventos(snake)

        frame_count += 1
        if frame_count >= move_delay:
            snake.move()
            frame_count = 0

        bateu_na_parede = proc_colisoes_paredes(snake)
        proc_colisoes_objetos(snake, comida)

        se_comeu = proc_colisao_snake(snake)

        if se_comeu:
            
            snake = Snake(0, 0)

        if bateu_na_parede:
            snake = Snake(0, 0)
        

        snake.draw(tela)
        pygame.draw.ellipse(tela, "#5AD421", comida)

        pygame.display.flip()
        relogio.tick(FPS)