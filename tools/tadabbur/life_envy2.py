# -*- coding: utf-8 -*-
"""Envy, comparison and contentment: six more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "12:67",
     "say": "Ya'qub told his sons: do not all enter by one gate — go in by different gates. Yet I cannot shield you from anything Allah has decreed; judgement belongs to Allah alone. On Him I rely, and on Him let all who rely put their trust.",
     "sayAr": "قال يعقوب لأبنائه: لا تدخلوا المدينةَ جميعًا من بابٍ واحد، بل تفرّقوا على أبوابٍ عدّة، ومع ذلك فلن أدفع عنكم شيئًا ممّا قدّره الله، فالحكمُ كلُّه له، وعليه وحده أعتمد، وعليه فليعتمد كلُّ من يريد الاعتماد.",
     "live": "Ya'qub feared the eye for eleven fine-looking brothers arriving together, so he took a sensible precaution — then said plainly that it changes nothing of Allah's decree. Take reasonable care with your blessings, say 'ma sha Allah', and then rely on Allah; do not live in fear of the evil eye.",
     "liveAr": "خاف يعقوبُ العينَ على أحدَ عشرَ أخًا يدخلون معًا، فاتّخذ احتياطًا معقولًا، ثم قال بوضوحٍ إنّ ذلك لا يغيّر شيئًا من قدر الله. فاحفظ نعمك بحكمة، وقل: ما شاء الله، ثم توكّل على الله، ولا تعش في خوفٍ من العين.",
     "ex": ["You have just bought a new car after years of saving. You don't post photos of it everywhere; you thank Allah, say 'ma sha Allah', and get on with life.",
            "A mother is so afraid of the evil eye that she hides her children's achievements and panics at every compliment. She learns to recite the morning and evening adhkar over them, and lets her worry go."],
     "exAr": ["اشتريت سيّارةً جديدة بعد سنواتٍ من الادّخار. فلا تنشر صورها في كلّ مكان، بل تحمد الله، وتقول: ما شاء الله، وتمضي في حياتك.",
              "أمٌّ تخاف العين على أولادها حتى صارت تُخفي نجاحاتهم، وتفزع من كلّ مديح. فتتعلّم أن تقرأ عليهم أذكار الصباح والمساء، وتترك قلقها."],
     "note": "The commentators, from Ibn Abbas onwards, said Ya'qub feared the evil eye for his sons: eleven fine-looking brothers entering the city together.",
     "noteAr": "قال المفسّرون، من ابن عبّاس فمن بعده، إنّ يعقوب خاف على أبنائه العين: أحدَ عشرَ أخًا حسانَ الهيئة يدخلون المدينة معًا.",
     "hadith": [{
         "en": "Ibn Abbas said the Prophet ﷺ used to seek refuge for al-Hasan and al-Husayn, saying: “Your forefather used to seek refuge with these words for Isma'il and Ishaq: I seek refuge in the perfect words of Allah from every devil and every poisonous creature, and from every harmful eye.”",
         "ar": "قال ابنُ عبّاس: كان النبيّ ﷺ يعوّذ الحسنَ والحسين ويقول: «إن أباكما كان يعوذ بها إسماعيل وإسحاق: أعوذ بكلمات الله التامة من كل شيطان وهامة، ومن كل عين لامة».",
         "src": "Sahih al-Bukhari 3371 — from Ibn Abbas",
         "srcAr": "صحيح البخاري ٣٣٧١ — عن ابن عبّاس رضي الله عنهما"}]},

    {"v": "68:51-52",
     "say": "Those who disbelieve almost make you slip with their eyes when they hear the reminder, and they say: he is surely mad. But it is nothing other than a reminder to all the worlds.",
     "sayAr": "يكاد الكافرون، حين يسمعون القرآن، يُسقطونك بنظراتهم الحادّة من شدّة البغض، ويقولون: إنّه مجنون. وما القرآنُ إلا تذكيرٌ للناس جميعًا.",
     "live": "The commentators said these were looks of envy and hatred so fierce they could almost knock him off his feet — some said the evil eye itself. The Prophet ﷺ answered by carrying on with the reminder. When jealous eyes and harsh words come because you hold to the truth, keep going, and seek refuge in Allah.",
     "liveAr": "قال المفسّرون إنّها نظراتُ حسدٍ وبغضٍ تكاد تُسقطه من شدّتها، وقال بعضهم إنّها العين نفسها. فأجاب النبيّ ﷺ بالمضيّ في التذكير. فإذا جاءتك نظراتُ الحسد والكلامُ القاسي لأنّك تتمسّك بالحقّ، فامضِ، واستعذ بالله.",
     "ex": ["Since you started praying at work, a few colleagues stare and make remarks. You keep your prayers short and on time, stay friendly, and recite the last three surahs each morning.",
            "Your small shop is doing well, and a rival on the same street spreads rumours about you. You don't answer him in kind; you keep serving your customers honestly and leave him to Allah."],
     "exAr": ["منذ أن بدأت تصلّي في العمل صار بعضُ الزملاء يحدّقون فيك ويعلّقون. فتبقي صلاتك قصيرةً في وقتها، وتحافظ على لطفك، وتقرأ المعوّذات كلَّ صباح.",
              "متجرُك الصغير ناجح، ومنافسٌ في الشارع نفسه ينشر عنك الإشاعات. فلا تردّ عليه بمثل فعله، بل تستمرّ في خدمة زبائنك بصدق، وتتركه لله."]},

    {"v": "2:109",
     "say": "Many of the People of the Book wish they could turn you back into disbelievers after you have believed — out of envy from within themselves, after the truth has become clear to them. So pardon and overlook until Allah brings His command; Allah has power over all things.",
     "sayAr": "يتمنّى كثيرٌ ممّن أوتوا الكتاب لو يعيدونكم إلى الكفر بعد إيمانكم، حسدًا نابعًا من نفوسهم، بعد أن ظهر لهم الحقّ. فقابلوا ذلك بالعفو والصفح إلى أن يأتي أمر الله، فهو قادرٌ على كلّ شيء.",
     "live": "The answer the Quran gives to envy aimed at you is not envy in return, nor hatred — it is to pardon and overlook, and leave the rest to Allah. Envy eats the one who carries it; do not let it move into your own heart.",
     "liveAr": "جوابُ القرآن على الحسد الموجَّه إليك ليس حسدًا مقابلَه ولا بغضًا، بل العفوُ والصفح، وتركُ الباقي لله. فالحسدُ يأكل صاحبه، فلا تسمح له أن يسكن قلبك أنت.",
     "ex": ["A relative who resents your success keeps making cutting remarks at family gatherings. You answer calmly, never repay him in the same coin, and make du'a for him privately.",
            "Old friends are bitter that you left their way of life and keep trying to pull you back. You refuse firmly, but hold no grudge, and greet them warmly when you meet."],
     "exAr": ["قريبٌ يحسدك على نجاحك، ولا يكفّ عن الكلام الجارح في الاجتماعات العائليّة. فتجيبه بهدوء، ولا تردّ عليه بمثل كلامه أبدًا، وتدعو له في السرّ.",
              "أصدقاءُ قدامى يغيظهم أنّك تركت طريقتهم في الحياة، فيحاولون أن يعيدوك إليها. فترفض بحزم، دون أن تحمل لهم ضغينة، وتسلّم عليهم بحرارةٍ حين تلقاهم."],
     "hadith": [{
         "en": "The Prophet ﷺ said: “Do not envy one another, do not bid up prices against one another, do not hate one another, do not turn your backs on one another, and do not undercut one another's sales — be servants of Allah, brothers.”",
         "ar": "قال النبيّ ﷺ: «لا تحاسدوا ولا تناجشوا ولا تباغضوا ولا تدابروا ولا يبع بعضكم على بيع بعض، وكونوا عباد الله إخوانا».",
         "src": "Sahih Muslim 2564 — from Abu Hurayrah",
         "srcAr": "صحيح مسلم ٢٥٦٤ — عن أبي هريرة رضي الله عنه"}]},

    {"v": "3:120",
     "say": "If something good touches you, it grieves them; and if something bad befalls you, they rejoice at it. But if you are patient and mindful of Allah, their scheming will not harm you at all. Allah encompasses all that they do.",
     "sayAr": "إن أصابكم خيرٌ ساءهم ذلك، وإن نزل بكم شرٌّ فرحوا به. ولكن إن صبرتم واتّقيتم الله لم يضرّكم مكرُهم شيئًا، فالله محيطٌ بكلّ ما يعملون.",
     "live": "This is envy's sign: grief at your good and joy at your harm. You cannot always change the envious, but the verse gives you the protection: patience and mindfulness of Allah. Do not answer with schemes of your own — and if you ever feel that grief at someone else's good, recognise it and pray for them.",
     "liveAr": "هذه علامةُ الحسد: حزنٌ لخيرك وفرحٌ بمصيبتك. وقد لا تستطيع تغيير الحاسد، لكنّ الآية تعطيك الحماية: الصبرَ والتقوى. فلا تردّ بمكائد من عندك، وإن شعرت يومًا بهذا الحزن لخير غيرك فاعرفه، وادعُ له.",
     "ex": ["A colleague who smiles to your face is clearly pleased whenever your projects fail. You keep doing your work well, stay courteous, and don't waste your energy on revenge.",
            "You notice a pang of sadness when a friend announces his engagement. You recognise the feeling, make du'a for him straight away, and send him your sincere congratulations."],
     "exAr": ["زميلٌ يبتسم في وجهك، ويظهر عليه السرور كلّما تعثّرت مشاريعك. فتستمرّ في إتقان عملك، وتحافظ على أدبك، ولا تضيّع جهدك في الانتقام.",
              "تشعر بشيءٍ من الضيق حين يعلن صديقك خطوبته. فتعرف هذا الشعور، وتدعو له فورًا، وترسل له تهنئةً صادقة."]},

    {"v": "2:90",
     "say": "How wretched is what they sold themselves for: rejecting what Allah sent down, out of resentment that Allah should send His favour to whichever of His servants He wills. So they drew wrath upon wrath, and for the disbelievers there is a humiliating punishment.",
     "sayAr": "ما أسوأ الثمن الذي باعوا به أنفسهم: جحدوا الوحي، غيظًا من أنّ الله اختار غيرهم لفضله، فرجعوا بغضبٍ فوق غضب، وللكافرين عذابٌ مُذلّ.",
     "live": "At its root, envy is an objection to Allah's choice: why him and not me? Those who rejected the Prophet ﷺ out of envy lost far more than the blessing they begrudged him. When you catch that thought, answer it: Allah gives His favour to whom He wills — and ask Him for His favour too (4:32).",
     "liveAr": "الحسدُ في أصله اعتراضٌ على اختيار الله: لماذا هو لا أنا؟ والذين ردّوا النبيّ ﷺ حسدًا خسروا أكثرَ بكثيرٍ من النعمة التي استكثروها عليه. فإذا خطرت لك هذه الفكرة فأجبها: الله يعطي فضله من يشاء، واسأله أنت من فضله (٤: ٣٢).",
     "ex": ["A younger colleague is promoted over you. Instead of spending the week asking 'why him?', you congratulate him, learn from what he did well, and ask Allah to open a door for you too.",
            "Your sister-in-law's children win every school prize and the family talks of nothing else. You stop comparing, celebrate them sincerely, and put your effort into your own children's growth."],
     "exAr": ["يُرقّى زميلٌ أصغر منك قبلك. فبدل أن تقضي الأسبوع تسأل: لماذا هو؟ تهنّئه، وتتعلّم ممّا أحسن فيه، وتسأل الله أن يفتح لك بابًا أنت أيضًا.",
              "أولادُ زوجة أخيك يفوزون بكلّ جوائز المدرسة، ولا تتحدّث العائلة إلا عنهم. فتتوقّف عن المقارنة، وتفرح بهم بصدق، وتضع جهدك في نموّ أولادك أنت."]},

    {"v": "2:212",
     "say": "The life of this world has been made attractive to those who disbelieve, and they mock those who believe. But those who are mindful of Allah will be above them on the Day of Resurrection; and Allah provides for whom He wills without measure.",
     "sayAr": "زُيّنت الحياةُ الدنيا في أعين الكافرين، فصاروا يسخرون من المؤمنين. لكنّ المتّقين أعلى منهم منزلةً في الآخرة، ورزقُ الله يُعطى لمن يشاء بلا حساب.",
     "live": "Do not envy the glitter of a life without faith, and do not be shaken when people laugh at you for yours. The scale you see now is not the final one. And provision is in Allah's hands: He gives without measure to whom He wills.",
     "liveAr": "لا تحسد بريقَ حياةٍ بلا إيمان، ولا تهتزّ حين يضحك الناس منك بسبب إيمانك. فالميزانُ الذي تراه الآن ليس الميزانَ الأخير. والرزقُ بيد الله، يعطي من يشاء بلا حساب.",
     "ex": ["A student is mocked by a classmate for her hijab, and the classmate's life of parties and designer clothes looks exciting on social media. The student remembers who will be higher on the Day of Resurrection, and puts her phone down.",
            "Your friends tease you for turning down a well-paid job built on interest. Years later you live at peace with your honest income, whatever its size, trusting Allah who provides without measure."],
     "exAr": ["طالبةٌ تسخر منها زميلتها بسبب حجابها، وحياةُ تلك الزميلة حفلاتٌ وثيابٌ فاخرة تبدو مغريةً على وسائل التواصل. فتتذكّر الطالبة من سيكون أعلى يوم القيامة، وتضع هاتفها جانبًا.",
              "يمازحك أصدقاؤك لأنّك رفضت وظيفةً براتبٍ كبير قائمةً على الربا. وبعد سنواتٍ تعيش مطمئنًّا بدخلك الحلال مهما كان قدره، واثقًا بالله الذي يرزق بلا حساب."]},
]

SWAPS = [
    ('tile: "Seeking refuge from envy, looking less at what others have, Qarun\'s display, the proud garden owner, and trusting that provision is written.",',
     'tile: "Seeking refuge from envy, looking less at what others have, Qarun\'s display, the proud garden owner, answering envy with patience and pardon, and trusting that provision is written.",'),
    ('tileAr: "الاستعاذة من الحسد، وقلّة النظر إلى ما عند الآخرين، وزينة قارون، وصاحب البستان المغرور، والثقة بأنّ الرزق مكتوب.",',
     'tileAr: "الاستعاذة من الحسد، وقلّة النظر إلى ما عند الآخرين، وزينة قارون، وصاحب البستان المغرور، ومقابلة الحسد بالصبر والعفو، والثقة بأنّ الرزق مكتوب.",'),
]

if __name__ == "__main__":
    add("envy", ITEMS, SWAPS)
