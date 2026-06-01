#!/usr/bin/env python
import sys
import warnings
from datetime import datetime
from dotenv import load_dotenv

load_dotenv()

from mon_ecosysteme.crew import MonEcosysteme

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """Lancer la veille Telmatik manuellement."""

    # Période couverte par ce rapport
    periode = datetime.now().strftime("%B %Y")

    inputs = {
        "periode": periode,
    }

    print(f"\n{'='*60}")
    print(f"  VEILLE TELMATIK — {periode.upper()}")
    print(f"  Tootelo Innovation")
    print(f"{'='*60}\n")
    print(f"🚀 Démarrage de l'écosystème de veille...")
    print(f"📅 Période couverte : {periode}")
    print(f"🤖 6 agents IA activés\n")

    try:
        MonEcosysteme().crew().kickoff(inputs=inputs)
        print(f"\n{'='*60}")
        print(f"✅ Rapport généré avec succès !")
        print(f"📄 Fichier : rapports/rapport_telmatik_{periode}.md")
        print(f"{'='*60}\n")
    except Exception as e:
        print(f"\n❌ Erreur : {e}")
        raise


def train():
    """Entraîner la crew."""
    inputs = {"periode": datetime.now().strftime("%B %Y")}
    try:
        MonEcosysteme().crew().train(
            n_iterations=int(sys.argv[1]),
            filename=sys.argv[2],
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"Erreur lors de l'entraînement : {e}")


def replay():
    """Rejouer depuis une tâche spécifique."""
    try:
        MonEcosysteme().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"Erreur lors du replay : {e}")


def test():
    """Tester la crew."""
    inputs = {"periode": datetime.now().strftime("%B %Y")}
    try:
        MonEcosysteme().crew().test(
            n_iterations=int(sys.argv[1]),
            eval_llm=sys.argv[2],
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"Erreur lors du test : {e}")


if __name__ == "__main__":
    run()