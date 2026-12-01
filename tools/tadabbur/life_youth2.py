# -*- coding: utf-8 -*-
"""Young people: six more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "85:4-8",
     "say": "Destroyed were the people of the trench — the fire full of fuel — as they sat over it, watching what they did to the believers. They held nothing against them except that they believed in Allah, the Almighty, the Praiseworthy.",
     "sayAr": "هلك أصحابُ الأخدود الذين أشعلوا نارًا عظيمةً كثيرةَ الوقود، وجلسوا حولها يشهدون ما يفعلونه بالمؤمنين. وما كرهوا منهم شيئًا إلا أنّهم آمنوا بالله العزيز الحميد.",
     "live": "Many commentators connect these verses with the story the Prophet ﷺ told of a boy sent to learn magic from a king's sorcerer, who found a monk on the way and chose faith. A young person's faith can change a whole people. Do not think you are too young for your choices to matter.",
     "liveAr": "ربط كثيرٌ من المفسّرين هذه الآيات بالقصّة التي حكاها النبيّ ﷺ عن غلامٍ أُرسل ليتعلّم السحرَ من ساحر الملك، فلقي في طريقه راهبًا، واختار الإيمان. فإيمانُ شابٍّ واحد قد يغيّر قومًا كاملين. فلا تظنّ أنّك أصغرُ من أن تكون لاختياراتك قيمة.",
     "ex": ["A sixteen-year-old is the only one in his class who prays. He keeps praying quietly at lunch, and by the end of the year three classmates have asked to join him.",
            "A young woman is told by her friends that wearing hijab will ruin her future. She keeps it with confidence and kindness — and years later a younger cousin tells her it was her example that gave her courage."],
     "exAr": ["شابٌّ في السادسة عشرة هو الوحيد في صفّه الذي يصلّي. فيستمرّ في صلاته بهدوءٍ وقت الغداء، وفي آخر السنة يطلب ثلاثةٌ من زملائه أن يصلّوا معه.",
              "شابّةٌ تقول لها صديقاتها إنّ الحجاب سيُفسد مستقبلها. فتحافظ عليه بثقةٍ ولطف، وبعد سنواتٍ تخبرها ابنةُ عمّها الصغرى أنّ قدوتها هي التي أعطتها الشجاعة."],
     "hadith": [{
         "en": "The Prophet ﷺ told of a king whose old sorcerer asked for a boy to teach. On his way the boy sat with a monk and came to believe. When the king could not kill him, the boy told him: gather the people, and shoot me saying 'In the name of Allah, the Lord of the boy'. The king did, the boy died — and the people said: we believe in the Lord of the boy.",
         "ar": "حكى النبيّ ﷺ عن ملكٍ طلب ساحرُه العجوز غلامًا يعلّمه، فكان الغلامُ يجلس في طريقه إلى راهبٍ حتى آمن. فحين عجز الملكُ عن قتله قال له الغلام: اجمع الناس، وارمني قائلًا: باسم الله ربّ الغلام. ففعل، فمات الغلام، فقال الناس: «آمنا برب الغلام».",
         "src": "Sahih Muslim 3005 — from Suhayb",
         "srcAr": "صحيح مسلم ٣٠٠٥ — عن صهيب رضي الله عنه"}]},

    {"v": "12:22",
     "say": "When Yusuf reached his full strength, Allah gave him sound judgement and knowledge — and that is how He rewards those who do good.",
     "sayAr": "حين بلغ يوسفُ تمامَ قوّته وشبابه، أعطاه الله حكمةً وفهمًا وعلمًا، وكذلك يكافئ الله من يُحسنون.",
     "live": "This verse comes right before Yusuf's great temptation (12:23). The wisdom that saved him was given in his youth, as a reward for doing good. Spend your young years on knowledge and good deeds — they are what you will stand on when the test comes.",
     "liveAr": "تأتي هذه الآية قبل فتنة يوسف الكبرى مباشرة (١٢: ٢٣). فالحكمة التي نجّته أُعطيها في شبابه، جزاءً على إحسانه. فاجعل سنواتِ شبابك للعلم والعمل الصالح، فهما ما ستقف عليه حين يأتي الامتحان.",
     "ex": ["A university student joins a weekly Quran circle and a volunteering group alongside his studies. When pressure to cheat in exams comes, he finds he already knows where he stands.",
            "A young woman spends part of her summer learning the meanings of the surahs she prays with. Later, in a difficult workplace, those verses are what keep her steady."],
     "exAr": ["طالبٌ جامعيّ ينضمّ إلى حلقة قرآنٍ أسبوعيّة وإلى فريقٍ تطوّعيّ إلى جانب دراسته. فحين يأتيه الضغطُ للغشّ في الامتحانات يجد أنّه يعرف موقفه مسبقًا.",
              "شابّةٌ تقضي جزءًا من صيفها في تعلّم معاني السور التي تصلّي بها. وبعد ذلك، في بيئة عملٍ صعبة، تكون تلك الآيات هي التي تثبّتها."],
     "hadith": [{
         "en": "The Prophet ﷺ said: “Seven will be shaded by Allah in His shade on the day when there is no shade but His” — and among them he named “a young man who grew up in the worship of his Lord.”",
         "ar": "قال النبيّ ﷺ: «سبعة يظلهم الله في ظله يوم لا ظل إلا ظله»، وذكر منهم: «وشاب نشأ في عبادة ربه».",
         "src": "Sahih al-Bukhari 660 and Sahih Muslim 1031 — from Abu Hurayrah",
         "srcAr": "صحيح البخاري ٦٦٠ وصحيح مسلم ١٠٣١ — عن أبي هريرة رضي الله عنه"}]},

    {"v": "4:6",
     "say": "Test the orphans until they reach the age of marriage; then, if you find sound judgement in them, hand over their property to them — and do not eat it up hastily before they grow up.",
     "sayAr": "اختبروا اليتامى حتى يبلغوا سنَّ الزواج، فإن رأيتم فيهم حسنَ التصرّف فأعطوهم أموالهم، ولا تسرعوا في إنفاقها قبل أن يكبروا.",
     "live": "Maturity in the Quran is not only an age; it is rushd — sound judgement that has been tested. Young people earn trust by showing it in small things. And those raising young people should give them real responsibilities step by step, rather than nothing and then everything at once.",
     "liveAr": "الرشدُ في القرآن ليس سنًّا فقط، بل حسنُ تصرّفٍ مُختبَر. والشابّ يكسب الثقة بإظهاره في الأمور الصغيرة. ومن يربّي الشباب فليعطهم مسؤوليّاتٍ حقيقيّةً خطوةً بعد خطوة، لا شيءَ ثم كلَّ شيءٍ دفعةً واحدة.",
     "ex": ["A father lets his fifteen-year-old manage the family's grocery budget for a month. The boy makes mistakes, learns from them, and by eighteen handles money better than many adults.",
            "A young man wants his parents to trust him with the car. Instead of arguing, he spends months being on time, honest about where he goes, and careful with what he already has."],
     "exAr": ["أبٌ يترك لابنه ذي الخمسة عشر عامًا إدارةَ ميزانيّة البيت للطعام شهرًا. فيخطئ الولد ويتعلّم، وحين يبلغ الثامنة عشرة يُحسن التصرّف في المال أكثر من كثيرٍ من الكبار.",
              "شابٌّ يريد أن يثق به والداه في قيادة السيّارة. فبدل الجدال يقضي أشهرًا ملتزمًا بالمواعيد، صادقًا في إخبارهم أين يذهب، حريصًا على ما في يده."]},

    {"v": "24:59",
     "say": "When your children reach puberty, let them ask permission before entering, as those older than them do. That is how Allah makes His verses clear to you; Allah is All-Knowing, All-Wise.",
     "sayAr": "إذا بلغ الأطفالُ منكم سنَّ البلوغ فليستأذنوا قبل الدخول، كما يستأذن الكبار. هكذا يبيّن الله لكم آياته، وهو العليم الحكيم.",
     "live": "Puberty is a door: from it, a young person is treated as an adult — in privacy, in worship, and in being answerable for their own deeds before Allah. Mark it seriously. Parents, explain what changes; young people, rise to it.",
     "liveAr": "البلوغُ باب: منه يُعامَل الشابّ معاملةَ الكبار، في الخصوصيّة، وفي العبادة، وفي أنّه مسؤولٌ عن أعماله أمام الله. فتعامل معه بجدّيّة. أيّها الوالدان، اشرحا ما يتغيّر، وأيّها الشباب، كونوا على قدره.",
     "ex": ["When their son turns thirteen, his parents sit with him and explain that from now on his prayers and fasts are his own responsibility before Allah — and they knock before entering his room, as they ask him to knock before entering theirs.",
            "A girl reaches puberty and her mother teaches her the rulings of purity and prayer privately and kindly, so that she feels grown up rather than embarrassed."],
     "exAr": ["حين يبلغ ابنهما الثالثة عشرة يجلس معه والداه، ويشرحان له أنّ صلاته وصيامه صارا من الآن مسؤوليّتَه أمام الله، ويطرقان باب غرفته قبل الدخول، كما يطلبان منه أن يطرق بابهما.",
              "فتاةٌ تبلغ، فتعلّمها أمّها أحكامَ الطهارة والصلاة على انفرادٍ وبلطف، حتى تشعر بأنّها كبرت لا بالحرج."]},

    {"v": "2:249",
     "say": "When Talut set out with his army he said: Allah will test you with a river — whoever drinks from it is not with me, and whoever does not taste it is with me, except one who scoops a handful. They drank from it, all but a few. When those few crossed and faced Goliath's army, those certain of meeting Allah said: how many a small band has overcome a large one by Allah's permission!",
     "sayAr": "حين خرج طالوتُ بجيشه قال لهم: إنّ الله سيختبركم بنهر، فمن شرب منه فليس من أصحابي، ومن لم يذقه فهو منهم، إلا من أخذ غرفةً واحدةً بيده. فشربوا منه إلا قليلًا. فحين عبر القليلون وواجهوا جيش جالوت قال الموقنون بلقاء الله: كم من جماعةٍ صغيرةٍ هزمت جماعةً كبيرةً بإذن الله!",
     "live": "A small test of self-control — a drink of water when thirsty — decided who would face the big battle. The crowd drank; the few held back. Train yourself in the small things now: what you hold back from when everyone around you is giving in is what will carry you when the big test comes.",
     "liveAr": "امتحانٌ صغيرٌ في ضبط النفس، شربةُ ماءٍ مع العطش، حدّد من سيواجه المعركةَ الكبيرة. فالكثرةُ شربت، والقلّةُ أمسكت. فدرّب نفسك الآن في الأمور الصغيرة: ما تمسك عنه حين يستسلم كلُّ من حولك هو الذي سيحملك حين يأتي الامتحانُ الكبير.",
     "ex": ["At a party everyone is passing round alcohol and teasing anyone who refuses. A young man holds his soft drink, smiles, and stays himself — one of the few.",
            "A student decides to put her phone in another room for two hours every evening to study. Her friends think it is extreme; at the end of the year she is the one ready for the exams."],
     "exAr": ["في حفلةٍ يتناقل الجميع الخمرَ، ويسخرون ممّن يرفض. فيمسك شابٌّ بكأس عصيره، ويبتسم، ويبقى كما هو، واحدًا من القلّة.",
              "طالبةٌ تقرّر أن تضع هاتفها في غرفةٍ أخرى ساعتين كلَّ مساء لتدرس. فترى صديقاتها ذلك مبالغة، وفي آخر السنة تكون هي المستعدّة للامتحانات."],
     "note": "In the verses that follow, it is Dawud — whom the commentators describe as a young man in Talut's army — who kills Goliath (2:251).",
     "noteAr": "وفي الآيات التالية يقتل داودُ جالوت (٢: ٢٥١)، وقد ذكر المفسّرون أنّه كان شابًّا في جيش طالوت."},

    {"v": "40:67",
     "say": "He is the One who created you from dust, then from a drop, then from a clinging clot; then He brings you out as a child, then lets you reach your full strength, then become old — and some of you are taken before that — so that you reach an appointed term, and perhaps you will understand.",
     "sayAr": "خلقكم الله من تراب، ثم من نطفة، ثم من علقة، ثم يخرجكم أطفالًا، ثم تبلغون تمامَ قوّتكم، ثم تصيرون شيوخًا، ومنكم من يموت قبل ذلك، حتى تبلغوا أجلًا محدّدًا، لعلّكم تعقلون.",
     "live": "Your full strength is one stage between two weaknesses, and some never reach the end of the road. Youth is not a waiting room before real life — it is the strongest part of it. Use it for what you will be glad of later.",
     "liveAr": "تمامُ قوّتك مرحلةٌ بين ضعفين، وبعضُ الناس لا يبلغون آخر الطريق. فالشباب ليس قاعةَ انتظارٍ قبل الحياة الحقيقيّة، بل هو أقوى ما فيها. فاستعمله فيما ستفرح به بعد ذلك.",
     "ex": ["A twenty-year-old keeps saying he will become serious about prayer 'when he is older'. A friend's sudden death shakes him, and he begins praying on time that same week.",
            "A young man with energy to spare starts spending his Saturdays helping an elderly neighbour with shopping and repairs — strength used while he still has it."],
     "exAr": ["شابٌّ في العشرين يردّد أنّه سيلتزم بالصلاة «حين يكبر». فتهزّه وفاةُ صديقٍ فجأة، فيبدأ بالصلاة في وقتها في الأسبوع نفسه.",
              "شابٌّ ممتلئٌ نشاطًا يبدأ بقضاء أيّام السبت في مساعدة جارٍ مسنٍّ في التسوّق والإصلاحات، فيستعمل قوّته ما دامت معه."]},
]

SWAPS = [
    ('tile: "The youths of the cave, Yusuf and temptation, the young Ibrahim, Yahya and Maryam — holding on to faith while you are young.",',
     'tile: "The youths of the cave, Yusuf and temptation, the young Ibrahim, Yahya and Maryam, the boy whose faith changed a people — holding on to faith while you are young.",'),
    ('tileAr: "فتية الكهف، ويوسف والإغراء، وإبراهيم الشابّ، ويحيى ومريم: الثبات على الإيمان وأنت شابّ.",',
     'tileAr: "فتية الكهف، ويوسف والإغراء، وإبراهيم الشابّ، ويحيى ومريم، والغلام الذي غيّر إيمانُه قومًا: الثبات على الإيمان وأنت شابّ.",'),
]

if __name__ == "__main__":
    add("youth", ITEMS, SWAPS)
