# -*- coding: utf-8 -*-
"""Friends and the company you keep: five more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "6:68",
     "say": "When you see people plunging into mockery of Allah's verses, turn away from them until they move on to another topic. And if Shaytan makes you forget, then once you remember, do not stay sitting with the wrongdoers.",
     "sayAr": "إذا رأيت قومًا يخوضون في آيات الله بالسخرية، فابتعد عنهم حتى يتحوّلوا إلى حديثٍ آخر. وإن أنساك الشيطان ذلك، فلا تبقَ جالسًا مع الظالمين بعد أن تتذكّر.",
     "live": "You do not have to argue with everyone who mocks your faith — but you do not have to sit and listen either. Leave the conversation calmly, and come back when the talk moves on. The company you sit in slowly becomes the way you think.",
     "liveAr": "لست مضطرًّا إلى مجادلة كلّ من يسخر من دينك، لكنّك لست مضطرًّا إلى الجلوس والاستماع أيضًا. فاترك الحديث بهدوء، وعُد حين ينتقل الكلام إلى غيره. فالمجلس الذي تجلس فيه يصير مع الوقت طريقةَ تفكيرك.",
     "ex": ["At a friend's gathering, the jokes turn to mocking the Prophet ﷺ. You don't make a scene; you say you'll step out for a bit, and rejoin when the talk changes. Later you tell your friend privately why you left.",
            "A group chat you are in spends every evening ridiculing religion. You mute it, and spend that time instead with two friends who help you keep your prayers."],
     "exAr": ["في جلسةٍ عند صديقك تتحوّل النكات إلى سخريةٍ من النبيّ ﷺ. فلا تفتعل مشكلة، بل تقول إنّك ستخرج قليلًا، وتعود حين يتغيّر الحديث. ثم تخبر صديقك على انفرادٍ لماذا خرجت.",
              "مجموعةُ محادثةٍ أنت فيها تقضي كلَّ مساءٍ في السخرية من الدين. فتكتم إشعاراتها، وتقضي ذلك الوقت مع صديقين يعينانك على صلاتك."],
     "hadith": [{
         "en": "The Prophet ﷺ said: “The example of a good companion and a bad one is like the one who carries musk and the one who blows the blacksmith's bellows. The musk-carrier will either give you some, or you will buy some from him, or at least you will smell its fragrance; the one at the bellows will either burn your clothes, or you will smell a foul smell.”",
         "ar": "قال النبيّ ﷺ: «مثل الجليس الصالح والسوء كحامل المسك ونافخ الكير، فحامل المسك إما أن يحذيك، وإما أن تبتاع منه، وإما أن تجد منه ريحا طيبة، ونافخ الكير إما أن يحرق ثيابك، وإما أن تجد ريحا خبيثة».",
         "src": "Sahih al-Bukhari 5534 and Sahih Muslim 2628 — from Abu Musa al-Ash'ari",
         "srcAr": "صحيح البخاري ٥٥٣٤ وصحيح مسلم ٢٦٢٨ — عن أبي موسى الأشعري رضي الله عنه"}]},

    {"v": "6:70",
     "say": "Leave those who have made their religion a game and an amusement, whom the life of this world has deceived — but remind them with the Quran, so that no soul is given up to ruin for what it has earned.",
     "sayAr": "اترك الذين صار الدينُ عندهم لهوًا وتسلية، وخدعتهم الدنيا ببريقها، ولكن ذكّرهم بالقرآن، حتى لا يهلك أحدٌ بسبب أعماله.",
     "live": "Leaving bad company does not mean writing people off. The same verse that says 'leave them' says 'remind them'. Step back from their games, but keep the door of a kind word open.",
     "liveAr": "تركُ صحبة السوء لا يعني أن تيأس من الناس. فالآية التي تقول: اتركهم، تقول أيضًا: ذكّرهم. فابتعد عن لهوهم، وأبقِ بابَ الكلمة الطيّبة مفتوحًا.",
     "ex": ["You stop going to your old friends' late-night parties. But when one of them loses his father, you are the first at his door, and you share with him a verse about patience.",
            "A cousin laughs at everything religious. You no longer spend your weekends with him, but in Ramadan you still send him a short, kind message inviting him to iftar."],
     "exAr": ["تتوقّف عن حضور سهرات أصدقائك القدامى. لكن حين يتوفّى والدُ أحدهم تكون أوّلَ من يطرق بابه، وتشاركه آيةً عن الصبر.",
              "ابنُ عمٍّ يضحك من كلّ ما يتعلّق بالدين. فلم تعد تقضي عطلاتك معه، لكنّك ترسل له في رمضان رسالةً قصيرةً لطيفة تدعوه فيها إلى الإفطار."]},

    {"v": "52:25-28",
     "say": "In Paradise the believers turn to one another, asking each other. They say: before this, among our own families, we used to live in awe of Allah; so Allah blessed us and protected us from the scorching punishment. We used to call on Him before — He is the Most Kind, the Most Merciful.",
     "sayAr": "في الجنّة يلتفت كلُّ مؤمنٍ إلى إخوانه يسألهم، فيقولون: كنّا في الدنيا بين أهلنا نخشى الله، فتفضّل علينا ونجّانا من العذاب الحارق، وكنّا ندعوه في الدنيا، فهو البرّ الرحيم.",
     "live": "Friends in Paradise remember together what brought them there: the fear of Allah they lived with even at home, among their families, where it is easiest to forget, and the du'a they made. Choose friends now whose talk you would be glad to remember then.",
     "liveAr": "يتذكّر الأصدقاء في الجنّة معًا ما أوصلهم إليها: خشيةَ الله التي عاشوها حتى في بيوتهم وبين أهليهم، حيث يسهل النسيان، والدعاءَ الذي دعوه. فاختر الآن أصدقاء يسرّك أن تتذكّر حديثهم هناك.",
     "ex": ["Two friends who studied together message each other every Monday and Thursday to check they are fasting. Years later they still do it — and pray that they will sit together in Paradise remembering it.",
            "A group of brothers meets every week for coffee. One of them suggests they end each meeting with five minutes reading a page of the Quran together, and it becomes the part everyone waits for."],
     "exAr": ["صديقان درسا معًا، يتراسلان كلَّ اثنين وخميس ليتأكّدا أنّهما صائمان. وبعد سنواتٍ ما زالا يفعلان، ويدعوان أن يجلسا معًا في الجنّة يتذكّران ذلك.",
              "مجموعةٌ من الإخوة تلتقي كلَّ أسبوعٍ على القهوة. فيقترح أحدهم أن يختموا كلَّ لقاءٍ بخمس دقائق يقرؤون فيها صفحةً من القرآن معًا، فتصير أكثرَ ما ينتظره الجميع."]},

    {"v": "7:43",
     "say": "We will take away whatever resentment is in their hearts, with rivers flowing beneath them. They will say: praise be to Allah who guided us to this — we would never have been guided had Allah not guided us.",
     "sayAr": "ينزع الله من صدور أهل الجنّة كلَّ ضغينة، والأنهار تسيل تحت منازلهم، فيحمدون الله على أن دلّهم على هذا، ويقولون إنّهم ما كانوا ليهتدوا لولا هدايته.",
     "live": "Even the best of friends hurt each other, and even good people carry grudges. In Paradise Allah removes them — and the Prophet ﷺ said the believers will first settle the wrongs between them on a bridge before entering. Settle them now: apologise, forgive, and return what you owe.",
     "liveAr": "حتى أفضلُ الأصدقاء يؤذي بعضُهم بعضًا، وحتى الصالحون يحملون في قلوبهم شيئًا. وفي الجنّة ينزع الله ذلك، وأخبر النبيّ ﷺ أنّ المؤمنين يُحبسون على قنطرةٍ قبل دخولها حتى يقتصّ بعضهم من بعض. فسوِّ ذلك الآن: اعتذر، واعفُ، وأعِد ما عليك.",
     "ex": ["You and an old friend have not spoken for two years over a business deal. You call him, admit your part, and pay back the money you still owe — rather than leave it for that bridge.",
            "A friend made fun of you in front of others years ago, and it still stings. You ask Allah to take the resentment from your heart, and the next time you see him you greet him first."],
     "exAr": ["أنت وصديقٌ قديم لم تتكلّما منذ سنتين بسبب صفقةٍ تجاريّة. فتتّصل به، وتعترف بخطئك، وتردّ المال الذي ما زال عليك، بدل أن تتركه إلى تلك القنطرة.",
              "صديقٌ سخر منك أمام الناس قبل سنوات، وما زلت تشعر بذلك. فتسأل الله أن ينزع الضغينة من قلبك، وحين تراه في المرّة التالية تبدؤه بالسلام."],
     "hadith": [{
         "en": "The Prophet ﷺ said: “When the believers are saved from the Fire, they will be held back on a bridge between Paradise and the Fire, and settle with one another the wrongs that were between them in this world. When they have been cleansed and purified, they will be permitted to enter Paradise.”",
         "ar": "قال النبيّ ﷺ: «إذا خلص المؤمنون من النار حبسوا بقنطرة بين الجنة والنار، فيتقاصون مظالم كانت بينهم في الدنيا، حتى إذا نقوا وهذبوا أذن لهم بدخول الجنة».",
         "src": "Sahih al-Bukhari 2440 — from Abu Sa'id al-Khudri",
         "srcAr": "صحيح البخاري ٢٤٤٠ — عن أبي سعيد الخدري رضي الله عنه"}]},

    {"v": "70:10-11",
     "say": "On that Day no close friend will ask after his friend, though they will be shown to each other; the guilty one will wish he could ransom himself from the punishment with his own children.",
     "sayAr": "في ذلك اليوم لا يسأل الصديقُ الحميم عن صديقه، مع أنّ كلًّا منهما يرى الآخر، ويودّ المذنب أن يقدّم أولاده فداءً لنفسه من العذاب.",
     "live": "A friendship that only shares this world will not survive the next. Help your friend now — with advice, with du'a, with a hand that holds him back when he slips — while asking after him still helps.",
     "liveAr": "الصداقةُ التي لا تشترك إلا في الدنيا لن تبقى في الآخرة. فأعِن صديقك الآن، بالنصيحة والدعاء، ويدٍ تمسكه حين يزلّ، ما دام السؤالُ عنه نافعًا.",
     "ex": ["You notice your closest friend has stopped coming to the mosque and seems low. Instead of waiting, you visit him, listen, and gently invite him to come with you on Friday.",
            "A friend asks you to cover for a lie he told his wife. You refuse, kindly, and tell him you care about him too much to help him do wrong."],
     "exAr": ["تلاحظ أنّ أقربَ أصدقائك توقّف عن المجيء إلى المسجد، ويبدو مهمومًا. فبدل أن تنتظر، تزوره، وتستمع إليه، وتدعوه بلطفٍ أن يأتي معك يوم الجمعة.",
              "صديقٌ يطلب منك أن تغطّي كذبةً كذبها على زوجته. فترفض بلطف، وتقول له إنّك تحبّه أكثر من أن تعينه على الخطأ."],
     "hadith": [{
         "en": "The Prophet ﷺ said: “Help your brother, whether he is doing wrong or being wronged.” They said: Messenger of Allah, we help him when he is wronged — but how do we help him when he is doing wrong? He said: “You hold back his hand.”",
         "ar": "قال النبيّ ﷺ: «انصر أخاك ظالما أو مظلوما»، قالوا: يا رسول الله، هذا ننصره مظلومًا، فكيف ننصره ظالمًا؟ قال: «تأخذ فوق يديه».",
         "src": "Sahih al-Bukhari 2444 — from Anas ibn Malik",
         "srcAr": "صحيح البخاري ٢٤٤٤ — عن أنس بن مالك رضي الله عنه"}]},
]

SWAPS = [
    ("tile: \"Choosing friends, the friend who pulls you away, the friend who warns you, loving for Allah's sake, and following the crowd.\",",
     "tile: \"Choosing friends, the friend who pulls you away, the friend who warns you, loving for Allah's sake, following the crowd, and the friendship that lasts into Paradise.\","),
    ('tileAr: "اختيار الأصدقاء، والصديق الذي يبعدك، والصديق الذي يحذّرك، والحبّ في الله، واتّباع الجماعة دون تفكير.",',
     'tileAr: "اختيار الأصدقاء، والصديق الذي يبعدك، والصديق الذي يحذّرك، والحبّ في الله، واتّباع الجماعة دون تفكير، والصداقة التي تبقى إلى الجنّة.",'),
    ("outside the two Sahihs, graded hasan (good) by al-Albani", "outside the two Sahihs, graded Strong by al-Albani"),
]

if __name__ == "__main__":
    add("friends", ITEMS, SWAPS)
