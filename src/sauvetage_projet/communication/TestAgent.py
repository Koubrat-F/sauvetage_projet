from sauvetage_projet.communication.Message import Message
from sauvetage_projet.communication.TypeMessages import TypeMessages

#Class de test qui permet la communication entre agents
class TestAgent:
    __test__ = False
    def __init__(self, tipe_agent,id):
        self.buffer_message = [] #tableau de reception des messages
        self.memoire_messages = [] #tableau qui stock les messages acceptés par l'agent afin d'être traités
        self.reponse_recues = [] #tableau qui stock les reponses reçues
        self.stockage_general = [] #Stockage pour les test
        self.type_agent = tipe_agent #type de agent afin de pouvoir simuler comment les differents agents vont communiquer
        self.id = id #Id de chaque agent afin de les identifier
    
    #Methode qui permet de envoyer un message a un agent 
    def EnvoyerMessage(self, recepteur, type_msg, contenu):
        Message(self,recepteur,type_msg,contenu)

    #Methode de reception d'un message, elle permet de stocker un message dans le buffer puis declanche la methode de affectation
    def Reception(self, message):
        self.buffer_message.append(message)
        self.AcceptationMessage()

    #Methode de filtrage, elle retire les message peu interessants et elle garde celle qui interessent a m'agent elle declanche le traitement de message apres
    def AcceptationMessage(self):
        while len(self.buffer_message) > 0:
            msg_traiter = self.buffer_message.pop(0)
            msg_traiter_type = msg_traiter.type
            msg_traiter_emeteur_type = msg_traiter.emetteur.type_agent
            if msg_traiter_type == TypeMessages.DEMANDE_STABILISATION and self.type_agent == "medecin":
                self.memoire_messages.append(msg_traiter)
            elif msg_traiter_type == TypeMessages.DEMANDE_SAUVETAGE and self.type_agent == "sauveteur":
                self.memoire_messages.append(msg_traiter)
            elif msg_traiter_type == TypeMessages.REPONSE_SAUVETAGE and msg_traiter_emeteur_type == "sauveteur":
                self.reponse_recues.append(msg_traiter)
            elif msg_traiter_type == TypeMessages.REPONSE_STABILISATION and msg_traiter_emeteur_type == "medecin":
                self.reponse_recues.append(msg_traiter)
            elif msg_traiter.type == TypeMessages.MOCK:
                self.memoire_messages.append(msg_traiter)
        self.TraitementMessages()

    #Methode de traitement qui traite les messages et le contenu qu'ils portent 
    def TraitementMessages(self):
        while len(self.memoire_messages) > 0:
            msg_traiter = self.memoire_messages.pop(0)
            msg_traiter_type = msg_traiter.type
            if msg_traiter_type == TypeMessages.DEMANDE_SAUVETAGE:
                reponse_cible = msg_traiter.emetteur
                contenu_reponse = "Reponse Envoyée"
                self.EnvoyerMessage(reponse_cible, TypeMessages.REPONSE_SAUVETAGE, contenu_reponse)
            elif msg_traiter_type == TypeMessages.DEMANDE_STABILISATION:
                reponse_cible = msg_traiter.emetteur
                contenu_reponse = "Reponse Envoyée"
                self.EnvoyerMessage(reponse_cible,TypeMessages.REPONSE_STABILISATION,contenu_reponse)
            else:
                self.stockage_general.append(msg_traiter)






