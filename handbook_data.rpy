## E-Handbook contents.
##
## Everything in here comes from the project documents: the student roster and
## descriptions from the character sheet, the Chapter 1 evidence from the case
## file, the floor list from the school layout. Nothing here is invented.
##
## Where a document leaves a line blank, the blank is shown as it is. Where a
## chapter has no entries yet, the entry says "Not yet logged" instead of
## guessing. The player only reads this file; the story fills it in.

## Portraits. Sprites are 1000x1080, so each one gets the zoom that fits the
## portrait window. Characters with no art yet fall back to their monogram.

define hb_p_kirsten = Transform("images/01/01_default.png", zoom=0.62, yalign=1.0)
define hb_p_aster = Transform("images/02/02_observe.png", zoom=0.62, yalign=1.0)
define hb_p_zoe = Transform("images/03/03_default.png", zoom=0.62, yalign=1.0)
define hb_p_ezra = Transform("images/04/04_default_sprite.png", zoom=0.62, yalign=1.0)
define hb_p_lythan = Transform("images/05/05_sprite.png", zoom=0.62, yalign=1.0)
define hb_p_yuri = Transform("images/06/06_observe.png", zoom=0.62, yalign=1.0)
define hb_p_chloe = Transform("images/07/07_rbf.png", zoom=0.62, yalign=1.0)
define hb_p_lukas = Transform("images/08/08_chill.png", zoom=0.62, yalign=1.0)
define hb_p_max = Transform("images/09/09_default.png", zoom=0.62, yalign=1.0)
define hb_p_ranip = Transform("images/10/10_default.png", zoom=0.62, yalign=1.0)
define hb_p_zach = Transform("images/11/11_default.png", zoom=0.62, yalign=1.0)
define hb_p_drix = Transform("images/12/12_default.png", zoom=0.62, yalign=1.0)
define hb_p_shubhum = Transform("images/13/13_default.png", zoom=0.62, yalign=1.0)
define hb_p_param = Transform("images/14/14_default.png", zoom=0.62, yalign=1.0)
define hb_p_ben = Transform("images/15/15_default.png", zoom=0.62, yalign=1.0)
define hb_p_diyon = Transform("images/16/16_default.png", zoom=0.62, yalign=1.0)
define hb_p_sean = Transform("images/n17.png", zoom=0.62, yalign=1.0)
define hb_p_monosean = Transform("images/mc/mc_og.png", zoom=0.62, yalign=1.0)
define hb_p_monochang = Transform("images/mc/mc_default.png", zoom=0.62, yalign=1.0)


