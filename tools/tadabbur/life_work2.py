# -*- coding: utf-8 -*-
"""Work and your job: six more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "23:51",
     "say": "O messengers, eat from what is good and lawful, and do righteous work — I know well what you do.",
     "sayAr": "يأمر الله رسله أن يأكلوا من الحلال الطيّب، وأن يعملوا الصالحات، فهو عليمٌ بكلّ ما يعملون.",
     "live": "The messengers themselves were told to eat what is good and lawful, and the command to work comes straight after it. What you earn and what you eat are part of your worship: the Prophet ﷺ described a man whose du'a goes unanswered because his food, drink and clothing came from unlawful earnings (Muslim 1015).",
     "liveAr": "أُمر الرسلُ أنفسهم أن يأكلوا من الحلال الطيّب، وجاء الأمرُ بالعمل بعده مباشرة. فما تكسبه وما تأكله جزءٌ من عبادتك: فقد وصف النبيّ ﷺ رجلًا لا يُستجاب دعاؤه لأنّ طعامه وشرابه ولباسه من كسبٍ حرام (مسلم ١٠١٥).",
     "ex": ["A salesman realises his commission depends on hiding a product's faults from customers. He starts telling the truth, earns a little less for a while, and feels his du'a is clean again.",
            "A young accountant is asked to adjust figures to hide a debt. He refuses, explains why, and starts looking for an employer whose money he can eat with a clear conscience."],
     "exAr": ["بائعٌ يدرك أنّ عمولته تقوم على إخفاء عيوب السلعة عن الزبائن. فيبدأ بقول الحقيقة، وتقلّ عمولته مدّةً، ويشعر أنّ دعاءه صار نظيفًا من جديد.",
              "محاسبٌ شابّ يُطلب منه تعديلُ الأرقام لإخفاء دَين. فيرفض، ويشرح السبب، ويبدأ بالبحث عن عملٍ يأكل منه بضميرٍ مرتاح."]},

    {"v": "56:63-64",
     "say": "Have you considered the seed you sow? Is it you who make it grow, or are We the One who makes it grow?",
     "sayAr": "انظروا إلى البذور التي تضعونها في الأرض: هل أنتم الذين تُنبتونها، أم الله هو الذي يُخرجها حيّةً من التراب؟",
     "live": "The farmer ploughs, sows and waters — that is his work, and he must do it well. But the seed splitting open in the dark is Allah's work. Do your part fully, then leave the result to Him: success is not only the sum of your effort, and failure is not only your fault.",
     "liveAr": "الفلّاحُ يحرث ويبذر ويسقي، وهذا عملُه، وعليه أن يُتقنه. لكنّ انشقاقَ البذرة في ظلمة التراب عملُ الله. فأدِّ ما عليك كاملًا، ثم اترك النتيجة له: فالنجاحُ ليس مجموعَ جهدك فقط، والإخفاقُ ليس ذنبك وحدك.",
     "ex": ["A small-business owner works hard on a product launch that sells poorly. Instead of despair or endless self-blame, he reviews what he can improve, thanks Allah, and tries again.",
            "A teacher puts her heart into a struggling student for a whole year and sees little change. She keeps planting, knowing growth is in Allah's hands — and years later the student writes to thank her."],
     "exAr": ["صاحبُ مشروعٍ صغير يجتهد في إطلاق منتجٍ جديد، فلا يُباع كما أمّل. فبدل اليأس أو لوم نفسه بلا نهاية، يراجع ما يمكن تحسينه، ويحمد الله، ويحاول من جديد.",
              "معلّمةٌ تبذل قلبها مع طالبةٍ متعثّرة سنةً كاملة، ولا ترى تغيّرًا يُذكر. فتستمرّ في الغرس، عالمةً أنّ النموّ بيد الله، وبعد سنواتٍ تكتب لها الطالبة تشكرها."]},

    {"v": "62:11",
     "say": "When they saw a trade caravan or some entertainment, they rushed off to it and left you standing. Say: what is with Allah is better than entertainment and trade, and Allah is the best of providers.",
     "sayAr": "حين رأى بعضُ الناس قافلةً تحمل البضائع، أو شيئًا من اللهو، خرجوا إليها مسرعين، وتركوا النبيّ ﷺ قائمًا يخطب. فقل لهم: الذي عند الله أعظمُ قيمةً من كلّ لهوٍ وكلّ تجارة، والله أفضلُ من يرزق.",
     "live": "Work is good, but there are moments it must not take: Jumu'ah, the prayer, the time that belongs to Allah. The caravan arrived at the worst moment, and most people left. Provision comes from the One you are standing before — not from the deal you are rushing out to.",
     "liveAr": "العملُ خير، لكنّ له أوقاتًا لا يأخذها: الجمعة، والصلاة، والوقتُ الذي لله. جاءت القافلة في أسوأ لحظة، فخرج أكثرُ الناس. والرزقُ من الذي تقف بين يديه، لا من الصفقة التي تُسرع إليها.",
     "ex": ["A shop owner's best customers often come on Friday at midday. He decides to close for Jumu'ah anyway, with a sign on the door — and finds the customers come back after the prayer.",
            "During an online work meeting that runs into the prayer time, a manager asks to pause for ten minutes to pray. The team adjusts, and it becomes normal in that office."],
     "exAr": ["صاحبُ متجرٍ يأتيه أفضلُ زبائنه غالبًا ظهرَ يوم الجمعة. فيقرّر أن يُغلق للصلاة مع ذلك، ويعلّق ورقةً على الباب، فيجد أنّ الزبائن يعودون بعد الصلاة.",
              "اجتماعُ عملٍ عن بُعد يمتدّ إلى وقت الصلاة، فيطلب مديرٌ التوقّف عشر دقائق ليصلّي. فيتكيّف الفريق، ويصير ذلك أمرًا عاديًّا في ذلك المكتب."],
     "hadith": [{
         "en": "Jabir ibn 'Abdullah said: while we were praying with the Prophet ﷺ, a caravan arrived carrying food, and people turned to it until only twelve men remained with the Prophet ﷺ — and this verse was revealed.",
         "ar": "قال جابر بن عبد الله: كنّا نصلّي مع النبيّ ﷺ، فأقبلت قافلةٌ تحمل طعامًا، فالتفت الناس إليها حتى لم يبقَ مع النبيّ ﷺ إلا اثنا عشر رجلًا، فنزلت هذه الآية.",
         "src": "Sahih al-Bukhari 936 — from Jabir ibn 'Abdullah",
         "srcAr": "صحيح البخاري ٩٣٦ — عن جابر بن عبد الله رضي الله عنهما"}]},

    {"v": "9:24",
     "say": "Say: if your fathers, sons, brothers, spouses and relatives, the wealth you have gathered, the trade you fear will decline, and the homes you love are dearer to you than Allah, His Messenger and striving in His way — then wait until Allah brings His command. Allah does not guide those who defy Him.",
     "sayAr": "قل لهم: إن صار الأهلُ، من آباءٍ وأبناءٍ وإخوةٍ وأزواجٍ وأقارب، والمالُ المجموع، والتجارةُ التي تخشون بوارها، والبيوتُ المحبوبة، أغلى عندكم من الله ورسوله والجهاد في سبيله، فانتظروا ما يقضي به الله، والله لا يوفّق الخارجين عن طاعته.",
     "live": "Nothing in this list is bad — family, money, a business, a home. The verse is about order. When a deal, a promotion or a shop's hours start pushing Allah's commands down the list, the order is wrong. Keep your work in its place: a means, not the master.",
     "liveAr": "لا شيء في هذه القائمة سيّئ: الأهل، والمال، والتجارة، والبيت. والآيةُ عن الترتيب. فإذا بدأت صفقةٌ أو ترقيةٌ أو ساعاتُ متجرٍ تدفع أوامرَ الله إلى آخر القائمة، فالترتيبُ خاطئ. فأبقِ عملك في مكانه: وسيلةً، لا سيّدًا.",
     "ex": ["A young engineer is offered a big promotion that requires drinking with clients every week. He asks for another role, explaining honestly, even though it pays less.",
            "A family business owner notices he has not prayed Fajr on time for months because he works until 2 a.m. He reorganises his hours so that his business serves his life with Allah, not the other way round."],
     "exAr": ["مهندسٌ شابّ تُعرض عليه ترقيةٌ كبيرة تتطلّب الشربَ مع العملاء كلَّ أسبوع. فيطلب دورًا آخر، ويشرح السبب بصدق، مع أنّ أجره أقلّ.",
              "صاحبُ تجارةٍ عائليّة ينتبه إلى أنّه لم يصلِّ الفجر في وقته منذ أشهر لأنّه يعمل حتى الثانية ليلًا. فيعيد ترتيب ساعاته حتى تخدم تجارتُه علاقتَه بالله، لا العكس."]},

    {"v": "35:29-30",
     "say": "Those who recite Allah's Book, establish the prayer, and spend from what We have given them, secretly and openly, hope for a trade that will never fail — so that He pays them their wages in full and gives them more from His bounty. He is Forgiving, Most Appreciative.",
     "sayAr": "الذين يقرؤون كتاب الله، ويحافظون على الصلاة، وينفقون من رزقه سرًّا وجهرًا، يرجون تجارةً لا خسارة فيها، ليعطيهم الله أجورهم كاملةً، ويضاعف لهم من عطائه، فهو غفورٌ شكور.",
     "live": "The Quran speaks of worship in the language of work: a trade, wages paid in full, a bonus from His bounty. Your job pays a salary that ends; prayer, the Quran and charity are the business that never fails. Give it your best hours, not your leftover ones.",
     "liveAr": "يتكلّم القرآن عن العبادة بلغة العمل: تجارة، وأجورٌ تُوفّى كاملة، وزيادةٌ من فضله. فوظيفتك تعطيك راتبًا ينتهي، والصلاةُ والقرآنُ والصدقة تجارةٌ لا تخسر. فأعطها أفضلَ ساعاتك، لا ما يتبقّى منها.",
     "ex": ["A busy professional who gives his best energy to work and only his tired evenings to the Quran moves his recitation to the half hour after Fajr, when his mind is fresh.",
            "A shop owner sets aside a fixed share of each month's profit as secret charity, and treats it as the most important 'investment' in his accounts."],
     "exAr": ["موظّفٌ مشغول يعطي أفضلَ طاقته لعمله، ولا يعطي القرآنَ إلا أمسياته المتعبة. فينقل قراءته إلى نصف الساعة التي بعد الفجر، حين يكون ذهنه صافيًا.",
              "صاحبُ متجرٍ يخصّص نسبةً ثابتة من ربح كلّ شهرٍ صدقةً في السرّ، ويعدّها أهمَّ استثمارٍ في حساباته."]},

    {"v": "16:14",
     "say": "He is the One who made the sea serve you, so that you eat fresh meat from it and bring out from it ornaments you wear; and you see the ships cutting through it — so that you may seek His bounty, and perhaps you will be grateful.",
     "sayAr": "سخّر الله لكم البحر: فيه سمكٌ طازجٌ تأكلونه، ولؤلؤٌ ومرجانٌ تتزيّنون به، والسفنُ تمخر عبابه، لتسعوا في طلب رزقه، وتشكروه.",
     "live": "Fishermen, divers, sailors, port workers, traders — whole industries live from one gift Allah made serve people. Whatever your trade, it rests on something He subjected to you. Do it well, and let the verse's last word be yours: gratitude.",
     "liveAr": "الصيّادون، والغوّاصون، والبحّارة، وعمّالُ الموانئ، والتجّار: صناعاتٌ كاملة تعيش من نعمةٍ واحدة سخّرها الله للناس. ومهما كانت مهنتك فهي قائمةٌ على شيءٍ سخّره لك. فأتقنها، واجعل آخرَ كلمةٍ في الآية كلمتَك: الشكر.",
     "ex": ["A fisherman who leaves before dawn says 'bismillah' as he casts his nets and 'alhamdulillah' as he pulls them in, whatever the catch.",
            "A warehouse worker who used to see his job as moving boxes starts to see it as part of how Allah's provision reaches people's homes — and works with more care."],
     "exAr": ["صيّادٌ يخرج قبل الفجر يقول: بسم الله، وهو يلقي شباكه، ويقول: الحمد لله، وهو يسحبها، مهما كان صيده.",
              "عاملٌ في مستودع كان يرى عمله نقلَ صناديق، فيبدأ يراه جزءًا من الطريق الذي يصل به رزقُ الله إلى بيوت الناس، فيعمل بعنايةٍ أكبر."]},
]

SWAPS = [
    ('tile: "Earning with your own hands, doing your job well, fair wages, honest measure, and balancing work with worship.",',
     'tile: "Earning with your own hands, doing your job well, fair wages, honest measure, lawful earnings, and keeping work in its place beside worship.",'),
    ('tileAr: "الكسب من عمل يدك، وإتقان العمل، والأجر العادل، والأمانة في الكيل، والتوازن بين العمل والعبادة.",',
     'tileAr: "الكسب من عمل يدك، وإتقان العمل، والأجر العادل، والأمانة في الكيل، والكسب الحلال، وإبقاء العمل في مكانه إلى جانب العبادة.",'),
]

if __name__ == "__main__":
    add("work", ITEMS, SWAPS)
