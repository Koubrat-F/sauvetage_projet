from enum import Enum, unique

#Enum qui regroupe les differents types de messages, il va être modifier et plus de types vont être ajouté lors du devellopement
@unique
class TypeMessages(Enum):
    DEMANDE_STABILISATION = "stabilisation"
    DEMANDE_SAUVETAGE = "sauvetage"
    REPONSE_SAUVETAGE = "reponse_sauvetage"
    REPONSE_STABILISATION = "reponse_stabilisation"
    MOCK = "mock" #Pour tester l'envoi
