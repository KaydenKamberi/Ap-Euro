from lib import *

TITLE = "Life in the Era of Expansion (1650-1800)"
INTRO = "How did ordinary people live in the 1700s? This chapter covers marriage and family, children, fun and food, religion and medicine. Watch how village traditions loosened as people moved, read more and bought more. The tricky questions here mix up look-alike terms, so learn what makes each one different."

SECTIONS = [
S("Marriage and the family", "heart", """
- Western Europeans **married late** and lived in **nuclear families** (parents and children), unlike most other regions.
- Late marriage and cooperation gave **more equality between husband and wife**.
- **Domestic service** in another household was the most common job for girls.
- Marriage was a **public event** celebrated by the whole village, not a private choice.
- Key idea: the family was an economic team; couples married once they could support a household, which is why marriage came late.
"""),
S("Community controls and the illegitimacy explosion", "castle", """
- [[communitycontrols|Community controls]]: village cooperation and common action **policed sexual behavior** and pushed couples to marry.
- The [[charivari|charivari]]: a noisy **public shaming** of people who broke norms (for example, a mismatched couple).
- Result: **low illegitimacy** but many **pregnant brides**, since couples were expected to marry.
- Later 1700s: young people who **left home to work** escaped these controls, causing an [[illegitimacy|illegitimacy explosion]].
- Poor couples faced officials who feared more paupers and abandoned children.
- The pattern: strong village controls meant low illegitimacy; weak controls meant high illegitimacy.
"""),
S("Children, wet-nursing and abandonment", "heart", """
- Women married late but then had children quickly.
- [[wetnursing|Wet-nursing]]: sending babies to a **paid nurse**, common among **urban working and wealthy** women; Enlightenment thinkers **criticized** it.
- Wet-nursing raised infant deaths, one reason critics attacked it.
- Unwanted babies, often of single mothers, were abandoned as **foundlings**; some were killed (**infanticide**).
- The illegitimacy explosion meant more abandoned children in the later 1700s.
"""),
S("Education and Rousseau's Emile", "book", """
- Enlightenment educators saw **nature as good** and wanted to develop children's **natural qualities**.
- [[emile|Rousseau's Emile]] (1762): the most influential work on child rearing.
- Link to Chapter 16: Rousseau loved natural freedom for children but still wanted **rigid gender roles**.
- **Charity schools** (France from the 1660s) taught poor children catechism, reading and writing.
- Literacy rose, spreading new ideas even to ordinary people, but most peasants did **not** read the great Enlightenment works.
"""),
S("Popular culture: blood sports and carnival", "fire", """
- Leisure: storytelling, **fairs**, taverns and sports, mostly shared by the whole community.
- [[bloodsports|Blood sports]] like **bullbaiting and cockfighting** stayed popular with the masses.
- [[carnival|Carnival]]: reveling before Lent in **Catholic** Europe, when the **social order was turned upside down** (peasants dressed as nobles, masters served servants).
- Don't mix up: the **charivari** shamed rule-breakers; **carnival** briefly reversed the social order for fun.
"""),
S("Food and the just price", "coin", """
- Peasants ate mostly **bread** (in one French region, two pounds a day); townspeople ate more varied food.
- The **potato** became an important new food, adding calories for the poor.
- The [[justprice|just price]]: a price **fair to both buyers and producers**, set by government if needed. It was a moral idea, not a market one.
- Don't mix up: the **just price** is about fairness in food prices; the **consumer revolution** is about buying new goods for status and style.
"""),
S("The consumer revolution", "star", """
- From the **mid-1700s**, the [[consumerrev|consumer revolution]] flooded western European **cities** with goods: clothing, fashion, coffee, sugar.
- People used goods to show **individuality and status**.
- New **gender** distinctions appeared in what men and women bought.
- It was mainly an **urban** change; rural peasants still lived mostly on bread.
- Compare Chapter 17's **industrious revolution**: families worked more hours so they could afford these goods.
"""),
S("Religion: Pietism, Methodists and Jansenism", "cross", """
- Popular religion stayed strong and mixed with some Enlightenment ideas.
- Some Catholic rulers wanted monasteries and convents to be more **practical** and useful.
- [[pietism|Pietism]] (**Germany**, late 1600s): warm, **emotional** religion and the **priesthood of all believers**; drove **educational reforms in Prussia**.
- [[methodists|Methodists]] (**England**): **John Wesley**'s Holy Club at Oxford, mocked for its **methodical** devotion. After a 1738 conversion, Wesley **rejected predestination** and preached to ordinary people.
- [[jansenism|Jansenism]] (**France**): a **strict Catholic** sect that drew judicial nobles and parish priests.
- Don't mix up: Pietism = German Protestant; Methodism = English Protestant; Jansenism = French Catholic.
"""),
S("Medicine and smallpox inoculation", "plague", """
- **Faith healers** blamed evil spirits; **physicians** were costly and served the urban rich; **apothecaries** advertised cures; **surgeons** (often army surgeons) amputated limbs.
- Women's roles as healers and **midwives** eroded, though **Madame du Coudray** trained thousands of French midwives.
- Greatest triumph: [[inoculation|smallpox inoculation]], learned by **Lady Mary Wortley Montagu** in the **Ottoman Empire**. Risky (about 1 in 50 died) but it spread, and smallpox declined and eventually disappeared.
- Women still ran many hospitals and did most home nursing. Even simple wounds treated by surgeons could kill.
"""),
]

