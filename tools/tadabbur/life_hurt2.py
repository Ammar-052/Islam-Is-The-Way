# -*- coding: utf-8 -*-
"""When people hurt you: five more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "45:14",
     "say": "Tell the believers to forgive those who do not look forward to the days of Allah, so that He Himself may repay each people for what they used to earn.",
     "sayAr": "قل للمؤمنين أن يصفحوا عمّن لا ينتظرون لقاء الله ولا يخافون أيّامه، فالله هو الذي سيجازي كلَّ قومٍ بما كانوا يعملون.",
     "live": "You can forgive even someone who does not believe in any reckoning — because you do. Forgiving them does not cancel their account; it hands it to Allah, who will settle it better than you could. Put the weight down.",
     "liveAr": "تستطيع أن تصفح حتى عمّن لا يؤمن بالحساب، لأنّك أنت تؤمن به. والصفحُ عنه لا يُلغي حسابه، بل يسلّمه لله الذي سيقضي فيه خيرًا ممّا تستطيع. فضع هذا الحمل عن كتفك.",
     "ex": ["A colleague who mocks religion takes credit for your work in front of the manager. You correct the record calmly, then let the anger go, knowing his account is not lost.",
            "Someone who wronged your family years ago has never apologised. You stop replaying it every night, and say: I leave him to Allah — and find you can sleep."],
     "exAr": ["زميلٌ يسخر من الدين ينسب عملك إلى نفسه أمام المدير. فتصحّح الأمر بهدوء، ثم تترك الغضب، عالمًا أنّ حسابه لن يضيع.",
              "شخصٌ ظلم أسرتك قبل سنوات ولم يعتذر أبدًا. فتتوقّف عن استعادة ما حدث كلَّ ليلة، وتقول: أتركه لله، فتجد أنّك صرت تنام."]},

    {"v": "42:41-42",
     "say": "Whoever takes back his right after being wronged — there is no blame on them. The blame is only on those who wrong people and act unjustly in the land without right; for them is a painful punishment.",
     "sayAr": "من استردّ حقّه بعد أن ظُلم فلا لوم عليه. وإنّما اللومُ على الذين يعتدون على الناس، ويطغون في الأرض بلا حقّ، ولهم عذابٌ موجع.",
     "live": "Forgiveness is a virtue, not a duty that wipes out justice. You are allowed to take back what was taken from you, fairly and without going beyond it. The next verse praises the one who is patient and forgives (42:43) — both roads are open; choose with a clear heart.",
     "liveAr": "العفوُ فضيلة، لا واجبٌ يُلغي العدل. فيجوز لك أن تستردّ ما أُخذ منك، بالعدل ودون أن تتجاوزه. والآيةُ التالية تمدح من صبر وغفر (٤٢: ٤٣)، فالطريقان مفتوحان، فاختر بقلبٍ صافٍ.",
     "ex": ["A tenant refuses to pay three months' rent he clearly owes. You take him to the proper court, ask only for what is owed, and do not shame him in front of the neighbours.",
            "A sister is told by relatives that 'a good Muslim forgives' and must let her ex-husband keep her savings. A scholar explains to her that she may claim her right, and that forgiving it is her choice, not her obligation."],
     "exAr": ["مستأجرٌ يرفض دفع إيجار ثلاثة أشهرٍ عليه بلا شكّ. فترفع أمره إلى المحكمة المختصّة، ولا تطلب إلا ما لك، ولا تفضحه أمام الجيران.",
              "أختٌ يقول لها أقاربها إنّ المسلم الصالح يعفو، وإنّ عليها أن تترك مدّخراتها لطليقها. فيشرح لها عالمٌ أنّ لها أن تطالب بحقّها، وأنّ التنازل عنه اختيارٌ لها، لا واجبٌ عليها."]},

    {"v": "33:69",
     "say": "O you who believe, do not be like those who hurt Musa: Allah cleared him of what they said about him, and he was honoured in Allah's sight.",
     "sayAr": "يا أيّها المؤمنون، لا تكونوا مثل الذين آذوا موسى بكلامهم، فأظهر الله براءته ممّا اتّهموه به، وكانت له عند الله منزلةٌ رفيعة.",
     "live": "Even a great prophet was hurt by people's words, and Allah cleared him. When you are slandered, you do not have to win every argument; keep doing what is right, and let the truth come out in its time. And never be the one who hurts others with words.",
     "liveAr": "حتى نبيٌّ عظيم آذاه كلامُ الناس، فبرّأه الله. فإذا اتُّهمت ظلمًا فلست مضطرًّا إلى أن تكسب كلَّ جدال، بل استمرّ في فعل الصواب، ودع الحقيقة تظهر في وقتها. ولا تكن أبدًا أنت الذي يؤذي الناس بكلامه.",
     "ex": ["A rumour spreads that you were dishonest with the mosque's money. You open the accounts to the committee, answer once, calmly, and then get on with serving — and in time the truth is plain to everyone.",
            "You hear yourself repeating a hurtful story about a teacher everyone dislikes. You stop mid-sentence, remembering how Musa was hurt by talk, and change the subject."],
     "exAr": ["تنتشر إشاعةٌ أنّك خنت أموال المسجد. فتفتح الحسابات للجنة، وتجيب مرّةً واحدةً بهدوء، ثم تستمرّ في خدمتك، ومع الوقت تتّضح الحقيقة للجميع.",
              "تسمع نفسك تكرّر قصّةً مؤذية عن معلّمٍ يكرهه الجميع. فتتوقّف في منتصف الجملة، متذكّرًا كيف أُوذي موسى بالكلام، وتغيّر الحديث."],
     "hadith": [{
         "en": "'Abdullah ibn Mas'ud said: the Prophet ﷺ divided some wealth, and a man said: this is a division by which Allah's pleasure was not intended. I told the Prophet ﷺ, and he was so angry I saw it in his face. Then he said: “May Allah have mercy on Musa — he was hurt with more than this, and he was patient.”",
         "ar": "قال عبد الله بن مسعود: قسم النبيّ ﷺ قسمًا، فقال رجل: إنّ هذه لقسمةٌ ما أُريد بها وجه الله. فأخبرتُ النبيّ ﷺ، فغضب حتى رأيت الغضب في وجهه، ثم قال: «يرحم الله موسى، قد أوذي بأكثر من هذا فصبر».",
         "src": "Sahih al-Bukhari 3405 — from 'Abdullah ibn Mas'ud",
         "srcAr": "صحيح البخاري ٣٤٠٥ — عن عبد الله بن مسعود رضي الله عنه"}]},

    {"v": "13:22",
     "say": "Those who are patient, seeking their Lord's face, who establish the prayer, who spend from what We have given them secretly and openly, and who push back evil with good — theirs is the good end of the final home.",
     "sayAr": "الذين يصبرون طلبًا لرضا ربّهم، ويحافظون على الصلاة، وينفقون من رزق الله سرًّا وجهرًا، ويقابلون الإساءةَ بالإحسان، لهم حسنُ المصير في الدار الآخرة.",
     "live": "Answering harm with good is not a trick for winning people over; in this verse it sits inside a whole life — patience for Allah's sake, prayer, charity. That is where the strength comes from. Build the life, and the good answer becomes possible.",
     "liveAr": "مقابلةُ الأذى بالإحسان ليست حيلةً لكسب الناس، بل هي في هذه الآية جزءٌ من حياةٍ كاملة: صبرٌ لوجه الله، وصلاة، وصدقة. ومن هناك تأتي القوّة. فابنِ هذه الحياة، يصِر الجوابُ الحسن ممكنًا.",
     "ex": ["A neighbour who complains about everything leaves an angry note on your car. You answer with a short polite note and a plate of food at Eid — and you notice it was easier because you had prayed Fajr that morning.",
            "A relative who never visits when you are ill falls ill himself. You visit him first, bring what he needs, and say nothing about the past."],
     "exAr": ["جارٌ يشكو من كلّ شيء يترك ورقةً غاضبة على سيّارتك. فتجيبه بورقةٍ قصيرةٍ مهذّبة، وطبقِ طعامٍ في العيد، وتلاحظ أنّ ذلك كان أسهل لأنّك صلّيت الفجر ذلك الصباح.",
              "قريبٌ لم يزرك مرّةً حين مرضت، ثم يمرض هو. فتزوره أنت أوّلًا، وتحمل له ما يحتاجه، ولا تذكر شيئًا ممّا مضى."]},

    {"v": "23:96-98",
     "say": "Push back the evil with what is best — We know well what they say. And say: my Lord, I seek refuge in You from the promptings of the devils, and I seek refuge in You, my Lord, from their coming near me.",
     "sayAr": "ادفع الإساءة بأحسن ما تستطيع، والله يعلم كلَّ ما يقولونه. وقل: يا ربّ، أعوذ بك من وساوس الشياطين وتحريضها، وأعوذ بك أن يقتربوا منّي.",
     "live": "The verse puts two things together: answer the person with the best you have, and turn to Allah against the devil who is pushing you to strike back. Much of what makes you want to hit back is not the insult but the whisper that follows it. Seek refuge first, then answer.",
     "liveAr": "تجمع الآيات أمرين: أن تجيب الإنسانَ بأحسن ما عندك، وأن تلجأ إلى الله من الشيطان الذي يدفعك إلى الردّ بالمثل. فكثيرٌ ممّا يدفعك إلى الانتقام ليس الإهانةَ نفسها، بل الوسوسةُ التي تأتي بعدها. فاستعذ أوّلًا، ثم أجب.",
     "ex": ["Someone insults you in a comment online and your fingers are already typing a sharp reply. You stop, say 'a'udhu billahi min ash-shaytan', close the app, and come back an hour later to answer calmly — or not at all.",
            "During an argument with your brother, you feel the words that would hurt him most rising up. You say 'I seek refuge in Allah', leave the room for a few minutes, and return to speak gently."],
     "exAr": ["يشتمك أحدهم في تعليقٍ على الإنترنت، وأصابعك تكتب ردًّا حادًّا. فتتوقّف، وتستعيذ بالله من الشيطان، وتغلق التطبيق، ثم تعود بعد ساعة لتجيب بهدوء، أو لا تجيب أصلًا.",
              "في شجارٍ مع أخيك تشعر بالكلمات التي ستجرحه أكثر من غيرها تصعد إلى لسانك. فتقول: أعوذ بالله، وتخرج من الغرفة دقائق، ثم تعود لتتكلّم بلطف."]},
]

SWAPS = [
    ('tile: "Anger, insults, forgiveness, fair limits on getting your right back, and answering harm with good.",',
     'tile: "Anger, insults, forgiveness, fair limits on getting your right back, slander, and answering harm with good.",'),
    ('tileAr: "الغضب، والإهانة، والعفو، وحدود أخذ الحقّ، ومقابلة الإساءة بالإحسان.",',
     'tileAr: "الغضب، والإهانة، والعفو، وحدود أخذ الحقّ، والاتّهام بالباطل، ومقابلة الإساءة بالإحسان.",'),
]

if __name__ == "__main__":
    add("hurt", ITEMS, SWAPS)
