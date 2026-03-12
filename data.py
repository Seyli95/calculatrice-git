import csv
import os


def load_csv (filepath : str ) -> list [ dict]:
   if not os.path.exists(filepath):
      raise FileNotFoundError(f"fichier introuvable : {filepath}")

   with open(filepath, "r", encoding="utf-8") as f:
      reader = csv.DictReader(f)
      data = list(reader)

      if not data :
         raise ValueError("Le fichier CSV est vide")

      return data

def save_csv(filepath: str, data: list[dict]) -> None:
    if not data:
      raise ValueError("Aucune donnee a sauvegarder.")

    fieldnames = data[0].keys()
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)