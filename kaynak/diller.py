"""En çok konuşulan diller ve selamlaşmaları.
Sıra: Nationalencyklopedin ilk 100 + sonraki büyük diller; selamlar: Wiktionary.
Kendine ait, doğrulanabilir bir selamı bulunamayan diller atlanıp sıradaki alındı."""
A="NotoSansArabic"; D="NotoSansDevanagari"; B="NotoSansBengali"; S="NotoSansSC"; L="NotoSans"
DILLER=[("Mandarin","你好",S),("İspanyolca","¡Hola!",L),("İngilizce","Hello",L),("Hintçe","नमस्ते",D),("Arapça","مرحبا",A),
("Portekizce","Olá",L),("Bengalce","নমস্কার",B),("Rusça","Привет",L),("Japonca","こんにちは",S),("Pencapça","ਸਤਿ ਸ਼੍ਰੀ ਅਕਾਲ","NotoSansGurmukhi"),
("Almanca","Hallo",L),("Cavaca","Sugeng siang",L),("Wu","儂好",S),("Malayca","Apa khabar",L),("Telugu","నమస్కారం","NotoSansTelugu"),
("Vietnamca","Xin chào",L),("Korece","안녕하세요","NotoSansKR"),("Fransızca","Bonjour",L),("Marathi","नमस्कार",D),("Tamilce","வணக்கம்","NotoSansTamil"),
("Urduca","السلام علیکم",A),("Türkçe","Merhaba",L),("İtalyanca","Ciao",L),("Kantonca","哈佬",S),("Tayca","สวัสดี","NotoSansThai"),
("Guceratça","નમસ્તે","NotoSansGujarati"),("Güney Min","汝好",S),("Farsça","درود",A),("Lehçe","Cześć",L),("Peştuca","سلام",A),
("Kannada","ನಮಸ್ಕಾರ","NotoSansKannada"),("Malayalam","നമസ്കാരം","NotoSansMalayalam"),("Sundaca","Sampurasun",L),("Hausa","Sannu",L),("Odia","ନମସ୍କାର","NotoSansOriya"),
("Birmanca","မင်္ဂလာပါ","NotoSansMyanmar"),("Ukraynaca","Привіт",L),("Bhojpuri","प्रणाम",D),("Tagalogca","Kumusta",L),("Yoruba","Pẹ̀lẹ́",L),
("Özbekçe","Salom",L),("Sindhi","هيلو",A),("Amharca","ሰላም","NotoSansEthiopic"),("Romence","Bună",L),("Oromo","Akkam",L),
("İgbo","Kèdu",L),("Azerbaycanca","Salam",L),("Cebuano","Maayong adlaw",L),("Felemenkçe","Hoi",L),("Kürtçe","Silav",L),
("Sırp-Hırvatça","Zdravo",L),("Malgaşça","Salama",L),("Nepalce","नमस्कार",D),("Seylanca","ආයුබෝවන්","NotoSansSinhala"),("Zhuang","Mwngz ndei",L),
("Kmerce","សួស្តី","NotoSansKhmer"),("Türkmence","Salam",L),("Assamca","নমস্কাৰ",B),("Somalice","Ma nabad baa",L),("Macarca","Szia",L),
("Yunanca","Γεια σου",L),("Chewa","Moni",L),("Akanca","Maaha",L),("Kazakça","Сәлем",L),("Zuluca","Sawubona",L),
("Çekçe","Ahoj",L),("Kinyarwanda","Muraho",L),("Haiti Kreyolu","Bonjou",L),("İlokano","Naimbag nga aldaw",L),("Keçuva","Allin p'unchay",L),
("İsveççe","Hej",L),("Hmong","Nyob zoo",L),("Şona","Mhoro",L),("Uygurca","ياخشىمۇسىز",A),("Xhosa","Molo",L),
("Belarusça","Вітаю",L),("Svahili","Jambo",L),("Endonezce","Halo",L),("Afrikaanca","Goeiedag",L),("İbranice","שלום","NotoSansHebrew"),
("Bulgarca","Здравей",L),("Katalanca","Bon dia",L),("Danca","Goddag",L),("Fince","Terve",L),("Norveççe","Hei",L),
("Slovakça","Dobrý deň",L),("Tatarca","Сәлам",L),("Ermenice","Բարև","NotoSansArmenian"),("Gürcüce","გამარჯობა","NotoSansGeorgian"),("Arnavutça","Përshëndetje",L),
("Laoca","ສະບາຍດີ","NotoSansLao"),("Kırgızca","Салам",L),("Tacikçe","Салом",L),("Tsvana","Dumela",L),("Tigrinya","ሰላም","NotoSansEthiopic"),
("Bambara","I ni ce",L),("Santali","ᱡᱚᱦᱟᱨ","NotoSansOlChiki"),("Moğolca","Сайн уу",L),("Litvanca","Labas",L),("Tibetçe","བཀྲ་ཤིས་བདེ་ལེགས","NotoSerifTibetan")]
assert len(DILLER)==100 and len({d[0] for d in DILLER})==100, len(DILLER)