TERMS = [
T("communitycontrols","Community controls","Village cooperation that policed behavior.","Villagers.","Survival depended on cooperation.","Low illegitimacy, many pregnant brides.","Weakened when young people moved away.","castle",True),
T("charivari","Charivari","Noisy public shaming ritual.","Villagers.","Enforce norms.","Showed village control over marriage.","Shaming, not celebration.","castle",True),
T("illegitimacy","Illegitimacy explosion","Sharp rise in births outside marriage, later 1700s.","Young single women, often servants.","Young people left village controls.","More abandoned children.","Caused by loosening controls.","heart",True),
T("wetnursing","Wet-nursing","Sending babies to paid nurses.","Urban working and wealthy women.","Mothers worked or chose not to nurse.","Criticized by Enlightenment thinkers.","Urban practice.","heart",True),
T("emile","Emile (1762)","Rousseau's book on education.","Jean-Jacques Rousseau.","Nature is good.","Most influential child-rearing book.","Develop natural qualities.","book",True),
T("bloodsports","Blood sports","Animal fights like bullbaiting and cockfighting.","The masses.","Popular entertainment.","Stayed popular.","Popular, not elite, culture.","swords",True),
T("carnival","Carnival","Festival before Lent in Catholic Europe.","Villagers and townspeople.","Religious calendar.","Social order playfully reversed.","Reversal, not shaming.","star",True),
T("justprice","Just price","A price fair to buyers and producers.","Ordinary people, governments.","Moral economy.","Government should set prices if needed.","Moral, not market, pricing.","coin",True),
T("consumerrev","Consumer revolution","Flood of goods in cities from the mid-1700s.","Urban buyers.","Trade, rising demand.","Fashion, individuality, status.","Buying; the industrious revolution was working more.","coin",True),
T("pietism","Pietism","German Protestant movement of emotional faith.","German Protestants.","Reaction to dry religion.","Prussian educational reforms.","German and Protestant.","cross",True),
T("methodists","Methodists","Followers of John Wesley.","Wesley; ordinary English people.","Wesley's 1738 conversion.","Rejected predestination; reached the poor.","English and Protestant.","cross",True),
T("jansenism","Jansenism","Strict Catholic sect in France.","Judicial nobles, parish priests.","Desire for deep piety.","Spread among French elites.","French and Catholic.","cross",True),
T("inoculation","Smallpox inoculation","Deliberate mild infection to build immunity.","Lady Mary Wortley Montagu.","Learned in the Ottoman Empire.","Smallpox declined.","About 1 in 50 died, but it worked.","plague",True),
]

