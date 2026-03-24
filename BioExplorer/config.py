# config.py - Configuración de APIs para BioExplorer

# === CONFIGURACIÓN DE APIs ===

# NCBI (ya lo tienes configurado)
NCBI_EMAIL = "predolopo1423@gmail.com"

# IUCN Red List API (COLOCA TU TOKEN AQUÍ)
# Reemplaza "TU_TOKEN_AQUI" con el token que recibiste por email
IUCN_API_TOKEN = "TU_TOKEN_AQUI"  

# === URLs DE LAS APIs (NO CAMBIAR) ===
ENSEMBL_BASE_URL = "https://rest.ensembl.org"
GBIF_BASE_URL = "https://api.gbif.org/v1"
IUCN_BASE_URL = "https://apiv3.iucnredlist.org/api/v3"

# === CONFIGURACIONES ===
REQUEST_TIMEOUT = 10  # segundos
MAX_RETRIES = 3
DELAY_BETWEEN_REQUESTS = 0.5  # segundos

# === VALIDACIÓN ===
def validate_config():
    """Valida que las APIs estén configuradas correctamente"""
    issues = []
    
    if IUCN_API_TOKEN == "BG6Kxhu4ou5th6xdgkUC9ksdj9JYbqiUcMGY":
        issues.append("⚠️  IUCN API Token no configurado - Reemplaza TU_TOKEN_AQUI con tu token real")
    
    if issues:
        print("🔧 Configuración de APIs:")
        for issue in issues:
            print(f"   {issue}")
        print("\n💡 Coloca tu token IUCN en la línea que dice IUCN_API_TOKEN")
    else:
        print("✅ API IUCN configurada correctamente!")
    
    return len(issues) == 0

if __name__ == "__main__":
    validate_config()