"""
Lord of the Mysteries - Master Dataset Generator
Run: python generate_datasets.py  (from the datasets/ folder)
"""
import pandas as pd
import numpy as np
import os

np.random.seed(42)

PATHWAYS = [
    'Fool','Door','Error','Visionary','Hanged Man','Sun','Tyrant','White Tower',
    'Darkness','Death','Twilight Giant','Red Priest','Demoness','Mother','Moon',
    'Black Emperor','Justiciar','Wheel of Fortune','Hermit','Paragon','Chained','Abyss'
]
SEFIRAHS = [
    'Sefirah Castle','Sefirah Castle','Sefirah Castle',
    'Chaos Sea','Chaos Sea','Chaos Sea','Chaos Sea','Chaos Sea',
    'River of Eternal Darkness','River of Eternal Darkness','River of Eternal Darkness',
    'City of Calamity','City of Calamity','Brood Hive','Brood Hive',
    'Tenebrous World','Tenebrous World','Key of Light',
    'Knowledge Moor','Knowledge Moor','Tenebrous World','Tenebrous World'
]
DEITIES = [
    'Lord of the Mysteries','Lord of the Mysteries','Lord of the Mysteries',
    'God Almighty','God Almighty','God Almighty','God Almighty','God Almighty',
    'Eternal Darkness','Eternal Darkness','Eternal Darkness',
    'Calamity of Destruction','Calamity of Destruction',
    'Goddess of Origin','Goddess of Origin',
    'The Anarchy','The Anarchy','Key of Light',
    'Demon of Knowledge','Demon of Knowledge','Father of Devils','Father of Devils'
]
SEQ9 = ['Seer','Apprentice','Marauder','Spectator','Secrets Suppliant','Bard','Sailor',
        'Reader','Sleepless','Corpse Collector','Warrior','Hunter','Assassin','Planter',
        'Apothecary','Lawyer','Arbiter','Monster','Mystery Pryer','Savant','Prisoner','Criminal']
SEQ8 = ['Clown','Trickster','Swindler','Telepathist','Listener','Lotto','Seafarer',
        'Melee Mage','Nightmare','Gravedigger','Pugilist','Provoker','Witch','Beastmaster',
        'Vampire','Sheriff','Interrogator','Werewolf','Trickmaster','Archaeologist','Lunatic','Conspiracist']
SEQ7 = ['Magician','Astromancer','Illusionist','Hypnotist','Secrets Sorcerer',
        'Bard Rank7','Ocean Songster','Cryptologist','Dreamwalker','Corpse Handler',
        'Scarlet Scholar','Scribe','Pleasure Party Host','Witch Doctor','Potions Doctor',
        'Frenzied Mage','Judge','Calamity Hunter','Discerner','Archaeologist Rank7','Wild Hunter','Paramour']

ORGS = [
    'Tarot Club','Night Watchers','Church of the Evernight','Church of the Storms',
    'Church of the God of Combat','Machinery Hivemind','Aurora Order','Crescent Moon Order',
    'Hermitage of Fate','Demoness Sect','Fallen Creator Cult',
    'The Rose School of Thought','Iron Blood Cross Order','Psychiatry Faculty','Secret Order'
]
REGIONS = [
    'Loen Kingdom','Feynapotter','Intis Republic','Sonia Island',
    'Hornacis Mountain','Forsaken Land of the Gods','Backlund','Tingen','Bayam','Pritz Harbor'
]
PRIMARY_ABILITIES = [
    'Clowning & Illusion','Dimensional Traversal','Reality Distortion','Telepathy',
    'Secret Perception','Light Manipulation','Storm Manipulation','Knowledge Inscription',
    'Shadow Control','Death Manipulation','Giant Transformation','Hunting Instinct',
    'Seduction & Charm','Plant Control','Lunar Empowerment','Imperial Dominion',
    'Law Enforcement','Luck Manipulation','Dimensional Exile','Knowledge Absorption',
    'Binding & Restriction','Void Manifestation'
]
SECONDARY_ABILITIES = [
    'Marionette Control','Spatial Sealing','Existence Erasure','Spiritual Attunement',
    'Hidden Truth Revelation','Healing & Purification','Electrification','Rune Empowerment',
    'Fear Induction','Corpse Animation','Physical Augmentation','Wilderness Survival',
    'Curse Casting','Biological Manipulation','Blood Manipulation','Authority Projection',
    'Truth Compulsion','Fate Alteration','Space Warping','Perfect Memory',
    'Power Sealing','Existence Consumption'
]

