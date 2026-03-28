import os
import shutil
import argparse
import subprocess
import xarray as xr
from netCDF4 import Dataset

class MarineDataValidator:
    def __init__(self, directory, error_dir="corrupted_files"):
        self.directory = os.path.abspath(directory)
        self.error_dir = os.path.join(self.directory, error_dir)

    def check_file(self, file_path):
        """Vérifie l'intégrité technique d'un fichier."""
        errors = []
        try:
            with Dataset(file_path, 'r'): pass
        except Exception as e:
            return False, [f"Structure HDF5 corrompue : {e}"]

        try:
            # On ouvre en 'lazy loading' pour ne pas charger tout le fichier en RAM
            with xr.open_dataset(file_path) as ds:
                if not ds.attrs: 
                    errors.append("Métadonnées (headers) vides")
                if len(ds.data_vars) == 0:
                    errors.append("Aucune variable de données détectée")
                
                # Test de lecture rapide sur la première variable
                var_name = list(ds.data_vars)[0]
                _ = ds[var_name].isel(time=0).values
        except Exception as e:
            errors.append(f"Erreur de lecture Xarray/NetCDF : {e}")

        return (len(errors) == 0), errors

    def _trigger_redownload(self, filename):
        """Logique de re-téléchargement (à adapter selon votre usage)"""
        print(f"🔄 Tentative de récupération : {filename}")
        # Note: Cette partie dépend de comment vous avez structuré vos appels API
        # Ici un exemple générique avec la CLI officielle
        cmd = ["copernicusmarine", "subset", "--name", filename, "--force-download"]
        try:
            subprocess.run(cmd, check=True)
        except Exception as e:
            print(f"⚠️ Échec du re-téléchargement : {e}")

    def process(self, redownload=False):
        """Lance le scan et le traitement."""
        if not os.path.exists(self.error_dir):
            os.makedirs(self.error_dir)

        files = [f for f in os.listdir(self.directory) if f.endswith(('.nc', '.hdf5'))]
        print(f"🔍 Analyse de {len(files)} fichiers dans {self.directory}...")

        for file in files:
            path = os.path.join(self.directory, file)
            is_valid, issues = self.check_file(path)

            if not is_valid:
                print(f"❌ Corrompu : {file} ({', '.join(issues)})")
                dest = os.path.join(self.error_dir, file)
                shutil.move(path, dest)
                
                if redownload:
                    self._trigger_redownload(file)
            else:
                print(f"✅ OK : {file}")

def main():
    """Point d'entrée pour la ligne de commande."""
    parser = argparse.ArgumentParser(description="Validateur d'intégrité pour Copernicus Marine Service.")
    parser.add_argument("dir", help="Dossier contenant les fichiers .nc ou .hdf5")
    parser.add_argument("--fix", action="store_true", help="Tente de re-télécharger les fichiers corrompus")
    
    args = parser.parse_args()

    if not os.path.isdir(args.dir):
        print(f"Erreur : Le dossier '{args.dir}' n'existe pas.")
        return

    validator = MarineDataValidator(args.dir)
    validator.process(redownload=args.fix)

if __name__ == "__main__":
    main()
