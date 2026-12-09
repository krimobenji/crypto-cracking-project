from hashlib import sha256
from secrets import token_bytes


def main() -> None:
    comptes = (
        ("A", b"exemple-A"),
        ("B", b"exemple-A"),
        ("C", b"exemple-C"),
    )

    empreintes_sans_sel = {}
    empreintes_avec_sel = {}

    print(f"{'Compte':<8} {'Sans sel':<18} Avec sel")
    for compte, mot_de_passe in comptes:
        sel = token_bytes(16)
        sans_sel = sha256(mot_de_passe).digest()
        avec_sel = sha256(sel + mot_de_passe).digest()
        empreintes_sans_sel[compte] = sans_sel
        empreintes_avec_sel[compte] = avec_sel

        # Seul l'affichage est tronqué. Les comparaisons utilisent les empreintes complètes.
        print(f"{compte:<8} {sans_sel.hex()[:16]:<18} {avec_sel.hex()[:16]}")

    print()
    print("A et B ont le même mot de passe fictif.")
    comparaison_sans_sel = empreintes_sans_sel["A"] == empreintes_sans_sel["B"]
    comparaison_avec_sel = empreintes_avec_sel["A"] == empreintes_avec_sel["B"]
    print(f"A et B ont la même empreinte sans sel : {comparaison_sans_sel}")
    print(f"A et B ont la même empreinte avec sel : {comparaison_avec_sel}")
    print(f"Empreintes distinctes sans sel : {len(set(empreintes_sans_sel.values()))}/{len(comptes)}")
    print(f"Empreintes distinctes avec sel : {len(set(empreintes_avec_sel.values()))}/{len(comptes)}")


if __name__ == "__main__":
    main()
