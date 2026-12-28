"""Writes four lists of texts, and truth.json with each text's language. We wrote the sentences for this test, so no tool learned from them."""
import json, pathlib, unicodedata
out = pathlib.Path(__file__).parent / "inputs"; out.mkdir(exist_ok=True)

# language: (two everyday sentences, "where is the station" or something as short)
TEXTS = {
    "ar": ("تفتح المكتبة أبوابها في التاسعة صباحا، لكنها تبقى مغلقة يوم الأحد. أحضر بطاقتك إذا أردت استعارة كتاب.", "أين المحطة؟"),
    "bg": ("Библиотеката отваря в девет сутринта, но в неделя е затворена. Вземете картата си, ако искате да заемете книга.", "Къде е гарата?"),
    "bn": ("গ্রন্থাগার সকাল নয়টায় খোলে, কিন্তু রবিবার বন্ধ থাকে। বই ধার নিতে চাইলে আপনার কার্ড সঙ্গে আনুন।", "স্টেশন কোথায়?"),
    "cs": ("Knihovna otevírá v devět hodin, ale v neděli je zavřeno. Pokud si chcete půjčit knihu, přineste si průkaz.", "Kde je nádraží?"),
    "da": ("Biblioteket åbner klokken ni, men om søndagen er der lukket. Tag dit kort med, hvis du vil låne en bog.", "Hvor er stationen henne?"),
    "de": ("Die Bibliothek öffnet um neun Uhr, aber sonntags bleibt sie geschlossen. Bringen Sie Ihren Ausweis mit, wenn Sie ein Buch leihen möchten.", "Wo ist der Bahnhof?"),
    "el": ("Η βιβλιοθήκη ανοίγει στις εννέα, αλλά την Κυριακή μένει κλειστή. Φέρτε την κάρτα σας αν θέλετε να δανειστείτε ένα βιβλίο.", "Πού είναι ο σταθμός;"),
    "en": ("The library opens at nine, but on Sundays it stays closed. Bring your card if you would like to borrow a book.", "Where is the station?"),
    "es": ("La biblioteca abre a las nueve, pero los domingos permanece cerrada. Traiga su tarjeta si quiere llevarse un libro.", "¿Dónde está la estación?"),
    "et": ("Raamatukogu avatakse kell üheksa, kuid pühapäeval on see suletud. Võtke kaart kaasa, kui soovite raamatut laenutada.", "Kus on raudteejaam?"),
    "fa": ("کتابخانه ساعت نه صبح باز می‌شود، اما روزهای جمعه بسته است. اگر می‌خواهید کتابی امانت بگیرید، کارت خود را بیاورید.", "ایستگاه کجاست؟"),
    "fi": ("Kirjasto avataan yhdeksältä, mutta sunnuntaisin se on suljettu. Ota korttisi mukaan, jos haluat lainata kirjan.", "Missä asema on?"),
    "fr": ("La bibliothèque ouvre à neuf heures, mais elle reste fermée le dimanche. Apportez votre carte si vous voulez emprunter un livre.", "Où est la gare ?"),
    "he": ("הספרייה נפתחת בתשע בבוקר, אבל בשבת היא סגורה. הביאו את הכרטיס שלכם אם אתם רוצים לשאול ספר.", "איפה התחנה?"),
    "hi": ("पुस्तकालय सुबह नौ बजे खुलता है, लेकिन रविवार को बंद रहता है। अगर आप किताब लेना चाहते हैं तो अपना कार्ड साथ लाइए।", "स्टेशन कहाँ है?"),
    "hu": ("A könyvtár kilenckor nyit, de vasárnap zárva van. Hozza magával a kártyáját, ha könyvet szeretne kölcsönözni.", "Hol van az állomás?"),
    "it": ("La biblioteca apre alle nove, ma la domenica rimane chiusa. Porti la sua tessera se vuole prendere in prestito un libro.", "Dov'è la stazione?"),
    "ja": ("図書館は九時に開きますが、日曜日は休みです。本を借りたい方はカードをお持ちください。", "駅はどこですか？"),
    "ko": ("도서관은 아홉 시에 문을 열지만 일요일에는 쉽니다. 책을 빌리고 싶으시면 카드를 가져오세요.", "역이 어디예요?"),
    "lt": ("Biblioteka atidaroma devintą valandą, bet sekmadieniais ji uždaryta. Atsineškite savo kortelę, jei norite pasiskolinti knygą.", "Kur yra stotis?"),
    "lv": ("Bibliotēka tiek atvērta deviņos, bet svētdienās tā ir slēgta. Paņemiet līdzi savu karti, ja vēlaties aizņemties grāmatu.", "Kur ir stacija?"),
    "nl": ("De bibliotheek gaat om negen uur open, maar op zondag blijft zij gesloten. Neem uw pas mee als u een boek wilt lenen.", "Waar is het station?"),
    "no": ("Biblioteket åpner klokka ni, men på søndager er det stengt. Ta med deg kortet ditt hvis du vil låne en bok.", "Hvor er togstasjonen?"),
    "pl": ("Biblioteka jest otwierana o dziewiątej, ale w niedziele pozostaje zamknięta. Proszę przynieść kartę, jeśli chce pan wypożyczyć książkę.", "Gdzie jest dworzec?"),
    "pt": ("A biblioteca abre às nove, mas aos domingos fica fechada. Traga o seu cartão se quiser levar um livro emprestado.", "Onde fica a estação?"),
    "ro": ("Biblioteca se deschide la ora nouă, dar duminica rămâne închisă. Aduceți cardul dacă doriți să împrumutați o carte.", "Unde este gara?"),
    "ru": ("Библиотека открывается в девять часов, но по воскресеньям она закрыта. Возьмите с собой билет, если хотите взять книгу.", "Где находится вокзал?"),
    "sk": ("Knižnica sa otvára o deviatej, ale v nedeľu zostáva zatvorená. Ak si chcete požičať knihu, prineste si preukaz.", "Kde je stanica?"),
    "sv": ("Biblioteket öppnar klockan nio, men på söndagar är det stängt. Ta med ditt kort om du vill låna en bok.", "Var ligger stationen?"),
    "ta": ("நூலகம் காலை ஒன்பது மணிக்குத் திறக்கும், ஆனால் ஞாயிற்றுக்கிழமை மூடியிருக்கும். புத்தகம் வாங்க விரும்பினால் உங்கள் அட்டையைக் கொண்டு வாருங்கள்.", "நிலையம் எங்கே?"),
    "th": ("ห้องสมุดเปิดเวลาเก้าโมงเช้า แต่ปิดในวันอาทิตย์ กรุณานำบัตรมาด้วยหากต้องการยืมหนังสือ", "สถานีอยู่ที่ไหน"),
    "tr": ("Kütüphane saat dokuzda açılıyor, ancak pazar günleri kapalı kalıyor. Kitap ödünç almak isterseniz kartınızı yanınızda getirin.", "İstasyon nerede?"),
    "uk": ("Бібліотека відчиняється о дев'ятій годині, але в неділю вона зачинена. Візьміть із собою квиток, якщо хочете взяти книжку.", "Де знаходиться вокзал?"),
    "ur": ("کتب خانہ صبح نو بجے کھلتا ہے لیکن اتوار کو بند رہتا ہے۔ اگر آپ کتاب لینا چاہتے ہیں تو اپنا کارڈ ساتھ لائیں۔", "اسٹیشن کہاں ہے؟"),
    "vi": ("Thư viện mở cửa lúc chín giờ sáng nhưng đóng cửa vào chủ nhật. Hãy mang theo thẻ nếu bạn muốn mượn sách.", "Nhà ga ở đâu?"),
    "zh": ("图书馆早上九点开门，但是星期天不开放。如果您想借书，请带上您的借书证。", "车站在哪里？"),
}
# Two sentences each, from languages that are easy to take for one another
CLOSE = {
    "da": ["Jeg kan ikke finde mine nøgler, og bussen kører om lidt.", "Vil du have noget at drikke, mens vi venter på maden?"],
    "no": ["Jeg finner ikke nøklene mine, og bussen går snart.", "Vil du ha noe å drikke mens vi venter på maten?"],
    "sv": ["Jag hittar inte mina nycklar och bussen går snart.", "Vill du ha något att dricka medan vi väntar på maten?"],
    "cs": ["Nemůžu najít klíče a autobus za chvíli odjíždí.", "Dáte si něco k pití, než přinesou jídlo?"],
    "sk": ["Neviem nájsť kľúče a autobus o chvíľu odchádza.", "Dáte si niečo na pitie, kým prinesú jedlo?"],
    "es": ["No encuentro las llaves y el autobús sale dentro de poco.", "¿Quieres beber algo mientras esperamos la comida?"],
    "pt": ["Não encontro as chaves e o ônibus sai daqui a pouco.", "Você quer beber alguma coisa enquanto esperamos a comida?"],
    "it": ["Non trovo le chiavi e l'autobus parte tra poco.", "Vuoi bere qualcosa mentre aspettiamo il pranzo?"],
    "ru": ["Не могу найти ключи, а автобус скоро уезжает.", "Хочешь что-нибудь выпить, пока мы ждём еду?"],
    "uk": ["Не можу знайти ключі, а автобус скоро від'їжджає.", "Хочеш чогось випити, поки ми чекаємо на їжу?"],
    "bg": ["Не мога да намеря ключовете, а автобусът тръгва скоро.", "Искаш ли да пийнеш нещо, докато чакаме храната?"],
    "ar": ["لا أجد مفاتيحي والحافلة ستنطلق بعد قليل.", "هل تريد أن تشرب شيئا ونحن ننتظر الطعام؟"],
    "fa": ["کلیدهایم را پیدا نمی‌کنم و اتوبوس تا چند دقیقه دیگر می‌رود.", "می‌خواهی تا غذا آماده شود چیزی بنوشی؟"],
    "ur": ["مجھے اپنی چابیاں نہیں مل رہیں اور بس تھوڑی دیر میں نکلنے والی ہے۔", "کیا آپ کھانے کے انتظار میں کچھ پینا چاہیں گے؟"],
}


def capitals(lang, s):
    """Turkish has its own capital for i, and Greek leaves its accents off in capitals."""
    s = (s.replace("i", "İ") if lang == "tr" else s).upper()
    return "".join(c for c in unicodedata.normalize("NFD", s) if c != "\u0301") if lang == "el" else s


def first(s):
    return next(s[:i] for i, c in enumerate(s) if c in ".。।۔") if any(c in s for c in ".。।۔") else s


lists = {"sentences": [(k, v[0]) for k, v in TEXTS.items()], "short": [(k, v[1]) for k, v in TEXTS.items()],
         "messy": [(k, f"@anna_k {capitals(k, first(v[0]))}!!! 😀 https://example.com/watch?v=3fK9 #4521") for k, v in TEXTS.items()],
         "close": [(k, s) for i in (0, 1) for k, v in CLOSE.items() for s in [v[i]]]}
for name, rows in lists.items():
    (out / f"{name}.json").write_text(json.dumps([t for _, t in rows], ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
(out / "truth.txt").write_text(json.dumps({n: [k for k, _ in rows] for n, rows in lists.items()}) + "\n", encoding="utf-8")
