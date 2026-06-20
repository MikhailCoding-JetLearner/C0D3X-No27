import pygame
pygame.init()
screen = pygame.display.set_mode((1000, 600))
screen.fill('Black')
pygame.display.update()

print('--- CONFORMATORY PRINT WITHIN TERMINAL: IF PRINTED THEN SELECTED PIECE OF CODE IS WORKING ---')

class circles:
    def ___init___(self):
        self.radius = 5
        self.xcoords = 10 + self.radius
        self.ycoords = 10 + self.radius
    
    def draw(self):
        pygame.draw.circle(screen, 'white', (self.xcoords, self.ycoords), self.radius)

circle = circles()

while 1 == 1:
    circle.draw()
    for i in pygame.event.get():
        if i.type == pygame.QUIT:
            pygame.quit()
