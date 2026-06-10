import pygame

class Objet:

    def __init__(self, image_fichier, position, taille=(50, 50)):
        self.image = pygame.image.load(image_fichier)
        self.image = pygame.transform.smoothscale(self.image, taille)
        self.rect = self.image.get_rect()
        self.rect.topleft = position

    def affiche(self, fenetre):
        fenetre.blit(self.image, self.rect)