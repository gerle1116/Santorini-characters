#Santorini karakter sorsoló

import random

class Karakter:
    def __init__(self,name,archetype=None,condition=None):
        self.name = name
        self.condition = condition
        self.type = archetype

    def checkforcompatibility(self, other):

        def check(character, opponent):
            if not character.condition:
                return True

            return not eval(
                character.condition,
                {"__builtins__": {}},
                {"other": opponent}
            )

        return check(self, other) and check(other, self)

deafult = [
    Karakter("Apollo", "Sun"),
    Karakter("Aphrodite", "Sun"),
    Karakter("Artemis", None),
    Karakter("Asteria", "Sun"),
    Karakter("Atalanta", "Hero"),
    Karakter("Athena", None),
    Karakter("Atlas", "Sun"),
    Karakter("Aurae", "Dice"),
    Karakter("Bellerophone", "Hero"),
    Karakter("Bia", "Mover"),
    Karakter("Castor & Pollux", "Sun"),
    Karakter("Demeter", "Sun"),
    Karakter("Dionysus", "Mover"),
    Karakter("Dryads", "Dice"),
    Karakter("Eris", "Mover"),
    Karakter("Eros", "Mover"),
    Karakter("Hera", "Sun"),
    Karakter("Iris", "Mover"),
    Karakter("Limus", "Sun"),
    Karakter("Medusa", "Mover"),
    Karakter("Metis", "Dice"),
    Karakter("Minotaur", "Sun"),
    Karakter("Oceanids", "Dice"),
    Karakter("Oceanus", None),
    Karakter("Oreads", "Dice"),
    Karakter("Pan", "Mover"),
    Karakter("Pegasus", "Sun"),
    Karakter("Perseus", "Hero"),
    Karakter("Polyphemus", "Hero"),
    Karakter("Scylla", "Sun"),
    Karakter("Triton", "Mover"),
    Karakter("Zeus", "Sun")
]

hiding_in_the_underworld = [
    Karakter("Arachne", None),
    Karakter("Cerberus", None),
    Karakter("Charon", "Sun"),
    Karakter("Chronus", "Mover"),
    Karakter("Hades", "Sun", "other.name in ['Asteria','Pan']"),
    Karakter("Hecate", "Hidden", "(not other.type in ['Sun','Mover']) or other.name in ['Dionysus', 'Eris', 'Eirene']"),
    Karakter("Hypnus", "Sun", "other.name in ['Oceanus', 'Orpheus & Eurydice']"),
    Karakter("Mnemosyne", "Hidden","other.type == 'Hidden'"),
    Karakter("Moerae", "Hidden", "other.type == 'Hidden' or other.name in ['Nemesis','Oceanus']"),
    Karakter("Morpheus", None, "other.name == 'Morpheus'"),
    Karakter("Nemesis", "Mover", "other.name in ['Aphrodite','Oceanus','Terpsichore']"),
    Karakter("Orpheus & Eurydice", "Sun", "other.name in ['Hypnus','Pythia']"),
    Karakter("Persephone", "Sun"),
    Karakter("Phobos", "Sun"),
    Karakter("Sisyphus", None),
    Karakter("Tartarus", "Hidden"),
    Karakter("Typhon", "Sun")
]

soaring_over_olympus = [
    Karakter("Aeolus", None),
    Karakter("Aloadae", "Sun"),
    Karakter("Boreas", "Mover"),
    Karakter("Daedalus", None),
    Karakter("Eirene", "Sun", "other.name == 'Limus'"),
    Karakter("Europa & Talus", None),
    Karakter("Gryphus", "Dice"),
    Karakter("Harpies", "Sun"),
    Karakter("Helios", None),
    Karakter("Heracles", "Hero"),
    Karakter("Hermes", "Sun"),
    Karakter("Hesperides", "Dice"),
    Karakter("Nike", None, "other.name == 'Hades'"),
    Karakter("Pleiades", None,"other.name == 'Medusa'"),
    Karakter("Polyhymnia", None),
    Karakter("Selene", "Sun"),
    Karakter("Stymphalians", None)
]

