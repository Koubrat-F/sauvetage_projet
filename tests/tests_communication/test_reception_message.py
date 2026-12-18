from sauvetage_projet.communication.Message import Message
from sauvetage_projet.communication.TestAgent import TestAgent
from sauvetage_projet.communication.TypeMessages import TypeMessages


#Test qui verifie la reception et acceptation d'un message 
def test_simple_transmition_message():
    t1 = TestAgent("type_mock",1)
    t2 = TestAgent("medecin",2)
    contenu = "Bien reçu !"
    t1.EnvoyerMessage(t2, TypeMessages.MOCK, contenu)
    assert (len(t2.stockage_general) > 0)

#Test qui verifie un simple echange de messages DEMANDE/REPONSE entre 2 agents 
def test_echange_agents():
    t1 = TestAgent("eclaireur",1)
    t2 = TestAgent("medecin",2)
    contenu = "Demande envoyée"
    t1.EnvoyerMessage(t2, TypeMessages.DEMANDE_STABILISATION, contenu)
    assert(len(t1.reponse_recues)>0) 
