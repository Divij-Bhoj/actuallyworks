"""Writes a list of names and, for each way of getting a name wrong, a list of queries. The people and firms are made up."""
import json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

NAMES = ["Margaret Okonkwo", "Margarita Oconnor", "Stephen Whitfield", "Stefan Whitlock", "Catherine Beaumont", "Katarina Belmonte", "Mohammed Al-Rashid", "Mahmoud El-Rashidi", "José Fernández", "Josef Fernau",
         "Siobhán Gallagher", "Simon Galloway", "Björn Lindqvist", "Bernard Lindgren", "Nguyen Thi Lan", "Nguyen Van Long", "Aleksandra Kowalczyk", "Alexander Kowalski", "Priya Raghunathan", "Priyanka Raghavan",
         "Jonathan Smythe", "Joanna Smith", "Giuseppe Marchetti", "Giovanni Marchesi", "Elizabeth Thornbury", "Eliza Thornton", "Dmitri Volkov", "Dimitra Vlachou", "François Lefèvre", "Frances Lefebvre",
         "Harbour Lights Bakery Ltd", "Harbour View Hotel", "Northern Star Shipping Company", "North Star Plumbing", "Green Valley Dental Practice", "Greenfield Valley Farm", "Blue Heron Bookshop", "Blue Harbour Books",
         "Atlas Road Motor Repairs", "Atlas Removals", "Silver Birch Primary School", "Silver Beach Apartments", "Old Mill Garden Centre", "Old Market Gallery", "St Mary's Hospital", "St Martin's Hospice",
         "Redwood Insurance Services", "Redwater Internet Services", "Copper Kettle Tea Rooms", "Cooper & Keller Tailors"]
QUERIES = {
    "typos": {"Margret Okonkwo": 0, "Stephen Whitfeild": 2, "Cathrine Beaumnt": 4, "Mohamed Al-Rashid": 6, "Siobhan Gallager": 10, "Alexandra Kowalczik": 16, "Priya Ragunathan": 18, "Jonathon Smyth": 20, "Guiseppe Marcheti": 22, "Elizabteh Thornbury": 24,
              "Dimitri Volkhov": 26, "Harbor Lights Bakry Ltd": 30, "Nothern Star Shiping Company": 32, "Green Valey Dentall Practice": 34, "Blue Herron Bookshop": 36, "Silver Brich Primary School": 40, "Redwood Insurrance Servces": 46, "Coper Kettel Tea Rooms": 48,
              "St Marys Hosptial": 44, "Old Mil Gardn Centre": 42, "Margarita Oconor": 1, "Stefan Witlock": 3, "Katerina Belmont": 5, "Mahmud El-Rashidy": 7, "Josef Fernow": 9, "Simon Galoway": 11, "Bernhard Lindgren": 13, "Nguyen Van Logn": 15,
              "Joana Smith": 21, "Giovani Marchesi": 23, "Frances Lefevbre": 29, "Harbor View Hotell": 31},
    "order": {"Okonkwo Margaret": 0, "Whitfield, Stephen": 2, "Beaumont, Catherine": 4, "Al-Rashid Mohammed": 6, "Lan Nguyen Thi": 14, "Kowalczyk Aleksandra": 16, "Raghunathan, Priya": 18, "Smythe Jonathan": 20, "Marchetti, Giuseppe": 22, "Thornbury Elizabeth": 24,
              "Volkov, Dmitri": 26, "Bakery Harbour Lights": 30, "Shipping Company Northern Star": 32, "Dental Practice, Green Valley": 34, "Bookshop Blue Heron": 36, "Primary School Silver Birch": 40, "Oconnor Margarita": 1,
              "Whitlock, Stefan": 3, "Smith, Joanna": 21, "Hotel Harbour View": 31, "Plumbing North Star": 33, "Removals Atlas": 39, "Gallery Old Market": 43, "Internet Services Redwater": 47},
    "partial": {"Margaret A. Okonkwo": 0, "Dr Stephen Whitfield": 2, "S. Whitfield": 2, "Cath Beaumont": 4, "Mrs Priya Raghunathan": 18, "Jon Smythe": 20, "G. Marchetti": 22, "Liz Thornbury": 24, "The Harbour Lights Bakery": 30, "Harbour Lights": 30,
                "Northern Star Shipping Co.": 32, "Green Valley Dental": 34, "Blue Heron": 36, "Atlas Road Motors": 38, "Silver Birch School": 40, "Redwood Insurance": 46, "Copper Kettle": 48, "Old Mill Garden Center, York": 42,
                "M. Oconnor": 1, "Prof. Stefan Whitlock": 3, "Kat Belmonte": 5, "Josef F. Fernau": 9, "Bernie Lindgren": 13, "Alex Kowalski": 17, "Ms Joanna Smith": 21, "Eliza Thornton-Hill": 25, "Harbour View": 31, "North Star Plumbing & Heating": 33,
                "Greenfield Farm": 35, "Blue Harbour": 37, "Atlas Removals Ltd": 39, "Silver Beach": 41, "The Old Market Gallery": 43, "St Martins": 45, "Redwater Internet": 47, "Cooper and Keller": 49},
    "letters": {"jose fernandez": 8, "SIOBHAN GALLAGHER": 10, "bjorn lindqvist": 12, "Francois Lefevre": 28, "FRANÇOIS LEFÈVRE": 28, "margaret okonkwo": 0, "MOHAMMED AL RASHID": 6, "st marys hospital": 44, "BLUE HERON BOOKSHOP": 36, "Jose\u0301 Ferna\u0301ndez": 8,
                "bjoern lindqvist": 12, "copper-kettle tea-rooms": 48, "harbour lights bakery ltd.": 30, "NORTHERN STAR SHIPPING COMPANY": 32, "margarita o'connor": 1, "JOSEF FERNAU": 9, "simon galloway": 11, "nguyen-van-long": 15, "ST. MARTIN'S HOSPICE": 45, "cooper & keller tailors": 49, "frances lefebvre": 29, "KATARINA BELMONTE": 5},
}
for name, qs in QUERIES.items():
    (out / f"{name}.json").write_text(json.dumps({"names": NAMES, "queries": list(qs)}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(out / "truth.txt").write_text(json.dumps({n: [NAMES[i] for i in qs.values()] for n, qs in QUERIES.items()}, ensure_ascii=False) + "\n", encoding="utf-8")
