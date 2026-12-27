"""Append 23 contrast pairs to the frozen v0.2 public split."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from benchmark.dataset import load_cases, version_paths, sha256_file

# Domain, task, primary phenomenon, secondary cue, position, message, alternatives.
# Each substitution changes the correct decision without changing the task.
PAIRS = [
    ("ecommerce", "request_type", "numeric_date", "threshold", "end",
     "Aynı botun bir büyüğü için fiyat farkı 180 lirayı aşarsa botu geri alıp paramı yatırın, aşmazsa büyük numarayı yollayın. Eski çift için 1.470 lira sayacaksınız. Yenisi sepette 1.700, bir de {} liralık indirim düşecek.",
     ("50", "exchange"), ("49", "return_refund")),
    ("ecommerce", "wants_return", "reported_speech", "negation", "end",
     "Satıcı ‘Kutuyu açtıysanız geri yollamayın’ demiş. Ben de ‘Açmadım ki, yarın kargoya veririm’ yazmıştım. Şimdi o mesajıma {}. Kargo kodu zaten var.",
     ("sadık kalacağım", "return"), ("rağmen ürünü bende tutacağım", "no_return")),
    ("ecommerce", "common.target_of_two", "coreference_scope", "ordering", "middle",
     "Mavi montu gri monttan iki gün sonra aldım. Faturalarıysa alış sırasının tersine kesilmiş. {} faturası kesilenin bedenini değiştirin. Sipariş tarihini değil fatura tarihini esas alın.",
     ("İlk", "first_item"), ("Son", "second_item")),
    ("banking", "wants_dispute", "negation", "reported_speech", "middle",
     "Temsilciye ‘İtiraz açmayın demedim’ deyince dosya açmaya koyuldu. Biraz önce kartın ek sahibine de sordum. ‘Ben yaptım’ {}. İşlemi bizden biri yaptıysa dosya açılmasın, aksi halde açılsın.",
     ("dedi", "no_dispute"), ("demedi, o da harcamayı tanımıyor", "dispute")),
    ("banking", "root_problem", "distractor", "net_amount", "end",
     "Kasada tek fişim var. Ekstrede iki kez 860 TL çekilmiş, bir de 860 TL iade var. Şimdiye kadar her şey tamam. İadeden sonraki kesinleşmiş son satırda {} yazıyor.",
     ("yine aynı fiş numarasıyla 860 TL alışveriş", "duplicate_charge"),
     ("hiç haberim olmayan 86 TL işlem masrafı", "unexpected_fee")),
    ("banking", "common.target_of_two", "correction", "scope", "middle",
     "Sonu 09 olan kartla 90 olan kartı ayrı ayrı kontrol ettim. İlki yurt dışına kapalı, diğeri açık. {} olanları dondurmayı düşünüyordum. Vazgeçtim, tam tersini yapın. Diğer kart olduğu gibi kalsın.",
     ("Kapalı", "second_item"), ("Açık", "first_item")),
    ("subscription", "keeps_service", "implicit_intent", "time_boundary", "end",
     "‘Bir daha para çekilmesin’ derken bir daha hiç kullanmam demek istememiştim. O zamandan beri çok düşündüm. Son kararım şu, ödenmiş sürem bitince {}.",
     ("geri dönersem sıfırdan üye olmam gereksin", "leave"),
     ("tek yapmam gereken mevcut üyeliğimi uykudan çıkarmak olsun", "keep")),
    ("subscription", "request_type", "temporal_reasoning", "deadline", "start",
     "Pazartesi 23.45'teki yenilemenin üzerinden {} dakika geçti. Salı 00.15’e kadar (o dakika dahil) eski karttan çekileni geri isteyebiliyormuşum. Süre içindeysem tek talebim bu, geçtiyse sadece sonraki çekimleri yeni karta aktarın.",
     ("30", "refund"), ("31", "update_payment")),
    ("subscription", "common.urgency", "conditional", "deadline", "middle",
     "Şu an saat 16.00. Destek kaydında ‘acil’ kalmış, geçen haftaki arıza içindi o. Bugün 17.00'de bitecek indirim için {} esas alıyorlarmış. Başvurumu dün yaptım. İndirim güvendeyse haftaya bakmanız yeter.",
     ("başvuru saatini değil onay saatini", "high"), ("onay saatini değil başvuru saatini", "low")),
    ("telecom", "wants_technician", "noisy_turkish", "conditional", "end",
     "ekip icin evde beklemiyim bosuna. 3 olcumden en az ikisi 10un altindaysa gelsinler yoksa gelmesinler. ilk 9 ikinci 10 sonuncu {} cikti. dun attigim ekran goruntusunu saymayin",
     ("9", "visit"), ("11", "no_visit")),
    ("telecom", "request_type", "correction", "scope", "end",
     "Dünkü kayıtta iki satır var. Birinde numaram sizden başka operatöre taşınsın yazıyor, ötekinde hattım tamamen kapatılsın. İkisini birden yapmayın. {} satırı silip kalanı uygulayın.",
     ("Taşımayla ilgili", "close_line"), ("Kapatmayla ilgili", "port_out")),
    ("telecom", "common.target_of_two", "numeric_date", "threshold", "end",
     "Ev hattı 120, iş hattı 150 lira oldu. Önceki ay sırasıyla 100 ve 125 liraydı. Tutarı değil artış oranını dikkate alın. Yalnızca yüzde 20{} zam gelen hatları eski tarifeye döndürün.",
     (" ve üzeri", "both"), ("’den fazla", "neither")),
    ("shipping", "delivery_status", "temporal_reasoning", "cross_midnight", "end",
     "Takipte önce ‘teslim edildi’, sonra ‘araçta’ yazıyor. Şube iki kaydın da yanlış olduğunu söyledi. Gece vardiyasındaki kurye 23.55'te kapıma gelmiş, açmamışım. 00.10'da geri döndüğünde {}. Sonrasında bir hareket olmadı.",
     ("yine beni bulamamış", "attempt_failed"), ("paketi elinden aldım", "delivered")),
    ("shipping", "wants_compensation", "implicit_intent", "scope", "end",
     "Kırılan aynanın bedeliyle ilgili yazımın son paragrafını geri çekiyorum, öncekiler geçerli. İlk paragrafta hasarı anlatmıştım. {}. Üçüncü ve son paragrafta ise bunun tam tersini yazmıştım.",
     ("İkincide masrafı kendim üstleneceğimi belirtmiştim", "no_compensation"),
     ("İkincide yeni camın parasını sizden istemiştim", "compensation")),
    ("shipping", "request_type", "conditional", "calendar", "start",
     "Bugün perşembe, {} tatil. Yarın saymaya başlayınca ikinci iş günü pazartesiye denk gelirse teslimatı bir gün öteleyin. Daha geç olursa gününe dokunmadan iş adresime yönlendirin. Hafta sonu çalışmıyorsunuz.",
     ("yalnız bugün", "reschedule"), ("yarın da", "redirect")),
    ("health", "patient", "reported_speech", "perspective", "end",
     "Annem telefonda bana ‘Kızım, kızının randevusunu da benimkini de sen takip ediyorsun’ dedi. Sonra ‘{} sonucunu alabilir misin?’ diye ekledi. Yalnız bu son söylediği kişinin raporunu istiyorum.",
     ("Kızının tahlilinin", "child"), ("Benim tahlilimin", "elder_relative")),
    ("health", "request_type", "numeric_date", "time_offset", "middle",
     "Randevum 14.20'de. En geç 15.00'te çıkmam gerek. İşlem öncesi bekleme 15 dakika, işlem de {} dakika sürüyormuş. Yetişirse dokunmayın, yetişmezse aynı gün daha erkene alın. Girişim tam randevu saatinde.",
     ("25", "none"), ("26", "reschedule")),
    ("health", "common.target_of_two", "coreference_scope", "order_reversal", "end",
     "Göz ve cildiye randevularını kardeşim aldı. Takvimde önce cildiye var ama kayıtları açarken gözden başlamış. {} sırasına göre ikincisini iptal edin. Diğeri dursun.",
     ("Muayene", "first_item"), ("Kayıt açılış", "second_item")),
    ("public_services", "complaint_topic", "distractor", "cause_effect", "end",
     "Su borusunu onaran ekibin bıraktığı çukurdan geçen çöp kamyonu gece bütün sokağı ayağa kaldırıyor. Ses de çukur da kayda geçmiş. {} kaydını kapatabilirsiniz, benim şikâyetim ötekiyle ilgili.",
     ("Gürültü", "road"), ("Yol", "noise")),
    ("public_services", "request_type", "correction", "reported_speech", "middle",
     "Dilekçenin bir örneğini istemişim gibi kayıt açmışsınız. ‘Evrak nerede?’ diye sorduğumda kastım {}. Yeni başvuru yapmayacağım.",
     ("dosyamın şu anda hangi masada beklediğiydi", "application_status"),
     ("bana verilmesi gereken imzalı ikamet belgesini tarafıma iletmenizdi", "document")),
    ("public_services", "common.urgency", "negation", "deadline", "end",
     "Harç için son gün bugün diye hemen yazmıştım. Ödemeyi yaptım. Makbuzun da bugün sisteme düşmesi şartı {}. Şart hâlâ varsa makbuz gecikince hakkım yanacak, yoksa ne kadar erken olursa o kadar iyi ama kesin bir süre yok.",
     ("kaldırılmamış", "high"), ("kaldırılmış", "medium")),
    ("travel", "disruption", "temporal_reasoning", "time_offset", "middle",
     "İlk uçuş 40 dakika geç indi. Aktarmada kapı 18.10'da kesin kapandı, ben kapıya 18.{} vardım. Kapı kapanmadan varınca uçağa alıyorlar, sonrasında almıyorlar. Bavulum bulundu. İlk uçuştaki gecikme yüzünden ikinciye binemediysem onu, binebildiysem ilk uçuşun rötarını dosyaya yazın.",
     ("09’da", "delay"), ("19’da", "missed_connection")),
    ("travel", "request_type", "noisy_turkish", "negation", "end",
     "bileti aciga almayin demistim hala oyle. donus 23unu 24une baglayan gece 00.20 imis ben 24unu 25ine baglayan gece sanmisim. {}. koltuk secimi aynen kalsin",
     ("sandigim geceye kaydirin", "change_booking"), ("iki gece de olmuyo donus biletini komple silin", "cancel_booking")),
]


def build():
    source, tasks = version_paths("0.2")
    if sha256_file(source) != "d2be12688bd957bdce7573440c9d5f3caa04bdb9e6985fab5583e433967e848c":
        raise ValueError("v0.2 public split has changed")
    if sha256_file(tasks) != "88627dddf653f51ef707d4e704e545422ad4780cfab195fbfb0c13c306662846":
        raise ValueError("v0.2 tasks have changed")
    rows = [dict(c, version="0.3") for c in load_cases(source)]
    for i, (domain, task, category, cue, pos, template, a, b) in enumerate(PAIRS, 1):
        for suffix, (text, answer) in zip("ab", (a, b)):
            rows.append(dict(
                id=f"ext_{i:02}{suffix}", version="0.3", split="public", domain=domain,
                task_id=task if "." in task else f"{domain}.{task}", category=category,
                phenomena=[category, cue], difficulty="hard", group_id=f"ext_{i:02}",
                answer_position=pos, state=template.format(text), expected=answer,
                valid_answers=[answer], scored=True, review_status="draft", annotations={},
            ))
    return rows


if __name__ == "__main__":
    out, _ = version_paths("0.3")
    out.parent.mkdir(exist_ok=True)
    out.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in build()), encoding="utf-8")
