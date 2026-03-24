# config.py - Configuración de APIs para BioExplorer

# === CONFIGURACIÓN DE APIs ===

# NCBI (ya lo tienes configurado)
NCBI_EMAIL = "predolopo1423@gmail.com"

# IUCN Red List API (NECESITAS REGISTRARTE)
# 1. Ve a: https://apiv3.iucnredlist.org/api/v3/token
# 2. Completa el formulario
# 3. Copia tu token aquí:
IUCN_API_TOKEN = "BG6Kxhu4ou5th6xdgkUC9ksdj9JYbqiUcMGY"  # Reemplaza con tu token real


# === URLs DE LAS APIs (NO CAMBIAR) ===
ENSEMBL_BASE_URL = "https://rest.ensembl.org"
GBIF_BASE_URL = "https://api.gbif.org/v1"
IUCN_BASE_URL = "https://apiv3.iucnredlist.org/api/v3"
EOL_BASE_URL = "https://eol.org/api"

# === CONFIGURACIONES ===
REQUEST_TIMEOUT = 10  # segundos
MAX_RETRIES = 3
DELAY_BETWEEN_REQUESTS = 0.5  # segundos

# === VALIDACIÓN ===
def validate_config():
    """Valida que las APIs estén configuradas correctamente"""
    issues = []
    
    if IUCN_API_TOKEN == "TU_TOKEN_AQUI":
        issues.append("⚠️  IUCN API Token no configurado")
    
    if issues:
        print("🔧 Configuración de APIs:")
        for issue in issues:
            print(f"   {issue}")
        print("\n💡 Instrucciones en el archivo config.py")
    else:
        print("✅ Todas las APIs configuradas correctamente!")
    
    return len(issues) == 0

if __name__ == "__main__":
    validate_config()