define hb_students = [
    {
        "number": "01",
        "name": "Kirsten",
        "initial": "K",
        "talent": "Ultimate Baker",
        "birthday": "April 26",
        "status": "Alive",
        "portrait": hb_p_kirsten,
        "paragraphs": [
            "She's nervous, but still manages to be rather happy-go-lucky. She's also considerate and understanding.",
        ],
    },
    {
        "number": "02",
        "name": "Aster",
        "initial": "A",
        "talent": "Ultimate Designer",
        "birthday": "June 2",
        "status": "Alive",
        "portrait": hb_p_aster,
        "paragraphs": [
            "They seem to prefer being the quiet observer rather than taking the lead. But they're knowledgeable, and their insight can be quite valuable.",
        ],
    },
    {
        "number": "03",
        "name": "Zoe",
        "initial": "Z",
        "talent": "Ultimate Makeup Artist",
        "birthday": "April 4",
        "status": "Alive",
        "portrait": hb_p_zoe,
        "paragraphs": [
            "She's a lot tougher than she looks. She's friendly, but she loves a good argument and isn't afraid of speaking her mind, regardless of how others might feel.",
        ],
    },
    {
        "number": "04",
        "name": "Ezra",
        "initial": "E",
        "talent": "Ultimate ???",
        "birthday": "???",
        "status": "Alive",
        "portrait": hb_p_ezra,
        "paragraphs": [
            "She's quiet, but kind.",
        ],
    },
    {
        "number": "05",
        "name": "Lythan",
        "initial": "L",
        "talent": "Ultimate Author",
        "birthday": "DEcember 67th",
        "status": "Alive",
        "portrait": hb_p_lythan,
        "paragraphs": [
            "It's you!",
            "I don't think there's anything overly memorable about me. I just like to write stories, and hope to publish a book of my own one day.",
        ],
    },
    {
        "number": "06",
        "name": "Yuri",
        "initial": "Y",
        "talent": "Ultimate Pilot",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_yuri,
        "paragraphs": [
            "He's loud, and he knows how to cheer people up quickly. He could be quite useful if conflict breaks out among the group. He's also kind of funny, and really gay.",
        ],
    },
    {
        "number": "07",
        "name": "Chloe",
        "initial": "C",
        "talent": "Ultimate Charity Volunteer",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_chloe,
        "paragraphs": [
            "She's shy, and reserved. It looks like she always has a lot on her mind too.",
        ],
    },
    {
        "number": "08",
        "name": "Lukas",
        "initial": "L",
        "talent": "Ultimate Nurse",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_lukas,
        "paragraphs": [
            "He doesn't like speaking out, but he's quite good at taking the lead. He also seems to get along with everyone, which would make him a good mediator.",
        ],
    },
    {
        "number": "09",
        "name": "Max",
        "initial": "M",
        "talent": "Ultimate Shooter",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_max,
        "paragraphs": [
            "He's awkward, but warms up well to others. It feels like he's always on the lookout for something, whether it's a threat or not.",
        ],
    },
    {
        "number": "10",
        "name": "Ranip",
        "initial": "R",
        "talent": "Ultimate Conspiracy Theorist",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_ranip,
        "paragraphs": [
            "Also known as Astravore.",
            "He's delusional, but he strongly defends his beliefs and is happy when others show interest in what he has to say. Maybe one of his theories isn't so absurd.",
        ],
    },
    {
        "number": "11",
        "name": "Zach",
        "initial": "Z",
        "talent": "Ultimate Artist",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_zach,
        "paragraphs": [
            "He's introverted, and seems to prefer spending his time drawing alone than interacting with others.",
        ],
    },
    {
        "number": "12",
        "name": "Drix",
        "initial": "D",
        "talent": "Ultimate Speed Eater",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_drix,
        "paragraphs": [
            "He's helpful, and seems to be just the kind of person that anyone can rely on.",
        ],
    },
    {
        "number": "13",
        "name": "Shubhum",
        "initial": "S",
        "talent": "Ultimate Cyborg",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_shubhum,
        "paragraphs": [
            "He doesn't appear to be that comfortable around others, but he doesn't let that stop him from talking to the others.",
        ],
    },
    {
        "number": "14",
        "name": "Param",
        "initial": "P",
        "talent": "Ultimate Entrepreneur",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_param,
        "paragraphs": [
            "He's good at taking control of the situation, and doesn't like letting his emotions get in the way. The situation is obviously weighing on him too though.",
        ],
    },
    {
        "number": "15",
        "name": "Ben",
        "initial": "B",
        "talent": "Ultimate Musician",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_ben,
        "paragraphs": [
            "He seems to prefer keeping his thoughts to himself. But when push comes to shove, he's willing to take charge as well.",
        ],
    },
    {
        "number": "16",
        "name": "Diyon",
        "initial": "D",
        "talent": "Ultimate Doctor",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_diyon,
        "paragraphs": [
            "He's hard to read, and appears to be perpetually annoyed. He doesn't seem to be hostile towards anyone though.",
        ],
    },
    {
        "number": "17",
        "name": "Sean",
        "initial": "S",
        "talent": "Ultimate ???",
        "birthday": "Not on file",
        "status": "Deceased",
        "portrait": hb_p_sean,
        "paragraphs": [
            "He introduced himself, but the ceiling of the hall came down before he could finish saying his talent.",
        ],
    },
    {
        "number": "18",
        "name": "Monosean",
        "initial": "MS",
        "talent": "Bear",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_monosean,
        "paragraphs": [
            "Once just a student named \"Sean\". He doesn't seem to be willing to talk to anyone, whether that's because of his new appearance or not is unclear.",
        ],
    },
    {
        "number": "19",
        "name": "Monochang",
        "initial": "MC",
        "talent": "Bear",
        "birthday": "Not on file",
        "status": "Alive",
        "portrait": hb_p_monochang,
        "paragraphs": [
            "It's unclear what her motives are. She seems to only care about entertainment, but also likes to control our actions, and carry out disciplinary acts.",
        ],
    },
]


