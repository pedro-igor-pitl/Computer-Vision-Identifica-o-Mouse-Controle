import cv2 as cv
from matplotlib import pyplot as plt
import numpy as np

def gerar_histograma(imagem):
    hist_h = cv.calcHist([imagem], [0], None, [180], [0, 180])
    hist_s = cv.calcHist([imagem], [1], None, [255], [0, 255])
    hist_v = cv.calcHist([imagem], [2], None, [255], [0, 255])

    plt.subplot(3, 1, 1)
    plt.plot(hist_h, color='blue')
    plt.xlabel('Matriz (Hue)')
    plt.ylabel('Frequência')
    plt.xticks(np.arange(0, 180, step=5))

    plt.subplot(3, 1, 2)
    plt.plot(hist_s, color='green')
    plt.xlabel('Saturação')
    plt.ylabel('Frequência')
    plt.xticks(np.arange(0, 255, step=10))

    plt.subplot(3, 1, 3)
    plt.plot(hist_v, color='red')
    plt.xlabel('Value')
    plt.ylabel('Frequência')
    plt.xticks(np.arange(0, 255, step=10))

    plt.show()


if __name__ == "__main__":
    imagem_mouse = cv.imread("imagem_mouse.png")
    imagem_controle = cv.imread("imagem_controle.png")

    hsv_imagem_mouse = cv.cvtColor(imagem_mouse, cv.COLOR_BGR2HSV)
    hsv_imagem_controle = cv.cvtColor(imagem_controle, cv.COLOR_BGR2HSV)

    gerar_histograma(hsv_imagem_mouse)
    gerar_histograma(hsv_imagem_controle)

    mouse_lower = (103, 80, 1)
    mouse_upper = (120, 240, 200)

    controle_lower = (1, 70, 180)
    controle_upper = (18, 110, 255)

    mask_imagem_mouse = cv.inRange(hsv_imagem_mouse, mouse_lower, mouse_upper)
    mask_imagem_controle = cv.inRange(hsv_imagem_controle, controle_lower, controle_upper)

    cv.imshow("Result", mask_imagem_mouse)
    cv.imshow("Result", mask_imagem_controle)

    imagem_mouse_controle = cv.imread("imagem_mouse_controle.jpeg")

    hsv_imagem_mouse_controle = cv.cvtColor(imagem_mouse_controle, cv.COLOR_BGR2HSV)

    
    mask_mouse = cv.inRange(hsv_imagem_mouse_controle, mouse_lower, mouse_upper)
    mask_controle = cv.inRange(hsv_imagem_mouse_controle, controle_lower, controle_upper)
    
    saida = imagem_mouse_controle.copy()

    contours_mouse, _ = cv.findContours(mask_mouse, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    for cnt in contours_mouse:
        if cv.contourArea(cnt) > 500:
            x, y, w, h = cv.boundingRect(cnt)
            cv.rectangle(saida, (x, y), (x+w, y+h), (255, 0, 0), 2)

    contours_controle, _ = cv.findContours(mask_controle, cv.RETR_EXTERNAL, cv.CHAIN_APPROX_SIMPLE)
    for cnt in contours_controle:
        if cv.contourArea(cnt) > 500:
            x, y, w, h = cv.boundingRect(cnt)
            cv.rectangle(saida, (x, y), (x+w, y+h), (0, 255, 0), 2)

    cv.imshow("Deteccao", saida)
    cv.waitKey(0)
    cv.destroyAllWindows()

    cv.waitKey(0)
    cv.destroyAllWindows()

    print()