# ════════════════════════════════════════════════════════════
# 1. PATHWAYS (22 rows)
# ════════════════════════════════════════════════════════════
def gen_pathways():
    danger = [9,7,10,6,7,8,9,6,9,8,9,8,7,7,6,10,7,8,8,9,9,10]
    known_deity = [1,0,0,1,1,1,1,0,1,0,0,0,0,1,0,1,0,0,0,0,0,0]
    combat_focus = [True,False,True,False,False,True,True,False,True,True,
                    True,True,True,True,False,True,False,False,False,False,True,True]
    pd.DataFrame({
        'Pathway_ID':          np.arange(1,23),
        'Pathway_Name':        PATHWAYS,
        'Sefirah':             SEFIRAHS,
        'Deity':               DEITIES,
        'Seq9_Name':           SEQ9,
        'Seq8_Name':           SEQ8,
        'Seq7_Name':           SEQ7,
        'Primary_Ability':     PRIMARY_ABILITIES,
        'Secondary_Ability':   SECONDARY_ABILITIES,
        'Combat_Focus':        combat_focus,
        'Danger_Rating':       danger,
        'Known_Deity_Count':   known_deity,
        'Avg_Digestion_Days':  np.random.randint(30,366,size=22),
        'Compatibility_Score': np.random.uniform(40,95,size=22).round(2),
    }).to_csv('pathways.csv', index=False)
    print("  ✓ pathways.csv (22 rows)")

# ════════════════════════════════════════════════════════════
# 2. CHARACTERS (80 rows + 5 duplicate rows for cleaning)
# ════════════════════════════════════════════════════════════
def gen_characters():
    NAMES = [
        'Klein Moretti','Audrey Hall','Alger Wilson','Derrick Berg',
        'Fors Wall','Xio Derecha','Emlyn White','Leonard Mitchell',
        'Dunn Smith','Frye Castilla','Benson Moretti','Melissa Moretti',
        'Royale Cliff','Darkwill','Old Neil','Sharron','Danitz',
        'Katarina','Gors','Blazen','Pallez','Arianna','Cosejo',
        'Bernadette','Lanevus','Soest','Kenley','Stelyn','Rick Cas','Mila',
        'Anderson Hood','Donna','Cynthia','Linsey','Hugh','Isengard',
        'Walter','Edwina','Backlund Agent A','Backlund Agent B',
        'Bayam Rogue A','Bayam Rogue B','Intis Spy A','Loen Guard A',
        'Loen Guard B','Sonia Scout A','Forsaken Wanderer A',
        'Forsaken Wanderer B','Church Knight A','Church Knight B',
        'Storm Sailor A','Storm Sailor B','Aurora Mage A','Aurora Mage B',
        'Aurora Mage C','Night Watcher A','Night Watcher B','Night Watcher C',
        'Demoness Cultist A','Demoness Cultist B','Hermitage Oracle A',
        'Hermitage Oracle B','Crescent Moon A','Crescent Moon B',
        'Iron Blood Agent A','Iron Blood Agent B','Rose Scholar A',
        'Rose Scholar B','Secret Order A','Secret Order B',
        'Machinery Drone A','Machinery Drone B','Beyonder NPC A',
        'Beyonder NPC B','Beyonder NPC C','Beyonder NPC D',
        'Beyonder NPC E','Beyonder NPC F','Fallen Cultist A','Fallen Cultist B',
    ]
    N = 80
    assert len(NAMES) == N, f"Expected 80 names, got {len(NAMES)}"

    # Build pathway list: first 27 entries locked, rest random to fill to N
    locked = (['Fool']*3 + ['Visionary','Door','Justiciar','Moon','Darkness'] +
              ['Sun','Hanged Man','Fool','Fool','Darkness','Hanged Man'] +
              ['Death','Tyrant','Tyrant','Demoness','Red Priest','Demoness','White Tower'] +
              ['Hermit','Justiciar','Visionary','Fool','Tyrant','Mother'])
    p_list = (locked + list(np.random.choice(PATHWAYS, size=N - len(locked))))[:N]

    seq = np.random.choice(range(10), size=N,
                           p=[0.01,0.02,0.04,0.06,0.10,0.12,0.20,0.20,0.15,0.10])
    seq[:8] = [0,3,3,3,2,3,3,3]
    seq[8] = 5

    tarot_col = ['The Fool','Justice','The Hanged Man','The Sun',
                 'The World','The Magician','Strength','The Star'] + [None]*(N-8)

    wealth  = np.random.exponential(5000, N).round(2)
    sanity  = np.random.normal(75, 15, N).clip(10, 100).round(2)
    dig     = np.random.randint(10, 400, N).astype(float)

    # Inject 5% NaN into numeric columns
    rng = np.random.default_rng(0)
    for arr in [wealth, sanity, dig]:
        arr[rng.choice(N, int(N*0.05), replace=False)] = np.nan

    df = pd.DataFrame({
        'Character_ID':      np.arange(1, N+1),
        'Name':              NAMES,
        'Pathway':           p_list,
        'Sequence':          seq,
        'Organization':      np.random.choice(ORGS, N),
        'Region':            np.random.choice(REGIONS, N),
        'Gender':            np.random.choice(['M','F'], N, p=[0.6,0.4]),
        'Status':            np.random.choice(['Active','Deceased','Unknown','Transcended'],
                                              N, p=[0.55,0.25,0.15,0.05]),
        'Volume_Introduced': np.random.choice(range(1,9), N),
        'Combat_Score':      np.random.normal(60,20,N).clip(1,100).round(2),
        'Sanity':            sanity,
        'Wealth_Pounds':     wealth,
        'Digestion_Days':    dig,
        'Tarot_Card':        tarot_col,
    })
    # Append 5 duplicate rows for data-cleaning practice
    df = pd.concat([df, df.sample(5, random_state=7)], ignore_index=True)
    df.to_csv('characters.csv', index=False)
    print(f"  ✓ characters.csv ({len(df)} rows incl. 5 dupes)")

