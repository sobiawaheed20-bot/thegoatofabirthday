import pygame
pygame.init()

WIDTH=500
HEIGHT=500

screen=pygame.display.set_mode((WIDTH,HEIGHT))
screen.fill("grey")
print(pygame.font.get_fonts())
imi1=pygame.image.load("animatoryclass\images\cartooncake.jpg")
imis1=pygame.transform.scale(imi1,(500,400))
imi2=pygame.image.load("animatoryclass\images\cartoon-birthday-gift-waving-illustration-47752716.jpg")
imis2=pygame.transform.scale(imi2,(500,400))
imi3=pygame.image.load("animatoryclass\images\hennessey-venom-f5-revolution-roadster.jpg")
imis3=pygame.transform.scale(imi3,(600,400))

f1=pygame.font.SysFont("vivaldi",61)
text1=f1.render("happy birthday",True,(67,67,67))
f2=pygame.font.SysFont("twcencondensedextra",61)
text2=f2.render("your gift",True,(67,67,67))
f3=pygame.font.SysFont("lucidabright",61)
text3=f2.render("inside",True,(67,67,67))
while True:
    for event in pygame.event.get():
        if event.type ==pygame.QUIT:
            pygame.QUIT()

    screen.blit(imis1,(0,100))
    screen.blit(text1,(100,0))
    pygame.display.update()
    pygame.time.wait(10000)
    screen.fill("grey")

    screen.blit(imis2,(0,100))
    screen.blit(text2,(130,0))
    pygame.display.update()
    screen.fill("grey")
    pygame.time.wait(10000)

    screen.blit(imis3,(0,100))
    screen.blit(text3,(130,0))
    pygame.display.update()
    screen.fill("grey")
    pygame.time.wait(10000)