## Chapter 1, as written in the case file. The blanks are the document's own.
define hb_evidence = [
    {
        "ref": "E-01",
        "title": "Bag of Cookies",
        "where": "Kirsten's room",
        "shot": None,
        "body": "A bag of velvet cookies found in Kirsten's room. Emits a delicious aroma fit for the Ultimate Baker.",
    },
    {
        "ref": "E-02",
        "title": "Fire Extinguisher",
        "where": "Next to Param's body",
        "shot": None,
        "body": "A fire extinguisher was found next to Param's body at the scene of the crime. The back of it is bloody.",
    },
    {
        "ref": "E-03",
        "title": "Monokuma File #1",
        "where": "Issued by Monochang",
        "shot": None,
        "body": "The victims of this case were Kirsten, the Ultimate Baker, and Param, the Ultimate Entrepreneur.\n\nThe victims' bodies were discovered in the _____.\n\nThe estimated time of death was ____ PM.\n\nKirsten sustained blunt force injury to the back of her neck. Her nape was fractured at the moment of impact.",
    },
    {
        "ref": "E-04",
        "title": "Recipe Book",
        "where": "Cookery room",
        "shot": None,
        "body": "A recipe book that contains the steps on how to bake red velvet cookies. The first step is missing.",
    },
    {
        "ref": "E-05",
        "title": "Bottle of Poison",
        "where": "Home Economics room",
        "shot": None,
        "body": "A bottle of poison found in the Home Economics room. The label has been scratched away.",
    },
    {
        "ref": "E-06",
        "title": "Lukas' Account",
        "where": "Witness statement",
        "shot": None,
        "body": "Param met with Lukas on the night of his death.",
    },
    {
        "ref": "E-07",
        "title": "Ezra's Account",
        "where": "Witness statement",
        "shot": None,
        "body": "Ezra found Zoe and Kirsten talking in the middle of the night.",
    },
    {
        "ref": "E-08",
        "title": "Not Yet Logged",
        "where": "Chapter 2",
        "shot": None,
        "body": "",
    },
    {
        "ref": "E-09",
        "title": "Not Yet Logged",
        "where": "Chapter 3",
        "shot": None,
        "body": "",
    },
    {
        "ref": "E-10",
        "title": "Not Yet Logged",
        "where": "Chapter 4",
        "shot": None,
        "body": "",
    },
    {
        "ref": "E-11",
        "title": "Not Yet Logged",
        "where": "Chapter 5",
        "shot": None,
        "body": "",
    },
    {
        "ref": "E-12",
        "title": "Not Yet Logged",
        "where": "Chapter 6",
        "shot": None,
        "body": "",
    },
]


## The school rules, as Monochang announced them.
define hb_rules = [
    {
        "number": "1",
        "text": "Your curfew is at 10PM every night. Please be aware that you are not allowed into other people's dorms, even if you are the same gender.",
    },
    {
        "number": "2",
        "text": "Each of you have your own dorms, matching your class number.",
    },
    {
        "number": "3",
        "text": "Students who stay out past 10PM are breaking school rules and will be punished. There is no excuse.",
    },
]

define hb_rules_unposted = "No other rule has been posted yet."


## The school layout. Floor listing only; room notes are not written yet.
define hb_floors = [
    {
        "label": "Floor 7",
        "plan": None,
        "caption": "No rooms recorded.",
        "rooms": [],
    },
    {
        "label": "Floor 6",
        "plan": None,
        "caption": "No rooms recorded.",
        "rooms": [],
    },
    {
        "label": "Floor 5",
        "plan": Transform("images/p_f5_floorplan.png", zoom=0.52),
        "caption": "Room notes have not been logged yet.",
        "rooms": [
            {"name": "Library", "note": ""},
            {"name": "Needlework room", "note": ""},
            {"name": "Art Room", "note": ""},
            {"name": "Cookery Room", "note": ""},
            {"name": "Chemistry Lab", "note": ""},
            {"name": "Biology Lab", "note": ""},
            {"name": "Physics Lab", "note": ""},
            {"name": "Music Room", "note": ""},
        ],
    },
    {
        "label": "Floor 4",
        "plan": Transform("images/p_f4_floorplan.png", zoom=0.52),
        "caption": "Room notes have not been logged yet.",
        "rooms": [
            {"name": "Chapel", "note": ""},
            {"name": "Dance Room", "note": ""},
        ],
    },
    {
        "label": "Floor 3",
        "plan": None,
        "caption": "Room notes have not been logged yet.",
        "rooms": [
            {"name": "Chapel", "note": ""},
            {"name": "Computer Room", "note": ""},
        ],
    },
    {
        "label": "Floor 2",
        "plan": None,
        "caption": "Room notes have not been logged yet.",
        "rooms": [
            {"name": "Teacher's room", "note": ""},
            {"name": "Dorms", "note": ""},
        ],
    },
    {
        "label": "Floor 1",
        "plan": None,
        "caption": "Room notes have not been logged yet.",
        "rooms": [
            {"name": "Hall", "note": ""},
            {"name": "Infirmary", "note": ""},
        ],
    },
    {
        "label": "Ground floor",
        "plan": None,
        "caption": "Room notes have not been logged yet.",
        "rooms": [
            {"name": "Hall", "note": ""},
        ],
    },
    {
        "label": "Basement",
        "plan": None,
        "caption": "Everything that escapes the school's campus is completely blocked off with a black wall.",
        "rooms": [],
    },
]