# ════════════════════════════════════════════════════════════
# 3. ORGANIZATIONS (15 rows)
# ════════════════════════════════════════════════════════════
def gen_organizations():
    factions = ['Neutral','Light','Light','Light','Light','Dark','Dark','Dark',
                'Neutral','Dark','Dark','Neutral','Neutral','Light','Neutral']
    pd.DataFrame({
        'Org_ID':                np.arange(1,16),
        'Name':                  ORGS,
        'Faction':               factions,
        'Region':                np.random.choice(REGIONS, 15),
        'Members_Count':         np.random.randint(5,5001,15),
        'Influence_Score':       np.random.uniform(10,99,15).round(2),
        'Founded_Year':          np.random.randint(800,1350,15),
        'Status':                ['Active']*13 + ['Disbanded','Active'],
        'Annual_Budget_Pounds':  np.random.exponential(50000,15).round(2),
        'Secrecy_Level':         np.random.randint(1,11,15),
    }).to_csv('organizations.csv', index=False)
    print("  ✓ organizations.csv (15 rows)")

# ════════════════════════════════════════════════════════════
# 4. ARTIFACTS (100 rows)
# ════════════════════════════════════════════════════════════
def gen_artifacts():
    N = 100
    grades   = np.random.choice(range(9), N, p=[0.02,0.05,0.08,0.10,0.15,0.20,0.20,0.12,0.08])
    statuses = np.random.choice(['Sealed','Active','Lost','Destroyed'], N, p=[0.5,0.2,0.2,0.1])
    templates = ['Beyonder Fragment','Mystical Item','Forbidden Object',
                 'Divine Artifact','Corrupted Relic','Inscription Tablet',
                 'Spirit Medium','Ritual Candle','Alchemy Array','Sealed Artifact']
    df = pd.DataFrame({
        'Artifact_ID':            np.arange(1, N+1),
        'Sealed_Number':          [f'SA-{1000+i}' for i in range(N)],
        'Name':                   [f'{np.random.choice(templates)} #{i}' for i in range(N)],
        'Grade':                  grades,
        'Risk_Level':             (grades + np.random.uniform(0,2,N)).clip(1,10).round(1),
        'Owner':                  np.random.choice(['Unknown']+ORGS, N),
        'Status':                 statuses,
        'Location':               np.random.choice(REGIONS, N),
        'Acquired_Year':          np.random.randint(1300,1352,N),
        'Estimated_Value_Pounds': (grades * np.random.exponential(10000,N)).round(2),
        'Pathway_Origin':         np.random.choice(PATHWAYS, N),
    })
    df.loc[df['Status']=='Lost','Owner']    = np.nan
    df.loc[df['Status']=='Lost','Location'] = np.nan
    df.to_csv('artifacts.csv', index=False)
    print(f"  ✓ artifacts.csv ({N} rows)")

