import telebot
from telebot.types import ReplyKeyboardMarkup, KeyboardButton
import os
from dotenv import load_dotenv
load_dotenv()
TOKEN = os.getenv("8700223749:AAGLiLp2tdaQ_fSAeD8bmEiDMDWjlZbR9uc")

bot = telebot.TeleBot(TOKEN)

rasm1 = "static/htmlrasm.png"
rasm2 = "static/cssimg.jpg"
rasm3 = "static/javascriptrasm.png"
rasm4 = "static/python.png"
rasm5 = "static/reaktjsximg.png"
rasm6 = "static/vuerasm.png"


def menu():
    markup = ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add(
        KeyboardButton("html"),
        KeyboardButton("css"),
        KeyboardButton("javacript"),
        KeyboardButton("python"),
        KeyboardButton("React.js"), 
        KeyboardButton("Vue.js")
    )
    return markup

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Qaysi dasturlash tiliga qiziqasiz?\n Qaysidur dasturlash tilini tanlang", reply_markup=menu())

@bot.message_handler(func=lambda message: True)
def handler(message):
    chat_id = message.chat.id
    if message.text == "html":
        bot.send_photo(chat_id, open(rasm1, 'rb'), "Bu htmlni rasmi")        
        bot.send_message(chat_id, "Struktura: \nHTML dasturlash tili emas, u belgilash tili hisoblanadi. U veb-saytning 'suyagi' (karkasi) vazifasini bajaradi.")
        markup = ReplyKeyboardMarkup(resize_keyboard=True)
        markup.add(
                    KeyboardButton("Html ishlashi"),
                    KeyboardButton("Html foydali tomonlari"),
                    KeyboardButton("Orqaga")
                )
        bot.send_message(chat_id, "Qo'shimcha ma'lumot uchun tugmani bosing:", reply_markup=markup)
    elif message.text == "Html ishlashi":
        bot.send_message(chat_id, "1. Kod yozish (Struktura)Siz .html formatidagi fayl ochasiz va ichiga teglardan foydalanib kod yozasiz. Masalan:<h1> — Sarlavha uchun.<p> — Matn (paragraf) uchun.<img> — Rasm joylashtirish uchun.2. Brauzer tomonidan o'qilishi (Interpretatsiya)Siz ushbu faylni brauzerda (Chrome, Firefox va h.k.) ochganingizda, brauzer kodni yuqoridan pastga qarab o'qiydi. Brauzer teglarni (masalan, <h1>) foydalanuvchiga ko'rsatmaydi, balki ularning ichidagi ma'lumotni qanday formatda chiqarish kerakligini tushunadi.3. Vizual ko'rinish (Rendering)Brauzer HTML kodini tahlil qilib bo'lgach, uni vizual ko'rinishga o'tkazadi:<h1>Salom</h1> kodi brauzerda katta va qora harflardagi matn bo'lib ko'rinadi.<img src='rasm.jpg'> kodi o'rnida esa haqiqiy rasm paydo bo'ladi.Xulosa qilib aytganda: HTML veb-saytning suyagi (karkasi) hisoblanadi. U brauzerga (bu yerda matn bo'lsin, bu yerda esa tugma bo'lsin) deb buyruq beradi.")
    elif message.text == "Html foydali tomonlari":
        bot.send_message(chat_id, "Veb-saytlar asosi: Internetdagi har qanday sahifaning 'skeleti' HTMLdan iborat. Usiz brauzerda ma'lumotni tartibli ko'rsatib bo'lmaydi.O'rganish va foydalanish oson: Dasturlashni boshlovchilar uchun eng sodda til. Kodingizni yozish uchun oddiy matn tahrirlovchisi, ko'rish uchun esa brauzer kifoya.Barcha qurilmalarga moslik: HTML kodlari telefon, planshet va kompyuterlarda birdek ishlaydi. Barcha zamonaviy brauzerlar uni qo'llab-quvvatlaydi.SEO (Qidiruvga moslik): To'g'ri yozilgan HTML teglari orqali Google kabi tizimlar saytingizni oson topadi va yuqori o'rinlarga chiqaradi.Multimedia imkoniyatlari: HTML5 versiyasi orqali saytga video, audio va xaritalarni hech qanday qo'shimcha dasturlarsiz joylashtirish mumkin.Keng integratsiya: U CSS (dizayn) va JavaScript (harakat) bilan mukammal bog'lanib, professional sayt yaratish imkonini beradi.")         

    if message.text == "Vue.js":
        bot.send_photo(chat_id, open(rasm6, 'rb'), "Bu Vue.jsni rasmi")
        markup.add(
            KeyboardButton("Vue.js ishlashi"),
            KeyboardButton("Vue.js foydali tomonlari"),
            KeyboardButton("Orqaga")
        )
        bot.send_message(chat_id, "Tushuncha:\n Vue — bu soddalik va kuchli samaradorlikni birlashtirgan progressiv freymvork. U yangi o'rganuvchilar uchun qulayligi va moslashuvchanligi bilan ajralib turadi.")
    elif message.text == "Vue.js ishlashi":
        bot.send_message(chat_id, "Ishlash mexanizmi:\n Vue 'reaktivlik' tizimi asosida ishlaydi. Siz kodda biror o'zgaruvchini o'zgartirsangiz, Vue darhol buni sezadi va sahifadagi tegishli joyni avtomatik yangilaydi. U HTML, CSS va JS-ni bitta faylda (.vue fayllar) jamlashni targ'ib qiladi, bu esa loyiha tuzilishini juda tushunarli qiladi. U ham Virtual DOM-dan foydalanadi, lekin ichki optimizatsiyasi juda yengil.")
    elif message.text == "Vue.js foydali tomonlari":
        bot.send_message(chat_id, "Foydali tomonlari:\n Vue-ning o'rganish darajasi juda past — siz HTML va JS-ni bilsangiz, bir necha kunda ish boshlashingiz mumkin. U juda kichik hajmga ega, bu esa saytning tez yuklanishiga yordam beradi. Shuningdek, u loyihaga qisman (faqat bir qismiga) qo'shish uchun ham, to'liq ilovalar yaratish uchun ham birdek mos keladi.") 


    if message.text == "javacript":
        bot.send_photo(chat_id, open(rasm3, 'rb'), "bu Javacriptni rasmi")
        markup.add(
            KeyboardButton("Javacript'ni ishlashi"),
            KeyboardButton("Javacript'ni foydali tomonlari"),
            KeyboardButton("Orqaga")
        )
        bot.send_message(chat_id, "Tushuncha:\n JavaScript — veb-sahifalarga 'aql' va 'harakat' beruvchi dunyodagi eng ommabop dasturlash tili. Agar HTML tana, CSS kiyim bo'lsa, JS — bu asab tizimi va mushaklar harakatidir.")
    elif message.text == "Javacript'ni ishlashi":
        bot.send_message(chat_id, "Ishlash mexanizmi:\n JS asosan brauzerning ichidagi maxsus dvigatellarda (masalan, Chromedagi V8) ishlaydi. U DOM (Document Object Model) bilan muloqot qiladi — ya'ni sahifadagi har bir elementni dasturiy obyekt sifatida ko'radi va ularni real vaqtda o'zgartira oladi. JS asinxron ishlay oladi (AJAX/Fetch), bu esa sahifani qayta yuklamasdan turib, serverdan ma'lumot olish va yangilash imkonini beradi.")
    elif message.text == "Javacript'ni foydali tomonlari":
        bot.send_message(chat_id, "Foydali tomonlari:\n JS ekotizimi juda ulkan. U orqali nafaqat veb-saytlar, balki mobil ilovalar (React Native), desktop dasturlar (Electron) va hatto server (Node.js) qismini ham yozish mumkin. Uning kutubxonalari har qanday murakkablikdagi masalani (grafikalar, o'yinlar, murakkab formalar) tezda hal qilishga yordam beradi.")


    if message.text == "python":
        bot.send_photo(chat_id, open(rasm4, 'rb'), "Bu Pythonni rasmi")
        markup.add(
            KeyboardButton("Python'ni ishlashi"),
            KeyboardButton("Python'ni foydali tomonlari"),
            KeyboardButton("Orqaga")
        )
        bot.send_message(chat_id, "Tushuncha:\n Python — bu maksimal darajada inson tiliga yaqinlashtirilgan, yuqori darajadagi universal dasturlash tili. U 'hammasi kiritilgan' (batteries included) falsafasi bilan mashhur.")
    elif message.text == "Python'ni ishlashi":
        bot.send_message(chat_id, "Ishlash mexanizmi:\n Python interpretatsiya qilinadigan til bo'lib, kod yozilgan zahoti maxsus 'Interpreter' orqali kompyuter tushunadigan byte-kodga aylantiriladi va bajariladi. U statik emas, balki dinamik tiplangan tildir, ya'ni o'zgaruvchilarga tur (son yoki matn) berish shart emas, buni Python o'zi tushunadi. U xotira bilan ishlashni (Garbage Collection) avtomatlashtirgan.")
    elif message.text == "Python'ni foydali tomonlari":
        bot.send_message(chat_id, "Foydali tomonlari:\n Python — bugungi kunda Sun'iy Intelekt va Ma'lumotlar tahlili (Data Science) sohasining mutloq yetakchisi. Uning sintaksisi juda toza, bu esa dasturchilarga kod yozishda emas, muammoni hal qilishda diqqatni jamlashga imkon beradi. Django va Flask kabi freymvorklar orqali juda kuchli va xavfsiz backend tizimlarini tezda yaratish mumkin.")


    if message.text == "React.js":
        bot.send_photo(chat_id, open(rasm5, 'rb'), "Bu React.jsni rasmi")
        markup.add(
            KeyboardButton("React.js'ni ishlashi"),
            KeyboardButton("React.js'ni foydali tomonlari"),
            KeyboardButton("Orqaga")
        )
        bot.send_message(chat_id, "Tushuncha:\n React — bu foydalanuvchi interfeyslarini deklarativ usulda qurish uchun mo‘ljallangan JavaScript kutubxonasi. U SPA (Single Page Application) — bir sahifali ilovalar yaratishda inqilob qildi.")
    elif message.text == "React.js'ni ishlashi":
        bot.send_message(chat_id, "Ishlash mexanizmi:\n React-ning yuragi — Virtual DOM. An'anaviy usulda brauzer elementni o'zgartirish uchun butun sahifani qayta chizadi. React esa o'zgarishni avval xotiradagi 'virtual' nusxada hisoblaydi va faqat o'zgargan kichik bo'lakni (komponentni) haqiqiy ekranda yangilaydi. Ma'lumotlar oqimi bir tomonlama (one-way data binding) bo'lib, bu kodni bashorat qilinadigan va xatosiz qiladi.")
    elif message.text == "React.js'ni foydali tomonlari":
        bot.send_message(chat_id, "Foydali tomonlari:\n Komponentlarga asoslangan yondashuv kodni bo'laklarga bo'lib, jamoa bo'lib ishlashni osonlashtiradi. React-da yozilgan kod juda unumdor va tez ishlaydi. Dunyo bo'ylab eng ko'p ish o'rinlari aynan React dasturchilari uchun mavjud, chunki uning hamjamiyati va tayyor yechimlari (library) juda ko'p.")


    if message.text == "css":
        bot.send_photo(chat_id, open(rasm2, 'rb'), "Bu cssni rasmi")
        markup.add(
            KeyboardButton("css'ni ishlashi"),
            KeyboardButton("css'ni foydali tomonlari"),
            KeyboardButton("Orqaga")
        )
        bot.send_message(chat_id, "Tushuncha: CSS — bu faqatgina rang berish vositasi emas, balki veb-sahifaning arxitektura dizaynini boshqaruvchi tildir. U HTML tomonidan yaratilgan strukturaning vizual qobig‘ini va foydalanuvchi tajribasini (UX) belgilaydi")
    elif message.text == "css'ni ishlashi":
        bot.send_message(chat_id, "Ishlash mexanizmi:\n Brauzer HTML faylni o‘qiyotganda, unga bog‘langan CSS qoidalarini ham yuklaydi. CSS 'Kaskadlash' tamoyili asosida ishlaydi, ya’ni qoidalar yuqoridan pastga qarab ustuvorlik asosida qo‘llaniladi. U elementlarning joylashuvini (Box Model), moslashuvchanligini (Flexbox va Grid) va hatto murakkab animatsiyalarni ham boshqaradi. Brauzerning renderlash dvigateli ushbu qoidalarni hisoblab chiqib, piksellarni ekranda aks ettiradi.")
    elif message.text == "css'ni foydali tomonlari":
        bot.send_message(chat_id, "Foydali tomonlari:\n Eng katta foydasi — kodning qayta ishlatilishi. Bitta CSS fayli orqali minglab sahifalarning dizaynini bir soniyada o‘zgartirish mumkin. Shuningdek, u sayt yuklanish tezligini oshiradi, chunki dizayn qoidalari alohida keshlanadi. Zamonaviy CSS o'zgaruvchilar va hisoblash funksiyalarini qo'llab-quvvatlaydi, bu esa dizaynerlarga dasturlash elementlarini qo'shish imkonini beradi.")
    elif message.text == "Orqaga":
        bot.send_message(chat_id, "Yana boshqa dasturlash tillarni sinab ko'ring", reply_markup=menu())

bot.polling()
