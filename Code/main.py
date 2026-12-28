#APTDecode
#
# Ce programme est conçu pour décoder les signaux APT (Automatic Picture Transmission) émis par les satellites météorologiques NOAA. 
# Il prend en entrée un fichier audio contenant le signal APT et produit une image correspondante.

import wave
import numpy as np # Traitement numérique du signal
import matplotlib.pyplot as plt

# Etape 1 : Lecture du fichier audio
path = './Data/signaux/06_nuages'
sig = wave.open(path+'.wav','rb')
frame_rate = sig.getframerate()
print("Nombre de canaux audio : ", sig.getnchannels())
print("Fréquence d'échantillonnage : ", sig.getframerate())
print("Nombre d'échantillons : ", sig.getnframes())
print("Taille (en octets) d'un échantillons ", sig.getsampwidth())

sig_tab = np.frombuffer(sig.readframes(sig.getnframes()), dtype=np.int16).astype(float) # tab des échantillons en float

# Etape 2 : Démodulation du signal APT
abs_sig_tab = np.abs(sig_tab) # Valeur absolue du signal APT
voisin = 5
weight = np.ones(voisin)/voisin
demodulated_signal = np.convolve(abs_sig_tab, weight, mode='same') 

# Etape 3 : Traitement numérique du signal 
#   On sait que chaque ligne de l'image apt est composée de 2080 pixels
#   Le satellite envoie une ligne toutes les 0.5 seconde, soit 2 lignes par seconde, ou 4160 pixels par seconde.
#   Ici la freq d'échantillonnage est à 11025 Hz, c'est à dire que pour 1 seconde on à 11025 échantillons. 
#   Donc on sait qu'un pixel est représenté par 11025/4160 = 2.65 échantillons.

pixel_size = frame_rate / 4160  # durée d'un pixel en échantillons
nb_pixels = len(demodulated_signal) / pixel_size # combien de pixel on a dans notre signal

pixels_indices = np.arange(nb_pixels) # on crée un tableau allant de 0 à notre nombre de pixel
pixels_positions= pixels_indices * pixel_size # 0; 2,65; 5,30 etc.

cases = pixels_positions.astype(int) # la case 2,65 n'existe pas dans un tableau, donc on prends l'entier inférieur
pixels_tab=demodulated_signal[cases]


# Etape 4 : on coupe le ruban tous les 2080 pixels et on empile les lignes
    # On retire les lignes incomplètes
nb_lignes = len(pixels_tab) // 2080 
pixels_tab = pixels_tab[:nb_lignes * 2080] 

image = pixels_tab.reshape(nb_lignes, 2080) # reshape crée à partir d'une grande ligne, un decoupage de ligne d'une taille spécifiée

# Etape 5 : affichage
bas, haut = np.percentile(image, [1, 99]) # on ignore les valeurs extrêmes
plt.imsave(path+'.png', image, cmap="gray", vmin=bas, vmax=haut)
plt.imshow(image, cmap="gray", vmin=bas, vmax=haut)
plt.show()