FINAL_TOPICS = [
FT("mar","Marriage, family and community controls","communitycontrols"),
FT("chi","Children, wet-nursing and education","wetnursing"),
FT("cul","Popular culture: blood sports and carnival","carnival"),
FT("con","The consumer revolution and just price","consumerrev"),
FT("rel","Religion: Pietism, Methodists and Jansenism","methodists"),
FT("med","Medicine and smallpox inoculation","inoculation"),
]

QUESTIONS = [
# marriage
Q("mar","What set western European families apart from other regions?",
 "Late marriage and nuclear households","Early marriage and extended households","Late marriage and extended households","Early marriage and nuclear households",
 "Late marriage plus nuclear families."),
Q("mar","What did community controls do?",
 "Policed sexual behavior and pushed couples to marry","Set fair prices for bread in village markets","Organized carnival celebrations before Lent","Ran charity schools for poor village children in France",
 "Village cooperation enforced norms."),
Q("mar","What was the charivari?",
 "A noisy public shaming of people who broke norms","A festival that reversed the social order before Lent","A village wedding celebration","A Catholic ritual before Lent",
 "Carnival reversed the social order."),
Q("mar","What caused the illegitimacy explosion of the later 1700s?",
 "Young people left home and escaped village controls","Governments banned marriage among the poor in all cities","Pietists rejected marriage as a sacrament","Wet-nursing made larger families possible",
 "Mobility loosened community controls."),
Q("mar","Under traditional community controls, which pattern was common?",
 "Low illegitimacy but many pregnant brides","High illegitimacy and few pregnant brides at weddings","Low illegitimacy and very early marriage","High illegitimacy and very late marriage",
 "Couples were expected to marry."),
Q("mar","What was the most common job for young girls?",
 "Domestic service in another household","Factory work in textile mills","Wet-nursing for wealthy urban families","Teaching in charity schools",
 "Service was the most common."),
M("mar","Match each term to its meaning:",
 [("Community controls","Village policing of behavior"),("Charivari","Public shaming ritual"),("Illegitimacy explosion","Rise in births outside marriage"),("Carnival","Social order turned upside down")],
 "Easy to mix up charivari and carnival."),
# children
Q("chi","What was wet-nursing?",
 "Sending babies to a paid nurse to be breast-fed","Training women as hospital nurses","Abandoning unwanted babies at city foundling homes","Feeding babies with goat's milk",
 "Enlightenment thinkers criticized it."),
Q("chi","Who most commonly used wet-nurses?",
 "Urban working and wealthy women","Rural peasant women","Nuns in convents","Rural midwives trained by Madame du Coudray",
 "City women who worked, and the rich."),
Q("chi","What did Enlightenment educators believe about children?",
 "Nature is good, so develop their natural qualities","Children were sinful and needed strict discipline","Children should work from an early age","Only boys needed education",
 "Rousseau's Emile is the key example."),
Q("chi","Which work was the most influential on child rearing?",
 "Rousseau's Emile","Locke's Essay","Voltaire's Candide","Wesley's Holy Club rules",
 "Published in 1762."),
Q("chi","What were foundlings?",
 "Abandoned babies, often of single mothers","Children sent to wet-nurses","Orphans taught to read in Catholic charity schools","Children of Methodist converts",
 "Some unwanted babies were killed (infanticide)."),
Q("chi","What did French charity schools teach poor children?",
 "Catechism, reading and writing","Latin, rhetoric, history and moral philosophy","Crafts for guild membership","Science and mathematics",
 "From the 1660s."),
M("chi","Match each practice to its description:",
 [("Wet-nursing","Paid nurse feeds the baby"),("Foundlings","Abandoned babies"),("Charity schools","Basic schooling for the poor"),("Emile","Rousseau's guide to education")],
 "Childhood in the 1700s."),
# culture
Q("cul","What happened during carnival?",
 "The social order was playfully turned upside down","Rule-breakers were publicly shamed by their neighbors","Prices were fixed at a just level","Peasants marched on the cities",
 "Shaming = charivari."),
Q("cul","Where was carnival celebrated?",
 "Catholic Europe, before Lent","Protestant Europe, after Easter","Only in royal courts","Only in English towns",
 "A Catholic festival."),
Q("cul","Which were popular blood sports?",
 "Bullbaiting and cockfighting","Fencing, jousting and royal hunting","Hunting and falconry","Boxing and wrestling",
 "Popular with the masses."),
Q("cul","How did rising literacy affect peasants?",
 "Ideas spread, but few read Enlightenment works","Most peasants read Voltaire and Rousseau","Literacy fell as schools closed","Only Catholic peasants learned to read",
 "Reading spread unevenly."),
Q("cul","How did carnival differ from the charivari?",
 "Carnival reversed rank; the charivari shamed rule-breakers","Carnival shamed rule-breakers; the charivari reversed the social order","Both were Protestant rituals","Both were run by governments",
 "Opposite purposes."),
# consumer
Q("con","What was the consumer revolution?",
 "A flood of goods in western cities from the mid-1700s","A peasant revolt against high bread prices","A sudden shift from bread to potatoes in most peasant diets","A government program setting fair prices",
 "Clothing, fashion, coffee, sugar."),
Q("con","What was the 'just price'?",
 "A price fair to both buyers and producers","A price set only by supply and demand in open markets","A tax on luxury goods","A price paid to wet-nurses",
 "A moral idea; government could enforce it."),
Q("con","What did people express through consumer goods?",
 "Individuality and status","Loyalty to the king","Religious devotion","Membership in a guild or trade",
 "Fashion showed who you were."),
Q("con","What did peasants mainly eat?",
 "Bread","Potatoes","Meat","Fish",
 "The potato was becoming important, but bread dominated."),
Q("con","How did the consumer revolution relate to the industrious revolution?",
 "Families worked more so they could buy more goods","Families worked fewer hours as factory goods became cheaper","Families stopped buying goods to save money","Families made all goods at home",
 "Links Chapter 17 and 18."),
Q("con","Which new food became important in this era?",
 "The potato","Maize bread","Rice","Wheat pasta",
 "A key new staple."),
# religion
Q("rel","What did Pietism stress?",
 "Warm, emotional faith and the priesthood of all believers","Strict Catholic discipline and deep piety","Predestination and moral discipline","Methodical devotion and open-air preaching to the English poor",
 "Jansenism = strict Catholic; Calvinism = predestination."),
Q("rel","How did John Wesley differ from Calvinists?",
 "He rejected predestination","He accepted Calvin's predestination","He rejected the Bible","He returned to Catholicism",
 "After his 1738 conversion."),
Q("rel","Why were Wesley's followers called Methodists?",
 "For their methodical devotion","For their new method of baptism","For founding methodical schools in Prussia","For their method of shaming sinners",
 "The name began as mockery."),
Q("rel","What was Jansenism?",
 "A strict Catholic sect in France","A German Protestant movement","An English Protestant movement led by Wesley","A Dutch Calvinist church",
 "It drew judicial nobles and priests."),
M("rel","Match each religious movement to its place and type:",
 [("Pietism","German Protestant"),("Methodism","English Protestant"),("Jansenism","French Catholic"),("Holy Club","Wesley's group at Oxford")],
 "The classic religion mix-up."),
Q("rel","Which movement drove educational reform in Prussia?",
 "Pietism","Methodism","Jansenism","The Holy Club",
 "German Pietists."),
# medicine
Q("med","Where did Lady Mary Wortley Montagu learn about smallpox inoculation?",
 "The Ottoman Empire","France","Prussia","England, her homeland",
 "She brought it to England."),
Q("med","How risky was early smallpox inoculation?",
 "About one in fifty died","About one in five patients died","About half died","It was completely safe",
 "Risky but effective."),
Q("med","Which medical practitioners usually treated wealthy city patients?",
 "Physicians","Surgeons","Apothecaries","Faith healers",
 "Physicians had costly training."),
Q("med","What did Madame du Coudray do?",
 "Trained thousands of French midwives","Ran the largest foundling hospital in Paris","Brought inoculation from Turkey","Founded a Pietist school",
 "Women's healing roles were eroding."),
Q("med","Who usually performed amputations?",
 "Surgeons, often army surgeons","Physicians, after long training","Apothecaries, as advertised","Midwives in village homes",
 "Even simple wounds could kill."),
]

CH = dict(id=18, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
