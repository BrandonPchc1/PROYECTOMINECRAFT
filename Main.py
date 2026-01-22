from ursina import *
from  ursina.prefabs.first_person_controller import FirstPersonController
#Variables
app = Ursina()
player = FirstPersonController(position = (8,10,8)) #Donde se spawnea
window.fullscreen= True
Sky()
boxes = [] #bloques del terreno 
block_list = ['grass', 'wood', 'stone','cobblestone', 'brick','tree'] 
current_block_index = 0 #bloque en mano al iniciar el juego
current_block =block_list[current_block_index]
block_types ={ #Tipos de bloques
    'grass': {'color': color.green,'texture':'textures/grass.png'},
    'wood': {'color': color.white, 'texture': 'textures/wood.png'},
    'stone': {'color': color.gray, 'texture': 'textures/stone.png'},
    'cobblestone': {'color': color.white, 'texture': 'textures/cobblestone.png'},
    'brick': {'color': color.white, 'texture': 'textures/brick.png'},
    'tree': {'color': color.white, 'texture': 'textures/tree.png'}
}
#Construccion de terreno
for n in range (2): #grosor
    if n == 0: #capa 0
        textura = 'textures/grass.png'
        colorV = color.green
    else: #si no es la capa 0
        textura = 'textures/stone.png' 
        colorV = color.gray
    for i in range(16):#z
        for j in range (16): #x
            box = Button(color = colorV,model= 'cube',position = (j,n*-1,i),
            texture = textura,
            parent=scene,
            origin_y = 0.5 
            )
            boxes.append(box)
#Variables de pausa
game_paused = False
pause_menu = None
pause_background = None

#UI pausa
def toggle_pause():
    global game_paused, pause_menu, pause_background, musica_volume #Variables globales
    game_paused = not game_paused 
    if game_paused: #Si el juego se pausa (true) mostrara las siguientes interfaces
        pause_background = Entity(
            model='quad',
            scale=(2, 2),
            color=color.black66,
            parent=camera.ui #en 2D
        )
        pause_menu = Entity(parent=camera.ui)
        Text(
            text="Game Paused",
            position=(-0.255, 0.25),
            scale=3,
            parent=pause_menu
        )
        continue_button = Button(
            text='Continue',
            text_color= color.black,
            color=color.gray,
            scale=(0.2, 0.05),
            position=(0, 0.07),
            parent=pause_menu,
            on_click=continue_game
        )
        exit_button = Button(
            text='Exit Game',
            text_color= color.black,
            color=color.gray,
            scale=(0.2, 0.05),
            position=(0, 0),
            parent=pause_menu,
            on_click=exit_game
        )
        Text(
            text="Volume",
            position=(-0.09, -0.05),
            scale=2,
            parent=pause_menu
        )
        # Botones de volumen
        Button(
            text='0%',
            text_color=color.black,
            color=color.red,
            scale=(0.08, 0.06),
            position=(-0.2, -0.15),
            parent=pause_menu,
        on_click=lambda: set_volume(0.0)
        )
        Button(
            text='25%',
            text_color=color.black,
            color=color.orange,
            scale=(0.08, 0.06),
            position=(-0.1, -0.15),
            parent=pause_menu,
            on_click=lambda: set_volume(0.25)
        )

        Button(
            text='50%',
            text_color=color.black,
            color=color.yellow,
            scale=(0.08, 0.06),
            position=(0, -0.15),
            parent=pause_menu,
            on_click=lambda: set_volume(0.5)
        )

        Button(
            text='75%',
            text_color=color.black,
            color=color.lime,
            scale=(0.08, 0.06),
            position=(0.1, -0.15),
            parent=pause_menu,
            on_click=lambda: set_volume(0.75)
        )
        Button(
        text='100%',
        text_color=color.black,
        color=color.green,
        scale=(0.08, 0.06),
        position=(0.2, -0.15),
        parent=pause_menu,
        on_click=lambda: set_volume(1.0)
        )
        player.enabled = False #Quita la primera persona
        mouse.locked = False #desbloquea el mouse
    else: #Si no esta en pausa se quita 
        if musica_volume > 0: #Esta linea sirve para que si es 0 se repita la cancion, pero si es > 0 reanude
            if not musica.playing:
                musica.play()
            else:
                musica.resume()
        if pause_menu:
            destroy(pause_menu)
        if pause_background:
            destroy(pause_background)
        
        player.enabled = True
        mouse.locked = True
