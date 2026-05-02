import cairo
import numpy as np
from PIL import Image
import math

"""
Relatório de Aula Prática: Computação Gráfica e Processamento de Imagens
Atividade: Representações da Imagem (Vetorial e Matricial)
Autor: Gyliardson Keitison dos Santos Gonçalves de Lima
Curso: Ciência da Computação - UNOPAR
"""

def criaImagemVetorial():
    """
    Gera uma imagem vetorial em formato SVG utilizando primitivas geométricas.
    Retorna a superfície Cairo contendo os elementos desenhados.
    """
    canvas_size = 201
    surface = cairo.SVGSurface("cgpi1.svg", canvas_size, canvas_size)
    context = cairo.Context(surface)
    
    # Normalização de coordenadas para escala 0.0 - 1.0
    context.scale(canvas_size, canvas_size)

    # Segmento de reta: Preto (0.2, 0.3) -> (0.8, 0.7)
    context.set_source_rgb(0.0, 0.0, 0.0)
    context.set_line_width(0.01)
    context.move_to(0.2, 0.3)
    context.line_to(0.8, 0.7)
    context.stroke()

    # Segmento de reta: Cinza Escuro (0.8, 0.3) -> (0.2, 0.7)
    context.set_source_rgb(0.3, 0.3, 0.3)
    context.move_to(0.8, 0.3)
    context.line_to(0.2, 0.7)
    context.stroke()

    # Círculo: Cinza Claro (0.5, 0.5), Raio 0.3
    context.set_source_rgb(0.9, 0.9, 0.9)
    context.arc(0.5, 0.5, 0.3, 0, 2 * math.pi)
    context.stroke()

    surface.finish()
    return surface

def passo1():
    """
    Executa a primeira etapa do roteiro: criação e exportação da imagem vetorial.
    """
    print("Executando Passo 1: Geração Vetorial...")
    criaImagemVetorial()
    
    # Exportação para formato matricial (PNG) para visualização
    canvas_size = 201
    img_surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, canvas_size, canvas_size)
    ctx = cairo.Context(img_surface)
    ctx.scale(canvas_size, canvas_size)
    
    # Re-renderização dos elementos para a superfície de imagem
    ctx.set_source_rgb(0.0, 0.0, 0.0)
    ctx.set_line_width(0.01)
    ctx.move_to(0.2, 0.3)
    ctx.line_to(0.8, 0.7)
    ctx.stroke()

    ctx.set_source_rgb(0.3, 0.3, 0.3)
    ctx.move_to(0.8, 0.3)
    ctx.line_to(0.2, 0.7)
    ctx.stroke()

    ctx.set_source_rgb(0.9, 0.9, 0.9)
    ctx.arc(0.5, 0.5, 0.3, 0, 2 * math.pi)
    ctx.stroke()

    img_surface.write_to_png("cgpi1.png")

def desenhaCirculo(f, c, r, g):
    """
    Implementação do Algoritmo de Ponto Médio para desenho de círculos.
    f: numpy array (matriz de pixels)
    c: tupla (xc, yc) representando o centro
    r: raio em pixels
    g: nível de intensidade de cinza (0-255)
    """
    xc, yc = c
    x, y = 0, r
    d = 1 - r
    
    def plot_symmetry_points(xc, yc, x, y, g):
        points = [
            (xc+x, yc+y), (xc-x, yc+y), (xc+x, yc-y), (xc-x, yc-y),
            (xc+y, yc+x), (xc-y, yc+x), (xc+y, yc-x), (xc-y, yc-x)
        ]
        for px, py in points:
            if 0 <= px < f.shape[1] and 0 <= py < f.shape[0]:
                f[py, px] = g

    plot_symmetry_points(xc, yc, x, y, g)
    while x < y:
        if d < 0:
            d += 2 * x + 3
        else:
            d += 2 * (x - y) + 5
            y -= 1
        x += 1
        plot_symmetry_points(xc, yc, x, y, g)

def passo2():
    """
    Executa a segunda etapa: desenho de um círculo matricial.
    """
    print("Executando Passo 2: Círculo Matricial...")
    f = np.full((201, 201), 255, dtype=np.uint8)
    desenhaCirculo(f, (100, 100), 60, 230)
    Image.fromarray(f).save("passo2.png")

def desenhaReta(f, p, q, g):
    """
    Implementação do Algoritmo de Bresenham para desenho de segmentos de reta.
    f: numpy array (matriz de pixels)
    p, q: tuplas (x, y) representando os pontos inicial e final
    g: nível de intensidade de cinza (0-255)
    """
    x1, y1 = p
    x2, y2 = q
    dx, dy = abs(x2 - x1), abs(y2 - y1)
    sx, sy = (1 if x1 < x2 else -1), (1 if y1 < y2 else -1)
    err = dx - dy
    
    while True:
        if 0 <= x1 < f.shape[1] and 0 <= y1 < f.shape[0]:
            f[y1, x1] = g
        if x1 == x2 and y1 == y2:
            break
        e2 = 2 * err
        if e2 > -dy:
            err -= dy
            x1 += sx
        if e2 < dx:
            err += dx
            y1 += sy

def passo3():
    """
    Executa a terceira etapa: conversão de representação vetorial para matricial.
    """
    print("Executando Passo 3: Conversão Vetor-Matriz...")
    f = np.full((201, 201), 255, dtype=np.uint8)
    
    # Conversão de coordenadas normalizadas para discretas
    p1 = (round(0.2 * 201), round(0.3 * 201))
    q1 = (round(0.8 * 201), round(0.7 * 201))
    desenhaReta(f, p1, q1, 0)
    
    p2 = (round(0.8 * 201), round(0.3 * 201))
    q2 = (round(0.2 * 201), round(0.7 * 201))
    desenhaReta(f, p2, q2, 77)
    
    c_mid = (round(0.5 * 201), round(0.5 * 201))
    r_val = round(0.3 * 201)
    desenhaCirculo(f, c_mid, r_val, 230)
    
    Image.fromarray(f).save("passo3.png")

if __name__ == "__main__":
    passo1()
    passo2()
    passo3()
    print("Atividades concluídas.")
