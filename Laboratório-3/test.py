import numpy as np
import cv2 as cv

img_avatar = cv.imread('foto_avatar.png')

if img_avatar is None:
    print("Erro: Arquivo 'foto_avatar.png' não encontrado.")
else:
    cv.imshow('Montagem Avatar', img_avatar)
    
    k = cv.waitKey(0) & 0xFF
    
    if k == 27:
        cv.destroyAllWindows()
    elif k == ord('s'): 
        cv.imwrite('foto_avatar_copia.png', img_avatar)
        cv.destroyAllWindows()