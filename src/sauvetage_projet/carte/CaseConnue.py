
from .Terrain import Terrain


class CaseConnue:
    # On ne garde pas les objets Case de la carte réelle, car chaque agent doit avoir ses propres informations.

    def __init__(self, terrain: Terrain | None = None, tick: int = -1):
        # None : l'agent ne connaît pas encore le terrain.
        # -1 : la case n'a jamais été observée.
        self.terrain = terrain
        self.tick = tick


def FusionnerCase(locale: CaseConnue, recue: CaseConnue):
    # On garde l'information connue la plus récente.

    # On ne remplace pas une information connue par une information inconnue.
    if recue.terrain is None:
        return locale, "INCHANGE"

    # On complète ou on met à jour les informations locales.
    if locale.terrain is None or recue.tick > locale.tick:
        # On fait une copie pour que chaque agent garde sa propre mémoire.
        return CaseConnue(recue.terrain, recue.tick), "MODIFIE"

    # On garde l'information locale car on ne sait pas laquelle est correcte.
    if recue.tick == locale.tick and recue.terrain != locale.terrain:
        return locale, "CONFLIT"

    # Si l'information est ancienne ou identique, on ne change rien.
    return locale, "INCHANGE"
