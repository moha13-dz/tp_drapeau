import turtle

def dessiner_rect(t, x, y, w, h, col):
    t.penup(); t.goto(x, y); t.pendown(); t.color(col); t.begin_fill()
    for _ in range(2): t.forward(w); t.right(90); t.forward(h); t.right(90)
    t.end_fill()

def dessiner_etoile(t, x, y, taille, col):
    t.penup(); t.goto(x, y); t.setheading(0); t.pendown(); t.color(col); t.begin_fill()
    t.left(72)
    for _ in range(5): t.forward(taille); t.right(144)
    t.end_fill(); t.setheading(0)

def dessiner_croissant(t, x, y, rayon, col_rouge):
    # Grand rond rouge
    t.penup(); t.goto(x, y - rayon); t.pendown(); t.color(col_rouge); t.begin_fill()
    t.circle(rayon); t.end_fill()
    # Rond blanc pour couper
    t.penup(); t.goto(x + (rayon * 0.3), y - (rayon * 0.8)); t.pendown(); t.color("white"); t.begin_fill()
    t.circle(rayon * 0.8); t.end_fill()

def generer_drapeau(drapeau):
    t = turtle.Turtle(); t.speed(6)
    cols = drapeau['couleurs']
    
    # Dessin des bandes (s'adapte tout seul à 2 ou 3 couleurs)
    if drapeau['type'] == "vertical":
        largeur = 300 / len(cols)
        for i in range(len(cols)):
            dessiner_rect(t, -150 + (i*largeur), 100, largeur, 200, cols[i])
    else:
        hauteur = 200 / len(cols)
        for i in range(len(cols)):
            dessiner_rect(t, -150, 100 - (i*hauteur), 300, hauteur, cols[i])

    # Si c'est l'Algerie, on ajoute les symboles
    if drapeau['pays'] == "Algerie":
        dessiner_croissant(t, 0, 0, 45, "red")
        dessiner_etoile(t, 15, -10, 25, "red")

    t.hideturtle(); turtle.done()