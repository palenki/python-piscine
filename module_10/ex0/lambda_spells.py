def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return sorted(
        artifacts,
        key=lambda artifact: artifact["power"],
        reverse=True
    )


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    max_power: int = max(mages, key=lambda mage: mage["power"])["power"]
    min_power: int = min(mages, key=lambda mage: mage["power"])["power"]
    powers: list[int] = list(map(lambda mage: mage["power"], mages))
    avg_power: float = round(sum(powers) / len(mages), 2)
    stats: dict[str, int | float] = {
        "max_power": max_power,
        "min_power": min_power,
        "avg_power": avg_power
    }
    return stats


def main() -> None:
    print("Testing artifact sorter...")

    artifacts: list[dict] = [
        {"name": "Crystal Orb", "power": 85, "type": "orb"},
        {"name": "Fire Staff", "power": 92, "type": "staff"},
        {"name": "Ice Wand", "power": 70, "type": "wand"},
    ]

    spells: list[str] = ["fireball", "heal", "shield"]

    mages: list[dict] = [
        {"name": "Gandalf", "power": 95, "element": "fire"},
        {"name": "Merlin", "power": 60, "element": "arcane"},
        {"name": "Saruman", "power": 80, "element": "dark"}
    ]
    sorted_art: list[dict] = artifact_sorter(artifacts)

    spells_transformed: list[str] = spell_transformer(spells)

    filtered_mages: list[dict] = power_filter(mages, 90)
    print(
        f"{sorted_art[0]['name']} ({sorted_art[0]['power']} power) "
        f"comes before {sorted_art[1]['name']}"
        f" ({sorted_art[1]['power']} power)"
    )
    print("\nTesting spell transformer...")
    for spell in spells_transformed:
        print(f"{spell}", end="")
    print()

    print("\nTesting power filter...")
    print("The only mage that has power above 90 is:"
          f" {filtered_mages}")


if __name__ == "__main__":
    main()
