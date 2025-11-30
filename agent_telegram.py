from telethon import TelegramClient
import asyncio
import os

# --- Configuration (à remplacer) ---
API_ID = 33664340 # Remplacez par votre API ID
API_HASH = '3033d6592ccf540f6947639d793a1361' # Remplacez par votre API Hash
SESSION_NAME = 'mon_agent_llm' # Nom du fichier de session
CANAL_NOM = -1001666520346 # Remplacez par l'identifiant du canal (ex: '@mon_channel_pro')
# -----------------------------------

async def recuperer_dernier_message():
    """Se connecte à Telegram et récupère le dernier message texte d'un canal."""

    # Le client se connecte et crée ou utilise le fichier de session
    # La première fois, vous devrez entrer votre numéro de téléphone et le code de connexion
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    
    await client.start()
    print("Connexion établie avec Telegram.")
    
    try:
        # Récupère l'entité (le canal ou le groupe)
        entity = await client.get_entity(CANAL_NOM)
        
        # Récupère les 1 derniers messages du canal
        messages = await client.get_messages(entity, limit=1)
        
        if messages and messages[0].text:
            message_texte = messages[0].text
            print(f"✅ Message Récupéré:\n---")
            print(message_texte)
            print("---")
            return message_texte
        else:
            print(f"❌ Aucun message texte trouvé dans le canal '{CANAL_NOM}'")
            return None

    except ValueError:
        print(f"❌ Erreur: Le canal '{CANAL_NOM}' est introuvable. Vérifiez l'identifiant.")
        return None
    except Exception as e:
        print(f"❌ Une erreur inattendue est survenue: {e}")
        return None
        
    finally:
        await client.disconnect()

# Pour exécuter la fonction asynchrone
if __name__ == '__main__':
    # Vous pouvez lancer cela dans un environnement asynchrone
    message = asyncio.run(recuperer_dernier_message())
    
    if message:
        # Ici, vous passerez 'message' à la partie LangChain
        print("\nPassage à l'étape LangChain...")