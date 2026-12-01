# -*- coding: utf-8 -*-
"""The weak: six more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "4:127",
     "say": "They ask you for a ruling about women. Say: Allah gives you the ruling about them — about the orphan girls whom you do not give what is prescribed for them while you wish to marry them, about the weak among children, and that you stand up for orphans with justice. Whatever good you do, Allah knows it.",
     "sayAr": "يسألك الناس عن أحكام النساء، فقل: الله يبيّن لكم حكمهنّ: في اليتيمات اللواتي تمنعونهنّ حقوقهنّ وتطمعون في الزواج منهنّ، وفي الصغار الضعفاء، وفي أن تعاملوا الأيتام بالعدل. وكلُّ خيرٍ تفعلونه فالله يعلمه.",
     "live": "The guardian of an orphan girl could take her wealth by marrying her without a fair dowry, or by blocking anyone else from marrying her. Allah named it and forbade it. Whoever has power over a weak person — a ward, a stepchild, a young relative — must not turn that power into gain.",
     "liveAr": "كان وليّ اليتيمة قد يأخذ مالها بأن يتزوّجها بلا مهرٍ عادل، أو بأن يمنع غيره من الزواج بها. فسمّى الله ذلك ونهى عنه. فمن كانت له سلطةٌ على ضعيف، يتيمٍ في رعايته، أو ابنِ زوجٍ أو زوجة، أو قريبٍ صغير، فلا يجعل هذه السلطة مكسبًا له.",
     "ex": ["An uncle manages the inheritance of his late brother's daughter. When she reaches marriageable age he does not block suitors to keep control of her money; he hands over her property honestly, with witnesses.",
            "A stepfather treats his wife's children from her first marriage with the same fairness as his own — in pocket money, in praise and in his will."],
     "exAr": ["عمٌّ يدير ميراثَ ابنة أخيه المتوفّى. فحين تبلغ سنّ الزواج لا يمنع الخطّاب ليبقى المالُ في يده، بل يسلّمها مالها بأمانة، وبحضور شهود.",
              "زوجُ أمٍّ يعامل أولادَ زوجته من زواجها الأوّل بالعدل نفسه الذي يعامل به أولاده: في المصروف، وفي المدح، وفي وصيّته."],
     "hadith": [{
         "en": "'A'ishah said this verse is about a man who has an orphan girl in his care — he is her guardian and her heir, and she shares in his wealth, even in a palm tree. He does not want to marry her, and he dislikes marrying her to another man who would then share the wealth, so he keeps her from marrying — and this verse came down.",
         "ar": "قالت عائشة: هو الرجل تكون عنده اليتيمة، هو وليّها ووارثها، وقد شاركته في ماله حتى في النخلة، فلا يرغب في نكاحها، ويكره أن يزوّجها رجلًا فيشاركه في ماله، فيمنعها من الزواج، فنزلت هذه الآية.",
         "src": "Sahih al-Bukhari 4600 — from 'A'ishah",
         "srcAr": "صحيح البخاري ٤٦٠٠ — عن عائشة رضي الله عنها"}]},

    {"v": "59:8",
     "say": "A share is for the poor emigrants who were driven out of their homes and their property, seeking Allah's bounty and His pleasure, and supporting Allah and His Messenger — they are the truthful.",
     "sayAr": "ولفقراء المهاجرين نصيب: الذين طُردوا من بيوتهم وأُخذت أموالهم، وهم يطلبون فضلَ الله ورضاه، وينصرون دينه ورسوله، وهم أهلُ الصدق حقًّا.",
     "live": "The Quran describes people who lost their homes and property not as a burden but as 'the truthful', and gives them a right in the community's wealth. Treat refugees with the same honour: help them stand, and respect their wish to work and rebuild.",
     "liveAr": "يصف القرآن الذين فقدوا بيوتهم وأموالهم لا بأنّهم عبء، بل بأنّهم الصادقون، ويجعل لهم حقًّا في مال الجماعة. فعامل اللاجئين بالكرامة نفسها: ساعدهم على الوقوف، واحترم رغبتهم في العمل وإعادة البناء.",
     "ex": ["A refugee family moves into your area with nothing. Your mosque finds them furniture — and one of the brothers helps the father find work in his own trade, so he can provide for his family himself.",
            "A refugee doctor works as a cleaner while his qualifications are recognised. Instead of pity, a local doctor offers to help him with the exams and introduces him to colleagues."],
     "exAr": ["أسرةٌ لاجئة تسكن في حيّكم ولا تملك شيئًا. فيجمع لها المسجدُ الأثاث، ويساعد أحدُ الإخوة الأبَ في إيجاد عملٍ في مهنته، ليعيل أسرته بنفسه.",
              "طبيبٌ لاجئ يعمل في التنظيف إلى أن تُعادَل شهاداته. فبدل الشفقة يعرض عليه طبيبٌ من أهل البلد المساعدةَ في الامتحانات، ويعرّفه بزملائه."],
     "hadith": [{
         "en": "Anas said: when 'Abd ar-Rahman ibn 'Awf came to Madinah, the Prophet ﷺ made him a brother of Sa'd ibn ar-Rabi' of the Ansar, a wealthy man, who offered him half his wealth and help to marry. 'Abd ar-Rahman said: may Allah bless you in your family and your wealth — show me the market. And he came back from it with a profit.",
         "ar": "قال أنس: حين قدم عبدُ الرحمن بن عوف المدينة آخى النبيّ ﷺ بينه وبين سعد بن الربيع الأنصاريّ، وكان غنيًّا، فعرض عليه أن يقاسمه ماله ويزوّجه. فقال عبد الرحمن: «بارك الله لك في أهلك ومالك، دلوني على السوق»، فما رجع حتى ربح.",
         "src": "Sahih al-Bukhari 2049 — from Anas ibn Malik",
         "srcAr": "صحيح البخاري ٢٠٤٩ — عن أنس بن مالك رضي الله عنه"}]},

    {"v": "36:47",
     "say": "When they are told: spend from what Allah has given you, the disbelievers say to the believers: should we feed someone whom Allah would have fed if He had wished? You are clearly astray.",
     "sayAr": "إذا قيل للكافرين: أنفقوا ممّا أعطاكم الله، قالوا للمؤمنين ساخرين: أنعطي الطعامَ لمن كان الله قادرًا على إطعامه لو أراد؟ وأنتم تائهون عن الصواب تيهًا واضحًا.",
     "live": "This is the oldest excuse for not helping: 'if Allah wanted him fed, He would feed him'. But Allah's way of feeding the poor is often you. Do not use destiny to excuse what you were commanded to do with your own hands.",
     "liveAr": "هذا أقدمُ عذرٍ لترك المساعدة: لو أراد الله أن يُطعمه لأطعمه. لكنّ طريقة الله في إطعام الفقير كثيرًا ما تكون أنت. فلا تجعل القدرَ عذرًا لترك ما أُمرت أن تفعله بيدك.",
     "ex": ["Someone at work says the homeless 'chose their fate' and it is not our business. You answer gently that you might be the means Allah sends, and you start a monthly food collection.",
            "You catch yourself thinking that a struggling neighbour will 'be fine, Allah will provide'. You remember this verse, and you knock on his door with groceries."],
     "exAr": ["زميلٌ في العمل يقول إنّ المشرّدين «اختاروا مصيرهم» ولا شأن لنا بهم. فتجيبه بلطفٍ أنّك قد تكون السببَ الذي يرسله الله، وتبدأ جمعًا شهريًّا للطعام.",
              "تنتبه إلى أنّك تقول في نفسك عن جارٍ متعثّر: «سيكون بخير، الله يرزقه». فتتذكّر هذه الآية، وتطرق بابه ومعك ما يحتاجه من الطعام."]},

    {"v": "9:91",
     "say": "There is no blame on the weak, on the sick, or on those who find nothing to spend, if they are sincere to Allah and His Messenger. There is no path of blame against those who do good, and Allah is Forgiving, Merciful.",
     "sayAr": "لا إثمَ على الضعفاء، ولا على المرضى، ولا على الذين لا يجدون ما ينفقونه، إذا أخلصوا لله ورسوله. فالمحسنون لا يُلامون، والله غفورٌ رحيم.",
     "live": "Allah excuses the weak, the sick and the poor from what they cannot do — and still calls them 'those who do good' when their hearts are sincere. Never make a disabled or sick person feel lesser for what they cannot do; their sincerity may outweigh your effort.",
     "liveAr": "يعذر الله الضعفاءَ والمرضى والفقراء فيما لا يستطيعون، ويسمّيهم مع ذلك محسنين إذا صدقت قلوبهم. فلا تُشعر ذا الإعاقة أو المريض أبدًا بأنّه أقلّ بسبب ما لا يستطيعه، فصدقُه قد يرجح بجهدك.",
     "ex": ["A man in a wheelchair feels useless because he cannot help build the new mosque. The imam asks him to lead the du'a at the opening and to keep the donors' records — and reminds him of this verse.",
            "A sister with a chronic illness cannot fast in Ramadan and feels left out. Her family includes her fully at iftar, and she spends the days in dhikr and helping plan the meals."],
     "exAr": ["رجلٌ على كرسيٍّ متحرّك يشعر بأنّه بلا فائدة لأنّه لا يستطيع المشاركة في بناء المسجد الجديد. فيطلب منه الإمام أن يقود الدعاء في الافتتاح، وأن يتولّى سجلّات المتبرّعين، ويذكّره بهذه الآية.",
              "أختٌ مصابةٌ بمرضٍ مزمن لا تستطيع صيام رمضان، فتشعر بأنّها مُستبعدة. فتشركها أسرتها كاملًا في الإفطار، وتقضي هي أيّامها في الذكر والمساعدة في التخطيط للطعام."]},

    {"v": "16:70",
     "say": "Allah created you, then He takes you in death; and some of you are brought back to the weakest stage of life, so that after knowing much they know nothing. Allah is All-Knowing, All-Powerful.",
     "sayAr": "الله هو الذي أوجدكم، وهو الذي يميتكم، وبعضكم يطول عمره حتى يعود إلى أضعف مراحله، فينسى بعد العلم كلَّ شيء. والله عليمٌ قدير.",
     "live": "The strongest mind can return to the helplessness of a child. The Prophet ﷺ used to seek refuge from being returned to that stage. When it reaches someone you love, care for them with patience and honour — and remember that it could be you.",
     "liveAr": "أقوى العقول قد تعود إلى عجز الطفولة. وكان النبيّ ﷺ يستعيذ بالله من أن يُردّ إلى تلك المرحلة. فإذا بلغت من تحبّ فاعتنِ به بصبرٍ وإكرام، وتذكّر أنّها قد تكون أنت.",
     "ex": ["Your father, once a respected teacher, now forgets your name and asks the same question ten times. You answer each time as kindly as the first, and never speak about him in front of him as if he were not there.",
            "A family takes turns visiting their grandmother with dementia in her care home, reading Quran to her — the verses she memorised as a girl, which she still recites with them."],
     "exAr": ["والدك، المعلّمُ المحترم سابقًا، صار ينسى اسمك، ويسأل السؤال نفسه عشر مرّات. فتجيبه كلَّ مرّةٍ بلطف المرّة الأولى، ولا تتحدّث عنه أبدًا أمامه كأنّه غير موجود.",
              "أسرةٌ تتناوب على زيارة جدّتها المصابة بالخرف في دار الرعاية، فتقرأ عليها القرآن: الآيات التي حفظتها في صغرها، وما زالت تتلوها معهم."],
     "hadith": [{
         "en": "Sa'd ibn Abi Waqqas taught his sons words the Prophet ﷺ used to seek refuge with after the prayer: “O Allah, I seek refuge in You from cowardice, and I seek refuge in You from being returned to the weakest stage of life, and I seek refuge in You from the trials of this world, and I seek refuge in You from the punishment of the grave.”",
         "ar": "كان سعدُ بن أبي وقّاص يعلّم بنيه كلماتٍ كان النبيّ ﷺ يتعوّذ بهنّ دبرَ الصلاة: «اللهم إني أعوذ بك من الجبن، وأعوذ بك أن أرد إلى أرذل العمر، وأعوذ بك من فتنة الدنيا، وأعوذ بك من عذاب القبر».",
         "src": "Sahih al-Bukhari 2822 — from Sa'd ibn Abi Waqqas",
         "srcAr": "صحيح البخاري ٢٨٢٢ — عن سعد بن أبي وقّاص رضي الله عنه"}]},

    {"v": "69:33-34",
     "say": "He did not believe in Allah, the Most Great, and he did not urge the feeding of the poor.",
     "sayAr": "لم يكن يؤمن بربّه العظيم، ولم يكن يدعو الناس إلى إطعام الفقراء.",
     "live": "On the Day of Judgement, the reason given for one man's ruin puts two things side by side: not believing in Allah, and not even encouraging others to feed the poor. Feeding the hungry is not an extra; and if you cannot feed them yourself, you can still urge, organise and remind.",
     "liveAr": "في يوم القيامة يجمع السببُ المذكور لهلاك رجلٍ أمرين: أنّه لم يؤمن بالله، وأنّه لم يحثّ غيره حتى على إطعام المسكين. فإطعامُ الجائع ليس أمرًا زائدًا، وإن لم تستطع أن تُطعم بنفسك فبإمكانك أن تحثّ وتنظّم وتذكّر.",
     "ex": ["A student with no money to give organises a food drive at university, and fifty students bring food parcels for families in need.",
            "In the family group chat you share a local food bank's appeal every Ramadan, and your relatives give far more than you could have alone."],
     "exAr": ["طالبٌ لا يملك مالًا يتبرّع به، فينظّم حملةً لجمع الطعام في جامعته، فيُحضر خمسون طالبًا سلالَ طعامٍ لأسرٍ محتاجة.",
              "في مجموعة العائلة تنشر كلَّ رمضان نداءَ بنك الطعام في مدينتك، فيعطي أقاربك أكثر بكثيرٍ ممّا كنت تستطيع وحدك."]},
]

SWAPS = [
    ('tile: "Orphans, the poor, those who ask, workers and servants, the sick and the disabled — and the reward of caring for them.",',
     'tile: "Orphans, the poor, those who ask, workers and servants, the sick and the disabled, refugees and the very old — and the reward of caring for them.",'),
    ('tileAr: "اليتيم، والفقير، والسائل، والعامل والخادم، والمريض وذو الإعاقة، وأجر رعايتهم.",',
     'tileAr: "اليتيم، والفقير، والسائل، والعامل والخادم، والمريض وذو الإعاقة، واللاجئ والمسنّ، وأجر رعايتهم.",'),
]

if __name__ == "__main__":
    add("weak", ITEMS, SWAPS)