# ════════════════════════════════════════════════════════════
# 5. BATTLES (60 rows)
# ════════════════════════════════════════════════════════════
def gen_battles():
    N = 60
    pool = ['Klein Moretti','Audrey Hall','Alger Wilson','Derrick Berg','Fors Wall',
            'Emlyn White','Leonard Mitchell','Dunn Smith','Danitz','Darkwill','Sharron',
            'Anderson Hood','Aurora Mage A','Church Knight A','Storm Sailor A',
            'Demoness Cultist A','Iron Blood Agent A','Beyonder NPC A',
            'Fallen Cultist A','Night Watcher A']
    p1 = np.random.choice(pool, N)
    p2 = np.random.choice(pool, N)
    winners = [np.random.choice([a, b, 'Draw']) for a, b in zip(p1, p2)]
    dates = pd.date_range('1349-06-01','1352-12-31', periods=N).normalize()
    pd.DataFrame({
        'Battle_ID':          np.arange(1, N+1),
        'Date':               dates,
        'Location':           np.random.choice(REGIONS, N),
        'Participant1':       p1,
        'Participant2':       p2,
        'Winner':             winners,
        'Casualties':         np.random.poisson(2, N),
        'Duration_Minutes':   np.random.exponential(15, N).round(1).clip(1,120),
        'Destruction_Level':  np.random.randint(1,11,N),
        'Volume':             np.random.choice(range(1,9), N),
        'Supernatural_Used':  np.random.choice([True,False], N, p=[0.85,0.15]),
    }).to_csv('battles.csv', index=False)
    print(f"  ✓ battles.csv ({N} rows)")

# ════════════════════════════════════════════════════════════
# 6. TIMELINE EVENTS (150 rows)
# ════════════════════════════════════════════════════════════
def gen_timeline():
    N = 150
    templates = [
        'Klein advances to {} Sequence','Tarot Club meeting at {}',
        'Battle erupts in {}','Ancient ruin discovered in {}',
        'Ritual conducted in {}','Deity manifests near {}',
        'Alliance formed in {}','Forbidden knowledge revealed in {}',
        'Organisation clash in {}','Mystical anomaly detected in {}',
    ]
    events = [np.random.choice(templates).format(np.random.choice(REGIONS)) for _ in range(N)]
    dates  = pd.date_range('1349-01-01','1352-12-31', periods=N).normalize()
    pd.DataFrame({
        'Event_ID':     np.arange(1, N+1),
        'Date':         dates,
        'Event':        events,
        'Faction':      np.random.choice(['Fool Sequence','Church of Evernight',
                                          'Church of Storms','Aurora Order',
                                          'Demoness Sect','Loen Government',
                                          'Unknown','Multiple'], N),
        'Location':     np.random.choice(REGIONS, N),
        'Impact_Score': np.random.uniform(1,10,N).round(2),
        'Volume':       np.random.choice(range(1,9), N),
        'Chapter':      np.random.randint(1,1500,N),
        'Category':     np.random.choice(['Battle','Political','Mystical',
                                          'Personal','Discovery','Tragedy'], N),
        'Supernatural': np.random.choice([True,False], N, p=[0.7,0.3]),
    }).to_csv('timeline_events.csv', index=False)
    print(f"  ✓ timeline_events.csv ({N} rows)")

# ════════════════════════════════════════════════════════════
if __name__ == '__main__':
    print("Generating LOTM datasets...\n")
    gen_pathways()
    gen_characters()
    gen_organizations()
    gen_artifacts()
    gen_battles()
    gen_timeline()
    print("\n✅ All 6 datasets generated successfully!")
    print(f"   Saved to: {os.getcwd()}")
