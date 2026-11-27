import requests
import json
import urllib.parse
from pathlib import Path

API_BASE_URL = "http://localhost:8000"
chemin_script = Path(__file__).resolve()
racine_projet = chemin_script.parents[3]
dossier_cible = racine_projet / "gui" / "public"
OUTPUT_FILE = dossier_cible / "outdoorpressure.json"

QUERY_PAYLOAD = {
    "concepts": ["HumanActivity"], 
    "assetType": "all",
    "limit": 20
}

def generate_data_json():
    print(f"Recherche des assets via {API_BASE_URL}/assets/query...")
    query_resp = requests.post(f"{API_BASE_URL}/assets/query", json=QUERY_PAYLOAD)
    query_resp.raise_for_status()
    query_data = query_resp.json()
    
    initial_assets = query_data.get("data", [])
    print(f"{len(initial_assets)} assets récupérés.")

    all_assets_dict = {}
    mock_neighbor_graphs = {}
    
    # 1. Enregistrer les assets de la requête initiale
    for asset in initial_assets:
        all_assets_dict[asset["id"]] = asset

    # 2. Récupérer le graphe de voisinage pour chaque asset
    for asset in initial_assets:
        asset_id = asset["id"]
        encoded_id = urllib.parse.quote(asset_id)
        
        print(f"Récupération des voisins pour l'asset: {asset_id}")
        graph_resp = requests.get(f"{API_BASE_URL}/graph/neighbors?asset_id={encoded_id}&depth=2")
        
        if graph_resp.status_code == 200:
            graph_data = graph_resp.json()
            neighbor_nodes = graph_data.get("nodes", [])
            edges = graph_data.get("edges", [])
            
            # Ajouter les nouveaux nœuds voisins dans le dictionnaire global
            node_ids = []
            for node in neighbor_nodes:
                all_assets_dict[node["id"]] = node
                node_ids.append(node["id"])
            
            # Construire la structure attendue par fetchNeighborGraphMock
            mock_neighbor_graphs[asset_id] = {
                "nodeIds": node_ids,
                "edges": edges
            }
        else:
            print(f"Erreur ou aucun voisin pour {asset_id} (Code: {graph_resp.status_code})")

    # 3. Assembler le JSON final
    final_mock_structure = {
        "MOCK_ASSETS": initial_assets,
        "ASSET_BY_ID": all_assets_dict,
        "MOCK_NEIGHBOR_GRAPHS": mock_neighbor_graphs
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(final_mock_structure, f, indent=2, ensure_ascii=False)
        
    print(f"Fichier de données '{OUTPUT_FILE}' généré avec succès ! Il contient {len(all_assets_dict)} assets uniques.")

if __name__ == "__main__":
    generate_data_json()