def continue_game():
    global game_paused 
    game_paused = False
    if musica_volume > 0: #Esta linea sirve para que si es 0 se repita la cancion, pero si es > 0 reanude
        if not musica.playing:
            musica.play()
        else:
            musica.resume()
    if pause_menu: 
        destroy(pause_menu)
    if pause_background:
        destroy(pause_background)
    
    player.enabled = True
    mouse.locked = True

def set_volume(volume_level):
    global musica_volume
    musica_volume = volume_level
    
    if volume_level == 0:
        # Si volumen es 0, detener completamente
        musica.stop()
    else:
        # Si volumen > 0, asegurar que esté reproduciéndose
        if not musica.playing:
            musica.play()
        musica.volume = volume_level

def exit_game():
    quit()

selection_ui = Entity( 
    parent=camera.ui,
    model='quad',
    scale=(1, 0.1),
    position=(0,-0.4),
    color=color.black66
)#background de los bloques
block_buttons = []
#i indica la posicion x del bloque (se resta con 0.4 y se multiplica por 0.2 para dar espaciado)
#block_name busca en el indice de block_types el elemento llamado color y se lo asigna
for i, block_name in enumerate(block_list):
    btn = Button(
        parent=selection_ui,
        model='quad',
        scale=(0.1, 0.8),
        position=(-0.43 + i * 0.17, 0),
        color=block_types[block_name]['color'], 
        on_click=Func(setattr, app, 'current_block_index', i) #hace que el indice del bloque actual cambie a i
    )
    block_buttons.append(btn) #agrega el boton al array
def get_current_block():
    return block_list[current_block_index] #Dice que bloque tenemos seleccionados

#direccion tendra el valor predeterminado 1 
#el indice del bloque actual se obtiene de sumar el primer bloque que tengamos por defecto (0)
#y para asegurar estar entre los valores de la lista, se aplica modulo con la longitud de la lista
#Por ejemplo, si estamos en el indice 0 se suma con 1 y 1%5 = 1 por lo que se mueve al siguiente

def change_block(direction=1):
    global current_block_index, current_block #Variables a modificar
    current_block_index = (current_block_index + direction) % len(block_list)
    current_block = block_list[current_block_index]
#controles
def input(key):
    global current_block 
    if game_paused: # Si el juego esta en pausa no hara nada de lo que sigue
        return
    if key == 'scroll up':
        change_block(1)
    elif key == 'scroll down':
        change_block(-1)
    elif key == 'q':
        change_block(-1)
    elif key == 'e':
        change_block(1)
    if key == '1':
        current_block = 'grass'
    elif key == '2':
        current_block = 'wood'
    elif key == '3':
        current_block = 'stone'
    elif key == '4':
        current_block = 'cobblestone'
    elif key == '5':
        current_block = 'brick'
    elif key == '6':
        current_block = 'tree'
    for box in boxes:
        if box.hovered: #si el mouse esta sobre el bloque
            if key == 'right mouse down': #si se hace click derecho
                bloquePoner = Audio('sonido_bloques/bloquePiedra.mp3', loop=False, autoplay=False, volume=1)
                bloquePoner.play()
                block_data = block_types[current_block] #agregara el bloque del bloque que se tenga
                new = Button( 
                    color=block_data['color'],
                    model='cube',
                    position=box.position + mouse.normal,
                    texture=block_data['texture'],
                    parent=scene,
                    origin_y=0.5
                )
                boxes.append(new)
            if key == 'left mouse down': #si se hace click izquierdo
                bloqueQuitar = Audio('sonido_bloques/quitarBloque.mp3', loop=False, autoplay=False, volume=1)
                bloqueQuitar.play()
                boxes.remove(box)
                destroy(box)
    if key == 'escape': #si se preciona esc
        toggle_pause()
        return
#codigo que se ejecutara en cada frame
def update(): 
    if not game_paused: #mientras el juego no este pausado se hara lo siguiente
        if player.y < -20: #si el jugador se cae
            player.position = (8,10,8)
        if selection_ui and not selection_ui.visible:
            selection_ui.visible = True
        for i, btn in enumerate(block_buttons):
            btn.texture = block_types[block_list[i]]['texture'] #Mostrara la textura del cubo
            if i == current_block_index: #si tenemos seleccionado el cubo se agranda
                btn.scale = (0.11, 0.85)
            else: #si no se vera normal
                btn.scale = (0.1, 0.8)
    else: #si esta en pausa
        if selection_ui and selection_ui.visible:#los bloques se dejan de mostrar
            selection_ui.visible = False
            
# Por esta versión mejorada:
musica_volume = 1.0  # Variable global para el volumen
musica = Audio('musica/Sweden - C418.mp3', loop=True, autoplay=True, volume=musica_volume)

app.run()