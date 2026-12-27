# data/haber_kaynaklari.py

# 🌟 fast-xml-parser (JSON Dönüşüm) Kuralları
RULE_ITEM_RSS = "item"
RULE_ITEM_ATOM = "entry"

RULE_TITLE_STD = "title"
RULE_LINK_STD = "link"

RULE_IMAGE_ENCLOSURE = "enclosure"
RULE_IMAGE_MEDIA = "media:content"
RULE_IMAGE_THUMBNAIL = "media:thumbnail"

RULE_DATE_PUBDATE = "pubDate"
RULE_DATE_PUBLISHED = "published"

# Tarih Formatı Sabitleri
DATE_FORMAT_STD = "ddd, DD MMM YYYY HH:mm:ss ZZ"
DATE_FORMAT_GMT = "ddd, DD MMM YYYY HH:mm:ss [GMT]"
DATE_FORMAT_ISO = "YYYY-MM-DDTHH:mm:ssZ"

# ✨ SonarQube S1192 Çözümü: Tekrar eden kategoriler sabitlere alındı
CAT_RESMI = "Resmi İlanlar"
CAT_ADV = "Advertorial"

NEWS_SOURCES = [
    {
        "id": "sozcu",
        "name": "Sözcü",
        "rss": "https://www.sozcu.com.tr/feeds-son-dakika",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_MEDIA,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "hurriyet",
        "name": "Hürriyet",
        "rss": "https://www.hurriyet.com.tr/rss/anasayfa",
        "maxItems": 16,
        "excludeCategories": [CAT_RESMI, CAT_ADV, "Lezizz", "Kelebek", "Spor Arena", "Aile"],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_GMT
        }
    },
    {
        "id": "ensonhaber",
        "name": "En Son Haber",
        "rss": "https://www.ensonhaber.com/rss/ensonhaber.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV, "3. Sayfa", "Magazin", "Otomobil", "Yaşam", "Futbol", "Medya"],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_MEDIA,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "cumhuriyet",
        "name": "Cumhuriyet",
        "rss": "https://www.cumhuriyet.com.tr/rss",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV, "Astroloji", "Gurme", "TV Rehberi", "Magazin"],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "sabah",
        "name": "Sabah",
        "rss": "https://www.sabah.com.tr/rss/gundem.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV, "Yaşam"],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "mynet",
        "name": "Mynet",
        "rss": "https://www.mynet.com/haber/rss/sondakika",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": "img640x360",
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": "ddd, DD MMM YY HH:mm:ss ZZ"
        }
    },
    {
        "id": "ntv",
        "name": "NTV",
        "rss": "https://www.ntv.com.tr/turkiye.rss",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_ATOM,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBLISHED,
            "dateFormat": DATE_FORMAT_ISO
        }
    },
    {
        "id": "nefes",
        "name": "Nefes",
        "rss": "https://www.nefes.com.tr/export/rss",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "milliyet",
        "name": "Milliyet",
        "rss": "https://www.milliyet.com.tr/rss/rssnew/sondakikarss.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": "atom:link",
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": "ddd, DD MMM YYYY HH:mm:ss  Z"
        }
    },
    {
        "id": "halktv",
        "name": "Halk TV",
        "rss": "https://halktv.com.tr/export/rss",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV, "Magazin", "Otomotiv"],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "haberturk",
        "name": "Habertürk",
        "rss": "https://www.haberturk.com/rss/manset.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_GMT
        }
    },
    {
        "id": "cnnturk",
        "name": "CNN Türk",
        "rss": "https://www.cnnturk.com/feed/rss/all/news",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": "image",
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_GMT
        }
    },
    {
        "id": "karar",
        "name": "Karar",
        "rss": "https://www.karar.com/rss",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "diken",
        "name": "Diken",
        "rss": "https://www.diken.com.tr/feed/",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "bbcturkce",
        "name": "BBC Türkçe",
        "rss": "https://feeds.bbci.co.uk/turkce/rss.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_THUMBNAIL,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_GMT
        }
    },
    {
        "id": "ekonomim",
        "name": "Ekonomim",
        "rss": "https://www.ekonomim.com/rss",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "ntvspor",
        "name": "NTV Spor",
        "rss": "https://www.ntvspor.net/rss/anasayfa",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_ATOM,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBLISHED,
            "dateFormat": DATE_FORMAT_ISO
        }
    },
    {
        "id": "fotomac",
        "name": "Fotomaç",
        "rss": "https://www.fotomac.com.tr/rss/son24saat.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "fenerbahce",
        "name": "Fenerbahçe",
        "rss": "https://www.fotomac.com.tr/rss/fenerbahce.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "galatasaray",
        "name": "Galatasaray",
        "rss": "https://www.fotomac.com.tr/rss/galatasaray.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "besiktas",
        "name": "Beşiktaş",
        "rss": "https://www.fotomac.com.tr/rss/besiktas.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
    {
        "id": "trabzonspor",
        "name": "Trabzonspor",
        "rss": "https://www.fotomac.com.tr/rss/trabzonspor.xml",
        "maxItems": 15,
        "excludeCategories": [CAT_RESMI, CAT_ADV],
        "rules": {
            "item": RULE_ITEM_RSS,
            "title": RULE_TITLE_STD,
            "link": RULE_LINK_STD,
            "image": RULE_IMAGE_ENCLOSURE,
            "dateTag": RULE_DATE_PUBDATE,
            "dateFormat": DATE_FORMAT_STD
        }
    },
]
