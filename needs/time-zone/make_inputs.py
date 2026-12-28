"""Writes places as coordinates, and the time zone each one keeps. The places are real towns, so anyone can look them up."""
import json, pathlib
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

PLACES = {
    "cities": [("Tokyo", 35.6812, 139.7671, "Asia/Tokyo"), ("Kathmandu", 27.7172, 85.3240, "Asia/Kathmandu"), ("Delhi", 28.6139, 77.2090, "Asia/Kolkata"), ("St John's", 47.5615, -52.7126, "America/St_Johns"),
               ("Adelaide", -34.9285, 138.6007, "Australia/Adelaide"), ("Caracas", 10.4806, -66.9036, "America/Caracas"), ("Tehran", 35.6892, 51.3890, "Asia/Tehran"), ("Nairobi", -1.2921, 36.8219, "Africa/Nairobi"),
               ("London", 51.5072, -0.1276, "Europe/London"), ("New York", 40.7128, -74.0060, "America/New_York"), ("São Paulo", -23.5505, -46.6333, "America/Sao_Paulo"), ("Cairo", 30.0444, 31.2357, "Africa/Cairo"),
               ("Honolulu", 21.3069, -157.8583, "Pacific/Honolulu"), ("Auckland", -36.8485, 174.7633, "Pacific/Auckland"), ("Yangon", 16.8409, 96.1735, "Asia/Yangon"), ("Kabul", 34.5553, 69.2075, "Asia/Kabul"),
               ("Phoenix", 33.4484, -112.0740, "America/Phoenix"), ("Anchorage", 61.2181, -149.9003, "America/Anchorage"), ("Lagos", 6.5244, 3.3792, "Africa/Lagos"), ("Samara", 53.1959, 50.1002, "Europe/Samara")],
    "borders": [("Tornio, Finland", 65.8481, 24.1466, "Europe/Helsinki"), ("Haparanda, Sweden", 65.8355, 24.1368, "Europe/Stockholm"), ("Badajoz, Spain", 38.8794, -6.9707, "Europe/Madrid"), ("Elvas, Portugal", 38.8815, -7.1628, "Europe/Lisbon"),
                ("Narva, Estonia", 59.3772, 28.1903, "Europe/Tallinn"), ("Ivangorod, Russia", 59.3766, 28.2233, "Europe/Moscow"), ("Blagoveshchensk, Russia", 50.2907, 127.5272, "Asia/Yakutsk"), ("Heihe, China", 50.2456, 127.4886, "Asia/Shanghai"),
                ("Amritsar, India", 31.6340, 74.8723, "Asia/Kolkata"), ("Lahore, Pakistan", 31.5204, 74.3587, "Asia/Karachi"), ("Agartala, India", 23.8315, 91.2868, "Asia/Kolkata"), ("Akhaura, Bangladesh", 23.8720, 91.2060, "Asia/Dhaka"),
                ("West Wendover, Nevada", 40.7391, -114.0733, "America/Denver"), ("Wells, Nevada", 41.1116, -114.9645, "America/Los_Angeles"), ("Chattanooga, Tennessee", 35.0456, -85.3097, "America/New_York"), ("Jasper, Tennessee", 35.0742, -85.6261, "America/Chicago"),
                ("Gary, Indiana", 41.5934, -87.3464, "America/Chicago"), ("South Bend, Indiana", 41.6764, -86.2520, "America/Indiana/Indianapolis"), ("Coolangatta, Queensland", -28.1660, 153.5290, "Australia/Brisbane"), ("Tweed Heads, New South Wales", -28.1890, 153.5420, "Australia/Sydney"),
                ("Mildura, Victoria", -34.1855, 142.1625, "Australia/Melbourne"), ("Renmark, South Australia", -34.1740, 140.7470, "Australia/Adelaide")],
    "islands": [("Hanga Roa, Easter Island", -27.1500, -109.4333, "Pacific/Easter"), ("Lord Howe Island", -31.5553, 159.0770, "Australia/Lord_Howe"), ("Waitangi, Chatham Islands", -43.9535, -176.5597, "Pacific/Chatham"), ("Las Palmas, Canary Islands", 28.1235, -15.4363, "Atlantic/Canary"),
                ("Ponta Delgada, Azores", 37.7412, -25.6756, "Atlantic/Azores"), ("Key West, Florida", 24.5551, -81.7800, "America/New_York"), ("Puerto Ayora, Galápagos", -0.7402, -90.3130, "Pacific/Galapagos"), ("Tarawa, Kiribati", 1.3291, 172.9790, "Pacific/Tarawa"),
                ("Kiritimati, Kiribati", 1.9833, -157.4750, "Pacific/Kiritimati"), ("Apia, Samoa", -13.8333, -171.7667, "Pacific/Apia"), ("Pago Pago, American Samoa", -14.2781, -170.7025, "Pacific/Pago_Pago"), ("Saint-Pierre", 46.7811, -56.1764, "America/Miquelon"),
                ("Fernando de Noronha, Brazil", -3.8403, -32.4108, "America/Noronha"), ("Malé, Maldives", 4.1755, 73.5093, "Indian/Maldives"), ("Taiohae, Marquesas", -8.9110, -140.1000, "Pacific/Marquesas"), ("Norfolk Island", -29.0560, 167.9600, "Pacific/Norfolk"),
                ("Stanley, Falkland Islands", -51.6977, -57.8517, "Atlantic/Stanley"), ("Venice, Italy", 45.4343, 12.3388, "Europe/Rome")],
    "exceptions": [("Window Rock, Arizona", 35.6806, -109.0526, "America/Denver"), ("Kykotsmovi, Arizona", 35.8747, -110.6143, "America/Phoenix"), ("Holbrook, Arizona", 34.9023, -110.1582, "America/Phoenix"), ("Eucla, Western Australia", -31.6770, 128.8890, "Australia/Eucla"),
                   ("Broken Hill, New South Wales", -31.9530, 141.4530, "Australia/Broken_Hill"), ("Ceuta, Spain", 35.8894, -5.3213, "Africa/Ceuta"), ("Melilla, Spain", 35.2923, -2.9381, "Africa/Ceuta"), ("Creston, British Columbia", 49.0955, -116.5135, "America/Creston"),
                   ("Atikokan, Ontario", 48.7567, -91.6217, "America/Atikokan"), ("Blanc-Sablon, Quebec", 51.4260, -57.1310, "America/Blanc-Sablon"), ("Mary's Harbour, Labrador", 52.3130, -55.8330, "America/St_Johns"), ("Kaliningrad, Russia", 54.7104, 20.4522, "Europe/Kaliningrad")],
}
for name, rows in PLACES.items():
    (out / f"{name}.json").write_text("[\n" + ",\n".join(json.dumps([lat, lng]) for _, lat, lng, _ in rows) + "\n]\n")
(out / "truth.txt").write_text(json.dumps({n: [[p, z] for p, _, _, z in rows] for n, rows in PLACES.items()}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
