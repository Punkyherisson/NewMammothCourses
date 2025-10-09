import os
import glob

# Dossier où sont localisés les fichiers csv
folder = r"C:\Github.com\Punkyherisson\NewMammothCourses"
# Modèle pour trouver tous les fichiers concernés
pattern = os.path.join(folder, "NewMammoth*.csv")

# Liste des fichiers
csv_files = glob.glob(pattern)

# Fichier de sortie
output_path = os.path.join(folder, "AllMammothCourses.csv")

seen_header = False

with open(output_path, "w", encoding="utf-8") as outfile:
    for fname in csv_files:
        with open(fname, "r", encoding="utf-8") as infile:
            lines = infile.readlines()
            # Si le header a déjà été vu, ne pas le remettre 
            if seen_header:
                lines = lines[1:]
            else:
                seen_header = True
            # On écrit dans le fichier final
            outfile.writelines(lines)

print(f"Fichier '{output_path}' créé avec succès en fusionnant {len(csv_files)} fichiers.")