tides_of_poseidon = [
    Karakter("Achilles", "Hero"),
    Karakter("Agamemnon", None),
    Karakter("Ares", "Sun"),
    Karakter("Charybdis", None),
    Karakter("Clio", None),
    Karakter("Echo", None, "not other.type in ['Sun','Mover','Hero']"),
    Karakter("Enodia", None),
    Karakter("Gaea", None),
    Karakter("Hephaestus", "Sun"),
    Karakter("Hippolyta", "Sun", "other.name in ['Aurae','Hesperides']"),
    Karakter("Melpomene", "Mover", "other.name in ['Cerberus','Medusa']"),
    Karakter("Moros", None),
    Karakter("Odysseus", "Dice", "other.type == 'Dice'"),
    Karakter("Poseidon", None),
    Karakter("Proteus", None),
    Karakter("Pythia", None, "other.name in ['Castor & Pollux','Eris','Hermes','Terpsichore']"),
    Karakter("Siren", "Sun")
]

seasons_of_chaos = [
    Karakter("Adonis", "Hero"),
    Karakter("Antaeus", "Sun", "other.name == 'Hypnus'"),
    Karakter("Asklepios", "Sun"),
    Karakter("Graeae", None),
    Karakter("Hestia", "Sun"),
    Karakter("Hydra", None),
    Karakter("Jason", None),
    Karakter("Khione", "Dice", "other.type == 'Dice' or other.name in ['Orpheus & Eurydice', 'Oceanus', 'Terpsichore', 'Melpomene', 'Aphrodite']"),
    Karakter("Kratos", "Sun"),
    Karakter("Maenads", "Mover"),
    Karakter("Medea", "Hero"),
    Karakter("Pandora", "Dice", "other.type == 'Dice'"),
    Karakter("Prometheus", "Sun"),
    Karakter("Terpsichore", None, "other.name == 'Hypnus'"),
    Karakter("Theseus", "Hero"),
    Karakter("Tyche", "Dice"),
    Karakter("Urania", "Mover")
]

colors = [
    "\033[0m",  # White - Default
    "\033[1;95m",  # Purple - Underworld
    "\033[1;96m",  # Cyan - Olympus
    "\033[1;94m",  # Blue - Poseidon
    "\033[1;91m"   # Red - Chaos
]

packs = input("What packs are you using?(Deafult:1,Underworld:2,Olympus:3,Poseidon:4,Chaos:5)(use commas to separate the packs!)")

list_of_xpansions = [deafult,hiding_in_the_underworld,soaring_over_olympus,tides_of_poseidon,seasons_of_chaos]
list_of_xpansion_names = ["Deafult","Hiding in the underworld","Soaring over olympus","Tides of poseidon","Seasons of chaos"]
all = []
all_names = []

print("\033[33m")
for i in packs.split(','):
    print(list_of_xpansion_names[int(i)-1])
print("\033[0m")

for i in packs.split(','): 
    all.append(list_of_xpansions[int(i)-1])

for j in all:
    for i in j:
        all_names.append(i)

all = all_names

all.sort(key=lambda x: x.name)

mode = input("How many gods would you like to fix?(0/1/2) ")

if mode == '0':
    god_a = random.choice(all)
    god_b = random.choice(all)
    while not god_a.checkforcompatibility(god_b):
        god_a = random.choice(all)
        god_b = random.choice(all)
elif mode == '1':
    god_a_name = input("What is the gods name starting with a capital letter? ")
    god_a = next((x for x in all if x.name == god_a_name), None)
    god_b = random.choice(all)
    while not god_a.checkforcompatibilits(god_b):
        god_b = random.choice(all)
elif mode == '2':
    god_a_name = input("What is the gods name starting with a capital letter? ")
    god_a = next((x for x in all if x.name == god_a_name), all[0])
    god_b_name = input("What is the gods name starting with a capital letter? ")
    god_b = next((x for x in all if x.name == god_b_name), all[0])
    if god_a.checkforcompatibility(god_b):
        print("Compatible")
    else:
        print("Not compatible")
print(f"One of them is:{god_a.name.upper()}, and the other one is: {(god_b.name).upper()}")
