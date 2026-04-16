import streamlit as st
import pandas as pd
import requests

st.set_page_config(page_title="Carte des sites", layout="wide")

st.title("🗺️ Carte des sites")

# Data: Name, Address (hidden), postal code extracted
data = [
    ("Andenne", 5300),
    ("Anderlues", 6150),
    ("Arsimont, Sambreville", 5060),
    ("Bastogne 1", 6600),
    ("Bastogne 2", 6600),
    ("Beuzet, Gembloux", 5030),
    ("Biesme, Mettet", 5640),
    ("Binche", 7133),
    ("Bohan, Vresse-s/Semois", 5500),
    ("Braine Le Comte", 7090),
    ("Bullingen", 4760),
    ("Ath", 7800),
    ("Châtelet", 6200),
    ("Dhuy, Eghezée", 5310),
    ("Diest", 3290),
    ("Dour", 7370),
    ("Enghien", 7850),
    ("Erpent, Namur", 5101),
    ("Fleurus", 6220),
    ("Geel 1", 2440),
    ("Geel 2", 2440),
    ("Gembloux", 5030),
    ("Ghlin/Mons", 7011),
    ("Ham", 3945),
    ("Herk de Stad", 3540),
    ("Herve", 4651),
    ("Marchin, Huy", 4500),
    ("Jambes, Namur", 5100),
    ("Jodoigne", 1370),
    ("Leval trazegnies, Binche", 7134),
    ("Libramont-Chevigny", 6800),
    ("Lustin, Profondville", 5170),
    ("Marchin", 4570),
    ("Meix devant Virton", 6769),
    ("Meux, La Bruyère", 5081),
    ("Moignelée, Sambreville", 5060),
    ("Mol", 2400),
    ("Perwez", 1360),
    ("Mons", 7011),
    ("Saint Vith", 4784),
    ("Sart, Lierneux", 4990),
    ("Sauvennière, Gembloux", 5030),
    ("Sclayn, Andenne", 5300),
    ("Stavelot", 4970),
    ("Tamines, Sambreville", 5060),
    ("Tarcienne, Walcourt", 5651),
    ("Temploux, Namur", 5020),
    ("Tessenderlo 1", 3980),
    ("Tessenderlo 2", 3980),
    ("Thimister Clermont", 4890),
    ("Tienen", 3300),
    ("Tongrinne, Sombreffe", 5140),
    ("Velaine-sur-sambre, Sambreville", 5060),
    ("Walcourt, Court-Saint-Etienne", 1490),
    ("Walhain", 1457),
    ("Wavre", 1300),
    ("Xhoris, Ferrières", 4190),
]

@st.cache_data(show_spinner=False)
def geocode_single(pc):
    url = f"https://nominatim.openstreetmap.org/search?postalcode={pc}&country=BE&format=json&limit=1"
    resp = requests.get(url, headers={"User-Agent": "streamlit-map-app"}, timeout=5)
    results = resp.json()
    if results:
        return (float(results[0]["lat"]), float(results[0]["lon"]))
    return None

postal_codes = [row[1] for row in data]
unique_pcs = list(set(postal_codes))

coords = {}
progress = st.progress(0, text="Géocodage en cours...")

for i, pc in enumerate(unique_pcs):
    try:
        result = geocode_single(pc)
        if result:
            coords[pc] = result
    except Exception:
        pass
    progress.progress((i + 1) / len(unique_pcs), text=f"Géocodage en cours... {i + 1}/{len(unique_pcs)}")

progress.empty()

rows = []
for name, pc in data:
    if pc in coords:
        lat, lon = coords[pc]
        rows.append({"Nom": name, "Code postal": str(pc), "lat": lat, "lon": lon})

df = pd.DataFrame(rows)

if df.empty:
    st.error("Aucune coordonnée disponible.")
else:
    st.map(df, latitude="lat", longitude="lon")
    st.caption(f"{len(df)} sites affichés sur la carte (adresses masquées)")