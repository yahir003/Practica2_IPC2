from graphviz import Digraph
from PIL import Image, ImageTk

def graficar_cola(cola, label_imagen=None, ancho=400, alto=150):
    dot = Digraph(comment="Cola de Turnos")
    dot.attr(rankdir="LR")
    actual = cola.frente
    i = 0
    while actual:
        dot.node(str(i), f"{actual.nombre}\n{actual.especialidad}\n{actual.tiempo} min")
        if actual.siguiente:
            dot.edge(str(i), str(i+1))
        actual = actual.siguiente
        i += 1
    dot.render("cola", format="png", cleanup=True)

    if label_imagen is not None:
        img = Image.open("cola.png")
        img = img.resize((ancho, alto))
        img_tk = ImageTk.PhotoImage(img)
        label_imagen.config(image=img_tk)
        label_imagen.image = img_tk
