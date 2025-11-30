import asyncio
from telethon import TelegramClient
from datetime import datetime, timezone
from typing import List, Dict

# --- Configuration (à remplacer par vos vraies valeurs) ---
API_ID = 33664340 
API_HASH = '3033d6592ccf540f6947639d793a1361' 
SESSION_NAME = 'mon_agent_llm' 
# IMPORTANT : Utilisez l'ID numérique NÉGATIF, sans guillemets, ou le @username
CANAL_NOM = -1001666520346 

# La limite maximale de messages à récupérer par appel. 
# Si votre intervalle contient plus de messages, vous devrez boucler ou augmenter cette valeur.
MAX_MESSAGES_LIMIT = 5000 
# --------------------------------------------------------

async def recuperer_messages_pour_backtesting(canal_nom, start_date: datetime, end_date: datetime) -> List[Dict]:
    """
    Se connecte, récupère tous les messages texte d'un canal entre start_date et end_date.
    
    Args:
        canal_nom: L'identifiant du canal (ID numérique ou @username).
        start_date: Date de début de la période de backtesting.
        end_date: Date de fin de la période de backtesting.

    Returns:
        Une liste de dictionnaires contenant la date et le texte de chaque message.
    """
    client = TelegramClient(SESSION_NAME, API_ID, API_HASH)
    await client.start()
    
    messages_a_analyser = []
    
    try:
        entity = await client.get_entity(canal_nom)
        print(f"Recherche dans {entity.title} entre {start_date.strftime('%Y-%m-%d')} et {end_date.strftime('%Y-%m-%d')}...")

        # Utilisation de 'offset_date = end_date' pour commencer la récupération juste avant la fin de l'intervalle.
        # Telethon utilise toujours le fuseau horaire UTC.
        messages = await client.get_messages(
            entity,
            limit=MAX_MESSAGES_LIMIT,
            # Telethon retourne les messages PLUS ANCIENS que l'offset_date
            offset_date=end_date.replace(tzinfo=timezone.utc) 
        )
        
        # Filtrer les messages : nous ne gardons que ceux dont la date est >= start_date
        for message in messages:
            # 'message.date' est déjà un objet datetime. Assurons-nous d'utiliser UTC pour la comparaison.
            message_datetime_utc = message.date.replace(tzinfo=timezone.utc)
            
            if message.text and message_datetime_utc >= start_date.replace(tzinfo=timezone.utc):
                messages_a_analyser.append({
                    "date": message_datetime_utc.isoformat(), # Format ISO pour la lisibilité
                    "texte": message.text
                })
        
        # Note : Les messages sont souvent triés du plus récent au plus ancien par get_messages.
        # Nous les trions par date ascendante pour le backtesting séquentiel.
        messages_a_analyser.sort(key=lambda x: x['date'])

        print(f"✅ {len(messages_a_analyser)} messages récupérés pour l'analyse.")
        
    except Exception as e:
        print(f"❌ Une erreur est survenue lors de la récupération des messages : {e}")
        
    finally:
        await client.disconnect()
        
    return messages_a_analyser

# --- Bloc d'exécution principal pour le test ---
if __name__ == '__main__':
    
    # 1. Définissez votre période de backtesting ici (ex: les 30 derniers jours)
    # Important : Créez toujours des objets datetime pour la date de début et de fin.
    end_test_date = datetime(2025, 11, 1, tzinfo=timezone.utc)
    # Calculer 30 jours plus tôt
    start_test_date = datetime(2025, 10, 1, tzinfo=timezone.utc) 
    
    print(f"Période de Backtesting : Du {start_test_date.date()} au {end_test_date.date()}")
    
    # Exécution de la fonction asynchrone
    liste_messages = asyncio.run(recuperer_messages_pour_backtesting(
        CANAL_NOM, 
        start_test_date, 
        end_test_date
    ))
    
    if liste_messages:
        # Maintenant, 'liste_messages' contient tous les messages de l'intervalle.
        # Vous pouvez itérer sur cette liste et appeler la partie LLM.
        
        # Exemple d'itération pour la partie LLM :
        # for message in liste_messages:
        #     texte_a_analyser = message['texte']
        #     date_du_message = message['date']
        #     # Ici, vous appellerez la fonction LLM pour obtenir votre JSON structuré
        #     # resultat_json = traiter_message_avec_llm(texte_a_analyser)
        #     # print(f"[{date_du_message}] -> {resultat_json}")
        pass