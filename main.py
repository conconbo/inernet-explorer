from ursina import *

app = Ursina()

# Forcer la caméra en 2D (pas de perspective)
camera.orthographic = True
camera.fov = 10

# Variable pour suivre l'état du jeu (la "page" actuelle)
current_scene = 1

# --- ÉLÉMENTS VISUELS ---
# Fond de l'écran
background = Entity(model='quad', texture='white', color=color.black, scale=(16, 9))

# Un texte mystérieux
title_text = Text(text="Il n'y a rien ici.", scale=2, origin=(0, 0), color=color.white)

# Le bouton caché (le joueur doit chercher où cliquer)
secret_button = Button(
    model='quad', 
    color=color.clear, # Invisible !
    scale=(1, 1), 
    position=(3, -2)   # Placé discrètement dans un coin
)

# --- LOGIQUE DES ÉVÉNEMENTS ---
def change_scene():
    global current_scene
    current_scene = 2
    title_text.text = "Tu as trouve le passage.\nRegarde derriere toi."
    title_text.color = color.red
    background.color = color.dark_gray
    secret_button.disable() # Désactive le bouton après le clic

# Associer le clic du bouton caché à la fonction
secret_button.on_click = change_scene


# --- LE TIMER DE L'ENNUI (Événement automatique si on attend)
timer = 0
glitch_triggered = False

def update():
    global timer, glitch_triggered
    # Si le joueur reste sur la scène 1 sans rien faire
    if current_scene == 1 and not glitch_triggered:
        timer += time.dt
        if timer > 8.0: # Au bout de 8 secondes d'inactivité
            trigger_glitch()

def trigger_glitch():
    global glitch_triggered
    glitch_triggered = True
    title_text.text = "ERREUR SYSTÈME"
    title_text.color = color.magenta
    # Crée un flash ou un élément dérangeant
    flash = Entity(model='quad', texture='white', color=color.red, scale=(16, 9))
    destroy(flash, delay=0.2) # Alerte flash rapide

app.run()