# APTDecode - 28 dec 2026 - 18nelli.fr
#
# Ce programme est conçu pour décoder les signaux APT (Automatic Picture Transmission) émis par les satellites météorologiques NOAA. 
# Il prend en entrée un fichier audio contenant le signal APT et produit une image correspondante.

import wave
import numpy as np # Traitement numérique du signal
import matplotlib.pyplot as plt

# Etape 1 : Lecture du fichier audio
path = './Data/signaux/01_argentine'
sig = wave.open(path+'.wav','rb')
frame_rate = sig.getframerate()
print("Nombre de canaux audio : ", sig.getnchannels())
print("Fréquence d'échantillonnage : ", sig.getframerate())
print("Nombre d'échantillons : ", sig.getnframes())
print("Taille (en octets) d'un échantillons ", sig.getsampwidth())

sig_tab = np.frombuffer(sig.readframes(sig.getnframes()), dtype=np.int16).astype(float) # tab des échantillons en float

# Etape 2 : Démodulation du signal APT
#   On retire la copie négative de chaque échantillon pour ne conservé que des amplitude
#   Puis pour chaque valeurs d'amplitude, on l'arrondis à la moyenne de ses N voisuns.
abs_sig_tab = np.abs(sig_tab) # Valeur absolue du signal
voisin = 5 # nombre de voisin pour le calcule de la moyenne glissante de chaque pixel (en gros le filtre)
weight = np.ones(voisin)/voisin
demodulated_signal = np.convolve(abs_sig_tab, weight, mode='same') 

# Etape 3 : Traitement numérique du signal 
#   On sait que chaque ligne de l'image apt est composée de 2080 pixels
#   Le satellite envoie une ligne toutes les 0.5 seconde, soit 2 lignes par seconde, ou 4160 pixels par seconde.
#   Ici la freq d'échantillonnage est à 11025 Hz, c'est à dire que pour 1 seconde on a 11025 échantillons. 
#   Donc on sait qu'un pixel est représenté par 11025/4160 = 2.65 échantillons.

pixel_size = frame_rate / 4160  # durée d'un pixel en échantillons (2.65)
nb_pixels = len(demodulated_signal) / pixel_size # combien de pixel on a dans notre signal

pixels_indices = np.arange(nb_pixels) # on crée un tableau allant de 0 à notre nombre de pixels
pixels_positions= pixels_indices * pixel_size # 0; 2,65; 5,30 etc.
cases = pixels_positions.astype(int) # la case 2,65 n'existe pas dans un tableau, donc on prends l'entier inférieur
pixels_tab=demodulated_signal[cases].tolist()

# Etape 4 : On cherche à synchronisé chaque début de ligne au niveau des marqueurs de début de lignes.
#   Chaque début de ligne A commence pas la séquence 000011001100110011001100110011000000000
#   On veut donc un masque qui, quand on le multiplie avec une liste de pixel, permet de récupérer la position du sync
#   Pour ce faire, on crée un masque qui reprends le codage de la séquence de sync, mais en remplaçant les 0 par des -1
#   Puis on calcule la somme des multiplication terme à terme entre ce masque et les pixel de l'images.

# Création de notre masque de vérification de sync
sync_mask= [0,0,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,1,1,0,0,0,0,0,0,0,0,0] # séquence de synchro
for i in range(len(sync_mask)): 
    if sync_mask[i]==0:
        sync_mask[i]=-1

# On applique notre masque à la liste de pixels
mask_tab=[]
for i in range(len(pixels_tab)):
    sum=0
    for y in range(len(sync_mask)):
        if i+y < len(pixels_tab)-len(sync_mask):
            sum += sync_mask[y]*pixels_tab[i+y]
    mask_tab.append(sum)

# Pour chaque ligne, on trouve la somme maximum trouvée et on stock la position (= son point de sync) dans un tableau 
# (np.argmax retourne l'indice de la valeurs max)
start_line_tab = []
for i in range(0, len(pixels_tab), 2080):
    start_line_tab.append(int(np.argmax(mask_tab[i:i+2080]))+i)

# Etape 5 : création de l'image et affichage
#   On reconstruit l'image en partant du premier signal de sync
#   Pour chaque ligne, on verifie sa taille pour ignoré les transmission incomplète
image = []
for debut in start_line_tab:
    ligne = pixels_tab[ debut : debut+2080]
    if len(ligne) == 2080 :
        image.append(ligne)
image = np.array(image)

bas, haut = np.percentile(image, [1, 99])
plt.imsave(path+'.png', image, cmap="gray", vmin=bas, vmax=haut)
plt.imshow(image, cmap="gray", vmin=bas, vmax=haut)
plt.show()

