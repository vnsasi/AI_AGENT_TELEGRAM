# telegram_fetcher.py

from telethon import TelegramClient
import asyncio
import os

# --- Configuration Telegram (À remplir) ---
# NOTE: L'API_ID doit être un nombre entier (int)
API_ID = 1234567 
API_HASH = 'VOTRE_API_HASH' 
SESSION_NAME = 'mon_agent_llm' 
# Assurez-vous d'utiliser l'ID numérique NÉGATIF SANS guillemets
CANAL_NOM = -1001666520346 
# ------------------------------------------

async def recuperer_dernier_message(canal_nom: int) -> str:
    """Se connecte à Telegram et récupère le dernier message texte d'un canal."""

    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    
    # Utilisez 'await client.start()' si vous n'avez pas de session existante. 
    # Sinon, 'await client.connect()' peut suffire pour les appels suivants.
    try:
        await client.start()
        print("Connexion établie avec Telegram.")

        entity = await client.get_entity(canal_nom)
        
        # Récupère le message le plus récent (limit=1)
        messages = await client.get_messages(entity, limit=1)
        
        if messages and messages[0].text:
            message_texte = messages[0].text
            print(f"✅ Message Récupéré:\n---")
            print(message_texte)
            print("---")
            return message_texte
        else:
            print(f"❌ Aucun message texte trouvé dans le canal {canal_nom}.")
            return None

    except Exception as e:
        print(f"❌ Erreur Telegram : {e}")
        return None
        
    finally:
        # S'assurer que la connexion est toujours fermée
        if client.is_connected():
            await client.disconnect()

# Laisser ce fichier sans bloc __main__ pour qu'il soit importable