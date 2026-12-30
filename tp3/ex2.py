import json
from datetime import datetime


class Document:
    def __init__(self, titre: str, annee: int):
        self.titre = titre
        self.annee = annee

    def afficher(self):
        print(f"{self.titre} ({self.annee})")

    def est_recent(self) -> bool:
        """Extension : considère un document comme récent s'il a moins de 5 ans."""
        return (datetime.now().year - self.annee) <= 5

    def to_dict(self) -> dict:
        return {"type": self.__class__.__name__, "titre": self.titre, "annee": self.annee}


class Livre(Document):
    def __init__(self, titre: str, annee: int, auteur: str):
        super().__init__(titre, annee)
        self.auteur = auteur

    def afficher(self):
        print(f"Livre: {self.titre} par {self.auteur} ({self.annee})")

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["auteur"] = self.auteur
        return data


class Magazine(Document):
    def __init__(self, titre: str, annee: int, numero: int):
        super().__init__(titre, annee)
        self.numero = numero

    def afficher(self):
        print(f"Magazine: {self.titre} No. {self.numero} ({self.annee})")

    def to_dict(self) -> dict:
        data = super().to_dict()
        data["numero"] = self.numero
        return data


class Bibliotheque:
    """Extension : conteneur gérant une collection de documents."""

    def __init__(self):
        self.documents: list[Document] = []

    def ajouter(self, doc: Document):
        self.documents.append(doc)

    def rechercher(self, titre: str) -> list[Document]:
        titre_lower = titre.lower()
        return [d for d in self.documents if titre_lower in d.titre.lower()]

    def exporter_json(self) -> str:
        return json.dumps([d.to_dict() for d in self.documents], ensure_ascii=False, indent=2)


if __name__ == "__main__":
    biblio = Bibliotheque()
    biblio.ajouter(Livre("1984", 1949, "George Orwell"))
    biblio.ajouter(Magazine("Science & Vie", 2023, 456))
    biblio.ajouter(Livre("Le Petit Prince", 1943, "Antoine de Saint-Exupéry"))

    print("=== Catalogue ===")
    for d in biblio.documents:
        d.afficher()
        print(f"  -> Récent : {d.est_recent()}")

    print("\n=== Recherche '1984' ===")
    for d in biblio.rechercher("1984"):
        d.afficher()

    print("\n=== Export JSON ===")
    print(biblio.exporter_json())