# -*- coding: utf-8 -*-
"""Women and men: nine more cards (1 December 2026)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from life_add import add

ITEMS = [
    {"v": "28:7",
     "say": "Allah inspired the mother of Musa: nurse him, and when you fear for him, put him into the river — do not fear and do not grieve; We will bring him back to you and make him one of the messengers.",
     "sayAr": "ألهم الله أمَّ موسى أن تُرضع طفلها، فإذا خافت عليه وضعته في النهر، ووعدها ألّا يصيبها خوفٌ ولا حزن، فهو سيعيده إليها، ويجعله رسولًا من رسله.",
     "live": "A mother's fear for her child is not weak faith — Allah spoke to that fear and gave her a promise. Do everything in your hands for your children, then leave them in Allah's keeping: His protection is safer than your arms.",
     "liveAr": "خوفُ الأمّ على ولدها ليس ضعفًا في الإيمان، فقد خاطب الله هذا الخوف ووعدها. فافعل لأولادك كلَّ ما في يدك، ثم استودعهم الله، فحفظُه أوثقُ من ذراعيك.",
     "ex": ["A mother's son is leaving to study abroad, and she cannot sleep for worry. She prepares him well, teaches him the travel du'a, says: I leave you in Allah's keeping — and lets him go.",
            "A mother whose baby needs an operation signs the forms with shaking hands. She remembers the mother of Musa, who put her baby in the river trusting Allah's promise, and she prays and lets the doctors do their work."],
     "exAr": ["أمٌّ يسافر ابنها للدراسة في الخارج، فلا تنام من القلق. فتجهّزه جيّدًا، وتعلّمه دعاء السفر، ثم تقول له: أستودعك الله، وتتركه يمضي.",
              "أمٌّ يحتاج طفلها إلى عمليّةٍ جراحيّة، فتوقّع الأوراق بيدٍ ترتجف. فتتذكّر أمَّ موسى التي وضعت رضيعها في النهر واثقةً بوعد الله، فتدعو، وتترك الأطبّاء يعملون."]},

    {"v": "19:23-26",
     "say": "The pains of labour drove Maryam to the trunk of a palm tree, and she said: I wish I had died before this and been completely forgotten. Then a voice called her from below: do not grieve — your Lord has set a stream beneath you; shake the palm trunk towards you and fresh, ripe dates will fall; so eat and drink and be at peace.",
     "sayAr": "حين اشتدّ على مريم ألمُ الولادة لجأت إلى جذع نخلة، وتمنّت لو ماتت قبل ذلك وطواها النسيان. فناداها صوتٌ من أسفل منها يواسيها: أجرى ربُّك تحتك ماءً، وإن هززتِ الجذع سقط عليك رُطَبٌ طريّ، فكُلي واشربي، ولتطب نفسك.",
     "live": "Allah did not tell Maryam that her pain was nothing. He comforted her, gave her water and food, and told her to eat, drink and rest. A woman in pregnancy and childbirth deserves comfort, food and care — not blame for her tears.",
     "liveAr": "لم يقل الله لمريم إنّ ألمها لا شيء، بل واساها، وأعطاها الماء والطعام، وأمرها أن تأكل وتشرب وترتاح. فالمرأة في الحمل والولادة تستحقّ المواساة والطعام والرعاية، لا اللومَ على دموعها.",
     "ex": ["After a hard birth, a new mother cries and says she cannot cope. Her husband does not tell her to be strong; he walks the baby at night, brings her food, and makes sure she sleeps.",
            "A woman in the last weeks of pregnancy is expected to cook for twenty guests at Eid. Her husband's family take over the kitchen and tell her to sit, eat and rest."],
     "exAr": ["بعد ولادةٍ صعبة تبكي الأمّ وتقول إنّها لا تحتمل. فلا يقول لها زوجها: كوني قويّة، بل يحمل الطفل في الليل ويهدّئه، ويحضر لها الطعام، ويحرص على أن تنام.",
              "امرأةٌ في أسابيع حملها الأخيرة يُنتظر منها أن تطبخ لعشرين ضيفًا في العيد. فيتولّى أهلُ زوجها المطبخ، ويقولون لها: اجلسي، وكلي، واستريحي."]},

    {"v": "11:71-73",
     "say": "Ibrahim's wife was standing there, and she laughed; and the angels gave her the good news of Ishaq, and after him Ya'qub. She said: how can I bear a child when I am an old woman and my husband is an old man? They answered: do you wonder at Allah's decree? Allah's mercy and His blessings be upon you, people of the house.",
     "sayAr": "كانت امرأةُ إبراهيم قائمةً فضحكت، فبشّرتها الملائكة بإسحاق، وبيعقوب من بعده. فعجبت: كيف تلد وهي عجوز، وزوجها شيخٌ كبير؟ فقالوا لها: كيف تعجبين ممّا قضاه الله؟ ثم دعوا لها ولأهل بيتها بالرحمة والبركة.",
     "live": "The angels gave the news to Ibrahim's wife herself, answered her question to her face, and counted her among 'the people of the house'. The commentators took from this that a man's wife is part of his household in honour, not a guest in it. And nothing is too late for Allah.",
     "liveAr": "بشّرت الملائكةُ امرأةَ إبراهيم نفسها، وأجابت سؤالها في وجهها، وعدّتها من «أهل البيت». وأخذ المفسّرون من هذا أنّ زوجة الرجل من أهل بيته في الكرامة، لا ضيفةٌ فيه. ولا شيء يفوت أوانُه عند الله.",
     "ex": ["A couple who have waited many years for a child are told by relatives to give up. They keep praying, remembering that Ibrahim's wife was given Ishaq when she was old.",
            "In a family meeting about the house, the husband's brothers talk over his wife as if she were a guest. He stops them: she is the household, and her view is asked first."],
     "exAr": ["زوجان انتظرا الولد سنواتٍ طويلة، ويقول لهما الأقارب أن ييأسا. فيستمرّان في الدعاء، متذكّرين أنّ امرأة إبراهيم رُزقت إسحاق وهي عجوز.",
              "في اجتماعٍ عائليّ عن شؤون البيت يتكلّم إخوة الزوج متجاهلين زوجته كأنّها ضيفة. فيوقفهم: هي أهلُ البيت، ورأيها يُسأل أوّلًا."]},

    {"v": "27:44",
     "say": "The Queen of Sheba was told to enter the palace. When she saw its floor she thought it was deep water and lifted her dress, and Sulayman told her it was a floor made smooth with glass. She said: my Lord, I have wronged myself, and I submit, with Sulayman, to Allah, the Lord of the worlds.",
     "sayAr": "دُعيت ملكةُ سبأ إلى دخول القصر، وحين رأت أرضه ظنّتها ماءً عميقًا، فرفعت ثوبها عن ساقيها، فأخبرها سليمان أنّه بلاطٌ أملس من زجاج. فاعترفت بأنّها كانت ظالمةً لنفسها، وأعلنت أنّها تُسلم لله، ربِّ الخلق كلّهم، كما أسلم سليمان.",
     "live": "A woman ruled a kingdom, consulted her advisers before deciding (27:32), and judged wisely — and when she saw the truth she admitted her mistake at once. She submitted to Allah 'with Sulayman': two servants of the same Lord. Admitting you were wrong is a strength, for women and men alike.",
     "liveAr": "امرأةٌ حكمت مملكة، وشاورت قومها قبل أن تقرّر (٢٧: ٣٢)، وأحسنت التقدير، وحين رأت الحقّ اعترفت بخطئها في الحال. وأسلمت لله «مع سليمان»، فصارا عبدين لربٍّ واحد. فالاعتراف بالخطأ قوّة، للمرأة والرجل معًا.",
     "ex": ["A woman manager realises that a decision she defended for months was wrong. In the next meeting she says so plainly and changes course — and her team trusts her more.",
            "Before deciding whether to move the family to another city, a mother gathers her grown children, hears each of them out, and only then decides."],
     "exAr": ["مديرةٌ تدرك أنّ قرارًا دافعت عنه أشهرًا كان خطأً. فتقول ذلك بوضوحٍ في الاجتماع التالي وتغيّر المسار، فتزداد ثقةُ فريقها بها.",
              "قبل أن تقرّر الانتقال بالأسرة إلى مدينةٍ أخرى، تجمع أمٌّ أولادها الكبار، وتسمع من كلّ واحدٍ منهم، ثم تقرّر."]},

    {"v": "66:10",
     "say": "Allah gives the wives of Nuh and Lut as an example for those who disbelieve: they were married to two of His righteous servants and betrayed them, and their husbands could not help them at all against Allah; it was said to them: enter the Fire with those who enter it.",
     "sayAr": "ضرب الله زوجتَي نوحٍ ولوط مثلًا للكافرين: كانتا عند عبدين صالحين من عباده فخانتاهما، فلم يدفع عنهما قربُهما من النبيّين شيئًا من عذاب الله، ومصيرُهما النارُ مع أهلها.",
     "live": "Being married to a prophet did not save these two, and being married to Pharaoh did not ruin the woman in the very next verse (66:11). Every person, woman or man, answers for their own faith: a wife is not counted righteous because of her husband, and not lost because of him.",
     "liveAr": "لم ينفع هاتين الزوجتين أنّهما عند نبيّين، ولم يضرّ امرأةَ فرعون، في الآية التالية مباشرة، أنّها عند طاغية. فكلّ إنسان، رجلًا أو امرأة، يُسأل عن إيمانه هو: فلا تُحسب الزوجة صالحةً بصلاح زوجها، ولا تهلك بسببه.",
     "ex": ["A woman married to a pious scholar stops praying herself, thinking his goodness covers the household. She realises that she will stand before Allah alone, and returns to her prayers.",
            "A woman whose husband drinks and gambles is pitied by everyone as 'ruined'. She keeps her own prayers and character, knowing that his sins are not written on her page."],
     "exAr": ["امرأةٌ زوجها عالمٌ تقيّ، فتتهاون هي في صلاتها، ظانّةً أنّ صلاحه يكفي البيت كلّه. ثم تدرك أنّها ستقف بين يدي الله وحدها، فتعود إلى صلاتها.",
              "امرأةٌ زوجها يشرب الخمر ويقامر، والجميع يشفق عليها كأنّها «ضاعت». فتحافظ على صلاتها وأخلاقها، وهي تعلم أنّ ذنوبه لا تُكتب في صحيفتها."],
     "note": "The betrayal was in religion, not in chastity: the commentators, from Ibn Abbas onwards, said no prophet's wife ever committed adultery — these two did not share their husbands' faith.",
     "noteAr": "الخيانةُ هنا في الدين لا في العِرض: قال المفسّرون، من ابن عبّاس فمن بعده، إنّ امرأة نبيٍّ لم تقع في الفاحشة أبدًا، وإنّما لم تؤمن هاتان بما آمن به زوجاهما."},

    {"v": "60:10",
     "say": "When believing women come to you as emigrants, test them — Allah knows best what faith they hold; and if you find them believers, do not send them back to the disbelievers.",
     "sayAr": "إذا جاءت النساءُ المؤمنات مهاجرات فاختبروا صدقهنّ، والله يعلم ما في قلوبهنّ، فإن تبيّن لكم إيمانهنّ فلا تُعيدوهنّ إلى الكفّار.",
     "live": "Allah made an exception for women in a treaty the Prophet ﷺ himself had signed: a woman who fled for her faith was not to be handed back. Never push a woman back into a place where her faith or her safety is in danger.",
     "liveAr": "استثنى الله النساءَ من صلحٍ وقّعه النبيّ ﷺ نفسه: فالمرأة التي فرّت بدينها لا تُسلَّم. فلا تدفع امرأةً إلى العودة إلى مكانٍ يُهدَّد فيه دينها أو أمنها.",
     "ex": ["A woman who became Muslim is pressured by her old community to come back and give up her faith. The sisters at her new mosque find her somewhere safe to stay and stand by her.",
            "A sister who fled a home where she was being hurt asks the mosque for help. The imam does not send her back with a talk about patience; he helps her find a safe place and a scholar to advise her."],
     "exAr": ["امرأةٌ أسلمت، ويضغط عليها مجتمعها القديم لتعود وتترك دينها. فتجد لها أخواتُ مسجدها الجديد مكانًا آمنًا تسكنه، ويقفن معها.",
              "أختٌ هربت من بيتٍ كانت تُؤذى فيه، وطلبت العون من المسجد. فلا يعيدها الإمام بموعظةٍ عن الصبر، بل يساعدها في إيجاد مكانٍ آمن، وعالمٍ ينصحها."],
     "hadith": [{
         "en": "During the truce of al-Hudaybiyyah the Prophet ﷺ returned every man who came to him, even Muslims, as the treaty required. Then believing women came as emigrants — among them Umm Kulthum bint 'Uqbah, a young woman. Her family came asking him to return her, and he did not return her, because of what Allah had revealed about them.",
         "ar": "في صلح الحديبية كان النبيّ ﷺ يردّ كلَّ رجلٍ يأتيه ولو كان مسلمًا، كما نصّ الصلح. ثم جاءت المؤمناتُ مهاجرات، ومنهنّ أمُّ كلثوم بنت عقبة بن أبي معيط وهي شابّة، فجاء أهلُها يسألون النبيَّ ﷺ أن يردّها إليهم، فلم يردّها، لِما أنزل الله فيهنّ.",
         "src": "Sahih al-Bukhari 2711 — from al-Miswar ibn Makhramah and Marwan ibn al-Hakam",
         "srcAr": "صحيح البخاري ٢٧١١ — عن المسور بن مخرمة ومروان بن الحكم"}]},

    {"v": "24:4",
     "say": "Those who accuse chaste women and then do not bring four witnesses: give them eighty lashes, never accept their testimony again — they are the ones who defy Allah.",
     "sayAr": "من رمى امرأةً عفيفةً بالفاحشة ولم يأتِ بأربعة شهودٍ على قوله، فعقوبته ثمانون جلدة، ولا تُقبل شهادته بعد ذلك أبدًا، فهو خارجٌ عن طاعة الله.",
     "live": "A woman's reputation is guarded by one of the heaviest rulings in the Quran: an accusation without four witnesses is itself the crime. Never start, repeat, forward or laugh at a rumour about a woman's honour.",
     "liveAr": "سمعةُ المرأة محروسةٌ بواحدٍ من أشدّ الأحكام في القرآن: فالاتّهام بلا أربعة شهود هو نفسه الجريمة. فلا تبدأ إشاعةً عن عِرض امرأة، ولا تكرّرها، ولا تنشرها، ولا تضحك منها.",
     "ex": ["A voice note goes round the family group saying a young woman was seen with a man. You do not forward it; you reply that no one may say this without proof, and you delete it.",
            "After a divorce, a man's relatives start hinting about his ex-wife's character. He stops them firmly: whatever went wrong between us, her honour is not to be touched."],
     "exAr": ["رسالةٌ صوتيّة تنتشر في مجموعة العائلة تقول إنّ شابّةً شوهدت مع رجل. فلا تعيد إرسالها، وتكتب أنّه لا يجوز قول هذا بلا دليل، وتحذفها.",
              "بعد الطلاق يبدأ أقاربُ الرجل يلمّحون إلى أخلاق طليقته. فيوقفهم بحزم: مهما حدث بيننا، فعِرضُها لا يُمسّ."],
     "hadith": [{
         "en": "The Prophet ﷺ said: “Avoid the seven destroyers.” They asked what they were, and he named them — among them: “accusing chaste, unsuspecting believing women.”",
         "ar": "قال النبيّ ﷺ: «اجتنبوا السبع الموبقات»، قالوا: وما هنّ؟ فذكرها، ومنها: «وقذف المحصنات المؤمنات الغافلات».",
         "src": "Sahih al-Bukhari 2766 — from Abu Hurayrah",
         "srcAr": "صحيح البخاري ٢٧٦٦ — عن أبي هريرة رضي الله عنه"}]},

    {"v": "2:222",
     "say": "They ask you about menstruation. Say: it is a discomfort, so keep away from intercourse with women during it and do not approach them until they are clean. Allah loves those who turn back to Him often, and those who keep themselves pure.",
     "sayAr": "سأل الصحابةُ عن الحيض، فجاء الجواب أنّه أذًى، وأنّ الزوج يجتنب جماعَ زوجته في أيّامه حتى تطهر. والله يحبّ من يرجع إليه كثيرًا، ومن يحرص على الطهارة.",
     "live": "The verse forbids one thing during a woman's period — intercourse — and the Prophet ﷺ said: do everything else. She is not to be shunned: eat with her, sit with her, sleep beside her, and never make her ashamed of how Allah created her.",
     "liveAr": "تمنع الآية في الحيض شيئًا واحدًا هو الجماع، وقال النبيّ ﷺ: اصنعوا كلَّ شيءٍ غيره. فلا تُجتنب المرأة في أيّامها: كُل معها، واجلس معها، ونم بجانبها، ولا تُشعرها أبدًا بالخجل ممّا خلقها الله عليه.",
     "ex": ["In some homes a woman on her period is kept out of the kitchen and made to eat alone. A young husband explains to his family what the Prophet ﷺ said, and his wife eats with everyone.",
            "A girl is embarrassed by her first period and hides it from her parents. Her mother speaks to her warmly, explains which acts of worship she pauses in those days and which she keeps, like dhikr and du'a, and tells her it is a sign she has grown up."],
     "exAr": ["في بعض البيوت تُمنع المرأة الحائض من دخول المطبخ، وتأكل وحدها. فيشرح زوجٌ شابّ لأهله ما قاله النبيّ ﷺ، فتأكل زوجته مع الجميع.",
              "فتاةٌ تخجل من حيضتها الأولى وتخفيها عن والديها. فتكلّمها أمّها بحنان، وتشرح لها ما تتركه من العبادات في تلك الأيّام وما تستمرّ عليه كالذكر والدعاء، وتخبرها أنّها علامةُ بلوغها."],
     "hadith": [{
         "en": "Anas said that among the Jews of Madinah, when a woman had her period they would not eat with her or live with her in the house. The Companions asked the Prophet ﷺ, and Allah revealed this verse; then he ﷺ said: “Do everything except intercourse.”",
         "ar": "قال أنس: كان اليهودُ إذا حاضت المرأةُ فيهم لم يؤاكلوها، ولم يساكنوها في البيوت، فسأل الصحابةُ النبيَّ ﷺ، فأنزل الله هذه الآية، فقال ﷺ: «اصنعوا كل شيء إلا النكاح».",
         "src": "Sahih Muslim 302 — from Anas ibn Malik",
         "srcAr": "صحيح مسلم ٣٠٢ — عن أنس بن مالك رضي الله عنه"}]},

    {"v": "47:19",
     "say": "Know that there is no god but Allah, and ask forgiveness for your sin, and for the believing men and the believing women. Allah knows where you move about and where you come to rest.",
     "sayAr": "اعلم أنّه لا معبود بحقٍّ إلا الله، واستغفر لنفسك، ولكلّ مؤمنٍ ومؤمنة، والله يعلم أين تتقلّبون وأين تستقرّون.",
     "live": "The Prophet ﷺ was commanded to ask forgiveness for the believing women in plain words, beside the men. Put them in your du'a: your mother, your wife, your daughters, your sisters — and every believing woman you will never meet.",
     "liveAr": "أُمر النبيّ ﷺ أن يستغفر للمؤمنات صراحةً إلى جانب المؤمنين. فاذكرهنّ في دعائك: أمّك، وزوجتك، وبناتك، وأخواتك، وكلّ مؤمنةٍ لن تلقاها.",
     "ex": ["In the last sitting of every prayer, before the salam, you add: O Allah, forgive the believing men and the believing women, the living and the dead.",
            "A man whose mother has died writes down the women who raised and taught him — his grandmother, his aunt, his first Quran teacher — and prays for each of them by name every Friday."],
     "exAr": ["في الجلسة الأخيرة من كلّ صلاة، قبل السلام، تضيف: اللهمّ اغفر للمؤمنين والمؤمنات، الأحياء منهم والأموات.",
              "رجلٌ ماتت أمّه، فيكتب أسماءَ النساء اللواتي ربّينه وعلّمنه: جدّته، وخالته، ومعلّمته الأولى للقرآن، ويدعو لكلّ واحدةٍ منهنّ باسمها كلَّ جمعة."]},
]

SWAPS = [
    ('tile: "The same reward for the same deeds, the worth of a daughter, the women the Quran holds up as examples, women\'s own pledge, and modesty for both.",',
     'tile: "The same reward for the same deeds, the worth of a daughter, the women the Quran holds up as examples, women\'s own pledge, their honour protected, and modesty for both.",'),
    ('tileAr: "الجزاء نفسه على العمل نفسه، وقيمة البنت، والنساء اللواتي جعلهنّ القرآن قدوة، وبيعة النساء، والحياء للرجل والمرأة.",',
     'tileAr: "الجزاء نفسه على العمل نفسه، وقيمة البنت، والنساء اللواتي جعلهنّ القرآن قدوة، وبيعة النساء، وحماية أعراضهنّ، والحياء للرجل والمرأة.",'),
]

if __name__ == "__main__":
    add("women", ITEMS, SWAPS)
