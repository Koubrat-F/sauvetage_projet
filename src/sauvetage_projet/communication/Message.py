#Classe message qui permet la communication entre agents
class Message:
    _num_msg = 0 #N°id qui permet de identifier chaque message
    def __init__(self, emetteur, recepteur, tipe, contenu):
        self.emetteur = emetteur #Instance de l'emetteur afin de savoir qui a envoyer le message et pouvoir preparer une reponse automatiquement
        self.recepteur = recepteur #Instance du recepteur afin de savoir qui a reçu le message et pour pouvoir l'envoyer directement
        self.type = tipe #Type de message afin de permettre au agents de filtrer les messages
        self.Contenu = contenu #Information contenues dans les messages afin de permettre au agents de recevoir des informations utiles 
        Message._num_msg += 1 # Id est incrementée automatiquement
        recepteur.Reception(self) #Le message est directement envoyer apres sa creation 
