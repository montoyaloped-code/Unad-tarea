import pygame
import sys
import time

pygame.init()

# Configuración
ANCHO, ALTO = 800, 600
PANTALLA = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption("Laberinto - Tienda UNAD")

# Colores
NEGRO = (0, 0, 0)
AZUL = (0, 100, 200)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
BLANCO = (255, 255, 255)

CELDA = 40

# Laberinto (1 = pared, 0 = camino)
laberinto = [
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1],
    [1,0,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,1,1,0,1,0,1,1,1,1,1,0,1,0,1,1,1,0,1],
    [1,0,1,0,0,0,0,0,0,0,0,1,0,0,0,0,0,1,0,1],
    [1,0,1,0,1,1,1,1,1,1,0,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,1,0,0,0,0,1,0,0,0,0,0,1,0,0,0,1],
    [1,1,1,0,1,0,1,1,0,1,1,1,1,1,0,1,1,1,0,1],
    [1,0,0,0,0,0,1,0,0,0,0,0,0,1,0,0,0,0,0,1],
    [1,0,1,1,1,0,1,0,1,1,1,1,0,1,1,1,1,1,0,1],
    [1,0,0,0,1,0,0,0,1,0,0,0,0,0,0,0,0,1,0,1],
    [1,1,1,0,1,1,1,0,1,0,1,1,1,1,1,1,0,1,0,1],
    [1,0,0,0,0,0,1,0,0,0,1,0,0,0,0,1,0,0,0,1],
    [1,0,1,1,1,0,1,1,1,0,1,0,1,1,0,1,1,1,1,1],
    [1,0,0,0,1,0,0,0,0,0,0,0,1,0,0,0,0,0,0,1],
    [1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1,1]
]

entrada = (1, 1)
salida = (18, 13)

jugador_x = entrada[0] * CELDA + CELDA // 2
jugador_y = entrada[1] * CELDA + CELDA // 2
velocidad = 5

reloj = pygame.time.Clock()
fuente = pygame.font.SysFont("Arial", 24)
fuente_grande = pygame.font.SysFont("Arial", 48)

inicio_tiempo = None
juego_terminado = False
tiempo_final = 0

def dibujar_laberinto():
    for y, fila in enumerate(laberinto):
        for x, celda in enumerate(fila):
            if celda == 1:
                pygame.draw.rect(PANTALLA, AZUL, (x*CELDA, y*CELDA, CELDA, CELDA))

def hay_colision(x, y):
    rect_jugador = pygame.Rect(x-15, y-15, 30, 30)
    for y_map in range(len(laberinto)):
        for x_map in range(len(laberinto[0])):
            if laberinto[y_map][x_map] == 1:
                rect_pared = pygame.Rect(x_map*CELDA, y_map*CELDA, CELDA, CELDA)
                if rect_jugador.colliderect(rect_pared):
                    return True
    return False

def jugar_laberinto():
    global jugador_x, jugador_y, inicio_tiempo, juego_terminado, tiempo_final

    jugador_x = entrada[0] * CELDA + CELDA // 2
    jugador_y = entrada[1] * CELDA + CELDA // 2
    inicio_tiempo = None
    juego_terminado = False

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return

        if not juego_terminado:
            teclas = pygame.key.get_pressed()
            nuevo_x, nuevo_y = jugador_x, jugador_y

            if teclas[pygame.K_LEFT] or teclas[pygame.K_a]:  nuevo_x -= velocidad
            if teclas[pygame.K_RIGHT] or teclas[pygame.K_d]: nuevo_x += velocidad
            if teclas[pygame.K_UP] or teclas[pygame.K_w]:    nuevo_y -= velocidad
            if teclas[pygame.K_DOWN] or teclas[pygame.K_s]:  nuevo_y += velocidad

            if (nuevo_x != jugador_x or nuevo_y != jugador_y) and inicio_tiempo is None:
                inicio_tiempo = time.time()

            if not hay_colision(nuevo_x, nuevo_y):
                jugador_x, jugador_y = nuevo_x, nuevo_y

            # Llegada a la salida
            if abs(jugador_x - (salida[0]*CELDA + CELDA//2)) < 20 and abs(jugador_y - (salida[1]*CELDA + CELDA//2)) < 20:
                juego_terminado = True
                tiempo_final = int(time.time() - inicio_tiempo)

        # Dibujar
        PANTALLA.fill(NEGRO)
        dibujar_laberinto()

        pygame.draw.circle(PANTALLA, VERDE, (int(jugador_x), int(jugador_y)), 15)
        pygame.draw.rect(PANTALLA, (0, 200, 0), (entrada[0]*CELDA+8, entrada[1]*CELDA+8, CELDA-16, CELDA-16))
        pygame.draw.rect(PANTALLA, ROJO, (salida[0]*CELDA+8, salida[1]*CELDA+8, CELDA-16, CELDA-16))

        if inicio_tiempo and not juego_terminado:
            tiempo = int(time.time() - inicio_tiempo)
            texto = fuente.render(f"Tiempo: {tiempo} s", True, BLANCO)
            PANTALLA.blit(texto, (10, 10))

        if juego_terminado:
            msg = fuente_grande.render(f"¡GANASTE!", True, VERDE)
            msg2 = fuente.render(f"Tiempo: {tiempo_final} segundos", True, BLANCO)
            PANTALLA.blit(msg, (ANCHO//2 - msg.get_width()//2, ALTO//2 - 60))
            PANTALLA.blit(msg2, (ANCHO//2 - msg2.get_width()//2, ALTO//2 + 10))
            texto = fuente.render("Presiona ESC para volver al menú", True, BLANCO)
            PANTALLA.blit(texto, (ANCHO//2 - texto.get_width()//2, ALTO - 50))

        pygame.display.flip()
        reloj.tick(60)

        if juego_terminado and pygame.key.get_pressed()[pygame.K_ESCAPE]:
            break

if __name__ == "__main__":
    jugar_laberinto()