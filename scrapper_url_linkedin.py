import pandas as pd
import requests
import time
import os
from tqdm import tqdm
from dotenv import load_dotenv

# --- CONFIGURATION & SÉCURITÉ ---
load_dotenv() 
API_KEY = os.getenv("SERPAPI_API_KEY")

if not API_KEY:
    print("❌ ERREUR : La clé API n'a pas été trouvée dans le fichier .env.")
    print("Vérifie que ton fichier s'appelle exactement '.env' et qu'il est à la racine.")
    exit()
INPUT_FILE = os.getenv("INPUT_FILE_PATH", "investissements_a_impact.xlsx")

def get_linkedin_url(first_name, last_name):
    """Recherche Google ciblée sur le profil LinkedIn uniquement par nom/prénom."""
    search_query = f'site:linkedin.com/in "{first_name} {last_name}"'
    params = {
        "engine": "google",
        "q": search_query,
        "api_key": API_KEY,
        "num": 1
    }
    try:
        response = requests.get("https://serpapi.com/search", params=params, timeout=15)
        response.raise_for_status()
        data = response.json()
        
        if "organic_results" in data and len(data["organic_results"]) > 0:
            return data["organic_results"][0]["link"]
    except Exception as e:
        print(f"\n[!] Erreur pour {first_name} {last_name}: {e}")
    return None

# --- EXÉCUTION ---
if not os.path.exists(INPUT_FILE):
    print(f"Erreur : {INPUT_FILE} introuvable.")
else:
    df = pd.read_excel(INPUT_FILE)
    
    column_name = "URL Linkedin"
    if column_name not in df.columns:
        df[column_name] = None

    print(f"🚀 Lancement de l'enrichissement pour {len(df)} contacts...")

    for index, row in tqdm(df.iterrows(), total=len(df)):
        if pd.isna(row[column_name]) or str(row[column_name]).strip() == "":
            prenom = str(row['Prénom']).strip()
            nom = str(row['Nom']).strip()
            
            if nom and prenom and nom.lower() != "nan" and prenom.lower() != "nan":
                url = get_linkedin_url(prenom, nom)
                if url:
                    df.at[index, column_name] = url
                
                if index % 5 == 0:
                    df.to_excel(INPUT_FILE, index=False)
                
                time.sleep(0.5)

    df.to_excel(INPUT_FILE, index=False)
    print(f"\n✅ Terminé ! Le fichier enrichi est ici : {INPUT_FILE}")