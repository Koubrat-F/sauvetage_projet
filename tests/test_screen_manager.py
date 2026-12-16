from sauvetage_projet.screen_manager import switch_to
import sauvetage_projet.screen_manager as screen_manager


def test_screen_initiale():
    """Vérifie que l'écran initial est None."""
    assert screen_manager.current_screen is None


def test_switch_to():
    """Vérifie que switch_to change l'écran actuel."""
    nouvel_ecran = "menu"

    switch_to(nouvel_ecran)

    assert screen_manager.current_screen == "menu"


def test_switch_to_autre_ecran():
    """Vérifie qu'on peut changer plusieurs fois d'écran."""
    switch_to("menu")
    assert screen_manager.current_screen == "menu"

    switch_to("jeu")
    assert screen_manager.current_screen == "jeu"


def test_switch_to_none():
    """Vérifie qu'on peut remettre l'écran actuel à None."""
    switch_to("jeu")

    switch_to(None)

    assert screen_manager.current_screen is None