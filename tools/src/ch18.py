from lib import *
TITLE = "Life in the Era of Expansion"
INTRO = "How did ordinary people actually live in the 1700s? This chapter covers marriage and families, children, what people read, ate and wore, how they worshipped, and how they got treated when they were sick."
SECTIONS = [
S("Marriage and family","heart","""
Western Europeans married **late** and lived in **nuclear-family** households (parents and children), a pattern that set western Europe apart from other regions. Late marriage and a pattern of cooperation allowed a greater degree of equality between husband and wife. Service in another family's household was the most common job for girls.

In traditional villages, [[communitycontrols|community controls]] (cooperation and common action) policed sexual behavior; communities used rituals like the [[charivari|charivari]] (public shaming of people who broke social norms), and pressure to marry was strong. Low illegitimacy rates and many pregnant brides reflected this. Marriage was a public event with village celebrations. In the later 1700s these controls loosened, especially for young people who left home to work. The result was an [[illegitimacy|illegitimacy explosion]] in the second half of the century. Poor couples faced officials who feared more paupers and abandoned children.
"""),
S("Children and education","book","""
Women married late but then had children quickly. [[wetnursing|Wet-nursing]], sending a baby to a paid nurse, was common among wealthy and working women in cities, and Enlightenment thinkers criticized it. Unwanted children, often of single women, were abandoned as **foundlings**, and some were killed (infanticide). Enlightenment educators saw nature as positive and wanted to develop children's natural qualities. **Rousseau's Emile, or On Education (1762)** was one of the most influential works on child rearing. Charity schools (France from the 1660s) taught poor children catechism, reading and writing.
"""),
S("Popular culture: reading, sports and carnival","fire","""
Literacy rose, spreading new ideas even to ordinary people, though most peasants did not read the great Enlightenment works. Leisure included storytelling, fairs and sports. [[bloodsports|Blood sports]] like bullbaiting and cockfighting remained popular with the masses. [[carnival|Carnival]] was a time of reveling in Catholic Europe, when the social order was playfully turned upside down (peasants dressed as nobles, masters waited on servants).
"""),
S("Food and the consumer revolution","coin","""
Peasants ate mostly bread (in one French region two pounds a day), while townspeople had more varied diets. The humble **potato** became an important new food. Many believed in a [[justprice|just price]], a fair price for both consumers and producers, set by government if necessary. From the mid-1700s a [[consumerrev|consumer revolution]] brought a flood of consumer goods in western European cities: clothing, fashion, coffee, sugar, and more. People used goods to express individuality and status, and there were new gender distinctions in consumption.
"""),
S("Religion","cross","""
Popular religion mixed with Enlightenment ideas. Some Catholic rulers wanted monasteries and convents to be more practical. In Protestant lands, [[pietism|Pietism]] began in Germany in the late 1600s, calling for warm, emotional religion and the priesthood of all believers; Pietists were behind educational reforms in Prussia. In England, **John Wesley** formed the Holy Club at Oxford, whose members were mocked as [[methodists|Methodists]] for their methodical devotion. After a mystical conversion in 1738, Wesley rejected Calvinist predestination and appealed to ordinary people. In France, [[jansenism|Jansenism]], a strict Catholic sect, attracted many judicial nobles and parish priests.
"""),
S("Medical practice","plague","""
Medicine was a mixed bag. Faith healers believed illness came from evil spirits and used exorcism. **Physicians** had expensive training and treated mostly wealthy city patients. **Apothecaries** advertised cures in newspapers. **Surgeons**, often army surgeons on battlefields, amputated limbs; even simple wounds could kill. Women's traditional roles as healers and midwives eroded in the 1700s, though women ran many hospitals and did home nursing. Madame du Coudray trained thousands of French midwives.

The greatest triumph was against **smallpox**. Lady Mary Wortley Montagu learned about inoculation in the Ottoman Empire; it was risky (about one in fifty died) but spread, and smallpox eventually declined and disappeared.
"""),
]
TERMS = [
T("communitycontrols","Community controls","The cooperation and common action in traditional villages that policed behavior.","Villagers.","Village survival depended on cooperation.","Limited premarital sex and illegitimacy.","Key term.","castle",True),
T("charivari","Charivari","A noisy public shaming ritual for those who broke social norms.","Villagers.","To enforce community standards.","Showed community control over marriage and behavior.","Key term.","fire",True),
T("illegitimacy","Illegitimacy explosion","A big rise in births outside marriage in the later 1700s.","Young single women, especially servants.","Loosened community controls.","More abandoned children.","Key term.","heart",True),
T("wetnursing","Wet-nursing","Sending babies to paid nurses to be breast-fed.","Urban working and wealthy women.","Women needed to work or could not nurse.","Higher infant mortality, criticized by Enlightenment thinkers.","Key term.","heart",True),
T("bloodsports","Blood sports","Popular animal-fighting sports such as bullbaiting and cockfighting.","The masses.","Popular entertainment.","Remained popular.","Key term.","swords",True),
T("carnival","Carnival","A time of reveling before Lent in Catholic Europe.","Villagers and townspeople.","Religious calendar; release.","Social roles were reversed playfully.","Key term.","star",True),
T("justprice","Just price","The belief that prices should be fair to consumers and producers.","Ordinary people and governments.","Moral economy.","Government should impose prices if needed.","Key term.","coin",True),
T("consumerrev","Consumer revolution","A flood of consumer goods in cities from the mid-1700s.","Urban buyers.","Trade and rising demand.","New ideas of individuality and fashion.","Key term.","coin",True),
T("pietism","Pietism","A Protestant movement stressing warm emotional religion.","German Protestants.","Reaction to dry religion.","Educational reforms in Prussia.","Key term.","cross",True),
T("methodists","Methodists","Followers of John Wesley, named for their methodical devotion.","Wesley and ordinary people.","Wesley's conversion and rejection of predestination.","Spread to the poor and workers.","Key term.","cross",True),
T("jansenism","Jansenism","A strict Catholic sect originating in France.","Judicial nobles and priests.","Desire for deep piety.","Spread in French elite.","Key term.","cross",False),
]
FT_ = [
FT("mar","Marriage, family and community controls","communitycontrols"),
FT("chi","Children, wet-nursing and education","wetnursing"),
FT("cul","Popular culture: blood sports and carnival","carnival"),
FT("con","The consumer revolution and just price","consumerrev"),
FT("rel","Religion: Pietism, Methodists and Jansenism","methodists"),
FT("med","Medicine and smallpox inoculation"),
]
QUESTIONS = [
Q("mar","What distinguished western European society from much of the world?","Late marriage and nuclear-family households","Early marriage","Extended clans","Arranged polygamy","Women married late but had children quickly."),
Q("mar","What were community controls?","Village cooperation and common action that policed behavior","A tax","A law code","A guild","They limited premarital sex."),
Q("mar","What was a charivari?","A public shaming ritual for those who broke norms","A dance","A tax","A court","It enforced community standards."),
Q("mar","What was the illegitimacy explosion?","A big rise in births outside marriage in the later 1700s","A fall in births","A rise in marriage","A plague","Loosened controls allowed more choice."),
Q("chi","What was wet-nursing?","Sending infants to paid nurses","Hiring teachers","Midwifery","Using hospitals","Criticized by Enlightenment thinkers."),
Q("chi","Which work on child rearing was influential in 1762?","Rousseau's Emile","Locke's Essay","Smith's Wealth of Nations","Candide","It argued for developing children's natural qualities."),
Q("chi","What were foundlings?","Abandoned children","Orphans of war","Apprentices","Servants","Many were children of single women."),
Q("cul","What was carnival?","A time of reveling in Catholic Europe with reversed roles","A church service","A trade fair","A war","Peasants dressed as nobles."),
Q("cul","Which were popular blood sports?","Bullbaiting and cockfighting","Football","Tennis","Chess","They remained popular with the masses."),
Q("con","What is a 'just price'?","A fair price protecting consumers and producers, imposed by government if needed","The highest price","A free-market price","A tax","It reflected moral economy."),
Q("con","What was the consumer revolution?","A flood of consumer goods in cities from the mid-1700s","A strike","A war","A tax revolt","It encouraged individuality."),
Q("con","Which food became an important new food for the poor?","The potato","Rice","Tea","Pasta","It provided a good new food source."),
Q("rel","What did Pietism emphasize?","Warm, emotional religion and the priesthood of all believers","Ritual","Rationalism","Predestination","It began in Germany."),
Q("rel","How did the Methodists get their name?","They were mocked for being methodical in devotion","From Methodius","From Methodist church","From a city","John Wesley's Holy Club at Oxford."),
Q("rel","What did Wesley reject?","Calvinist predestination","Christianity","The Bible","The church","He offered salvation to all."),
Q("rel","What was Jansenism?","A strict Catholic sect from France","A Protestant sect","A pagan cult","A political party","It attracted judicial nobles."),
Q("med","What was the greatest medical triumph of the 1700s?","Inoculation against smallpox","Antibiotics","Anesthesia","Surgery","It spread from the Ottoman world."),
Q("med","Who introduced smallpox inoculation to Britain from the Ottoman world?","Lady Mary Wortley Montagu","Jenner","Madame du Coudray","Florence Nightingale","She learned of it while her husband was ambassador."),
Q("med","Who trained thousands of French midwives?","Madame du Coudray","Montagu","Wesley","Curie","She was a skilled midwife and surgeon's guild member."),
Q("med","What did army surgeons do?","Amputated limbs to reduce death","Cured plague","Delivered babies","Taught Latin","They had endless practice."),
M("con","Match each term with its meaning:",[("Just price","Fair price protecting both sides"),("Consumer revolution","Flood of consumer goods"),("Blood sports","Bullbaiting and cockfighting"),("Carnival","Reveling with reversed roles")],"Popular culture and consumption."),
M("rel","Match each religious movement with its description:",[("Pietism","Warm emotional Protestantism from Germany"),("Methodists","Followers of John Wesley"),("Jansenism","Strict French Catholic sect"),("Faith healers","Exorcised evil spirits")],"Religion in the 1700s."),
M("mar","Match each term with its meaning:",[("Charivari","Public shaming ritual"),("Community controls","Village cooperation policing behavior"),("Illegitimacy explosion","Rise in births outside marriage"),("Wet-nursing","Paid breast-feeding for infants")],"Family life in the 1700s."),
Q("","Why did poor couples find it hard to marry?","Officials feared more paupers and abandoned children","Priests banned it","Taxes","War","They needed approval."),
Q("","What was the most common job for girls?","Service in another family's household","Factory work","Farming","Teaching","Even middle-class families sent daughters."),
Q("","Which women's role eroded in the 1700s?","Midwives and healers","Nuns","Teachers","Servants","Men gained training and guilds."),
Q("","What did Enlightenment thinkers say about wet-nursing?","It robbed society of reaching its potential","It was good","It was required","It was ignored","They criticized it."),
Q("","What did peasants in Beauvais eat daily?","About two pounds of bread","Meat","Rice","Cake","Bread washed down with water, wine or beer."),
Q("","What did physicians' training cost mean?","They came mostly from prosperous families","They were poor","They treated peasants","They were women","They treated mainly wealthy urban patients."),
Q("","How risky was smallpox inoculation?","About one in fifty died","None","Half","All","It was widely condemned at first."),
Q("","What distinguished the Pietist reforms in Prussia?","Educational reforms","Military reforms","Trade","Taxes","Pietists were responsible for them."),
Q("","What did literacy rising do?","Spread new ideas to ordinary people","Banned books","Closed schools","Ended festivals","Even ordinary people assimilated some ideals."),
Q("","What did charity schools in France teach?","Catechism, prayers, reading and writing","Latin","Science","Trade","They began in the 1660s."),
Q("","What did consumer goods help people express?","Individuality and self-expression","Wealth only","Religion","Politics","Clothing was a chief indicator."),
Q("","What did breast-feeding do for births?","Delayed pregnancy by delaying ovulation","Ensured it","Had no effect","Prevented marriage","It wasn't foolproof."),
Q("","Which diet was less monotonous?","Small traders and artisans in towns","Peasants","Nobles","Soldiers","Peasants ate mostly bread."),
Q("","What did Wesley organize at Oxford?","The Holy Club","A school","A hospital","A parliament","Members were called Methodists."),
Q("","What were traditional healers' beliefs about illness?","Evil spirits caused illness and had to be exorcised","Germs cause illness","Water causes illness","Stars cause illness","Faith healers used exorcism."),
]
QUESTIONS += [
Q("cul","Which activity was part of popular leisure in the 1700s?","Storytelling, fairs, festivals and sports","Only church services","Only reading novels","Only hunting","Leisure was lively across classes."),
]
CH = dict(id=18, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FT_, questions=QUESTIONS)
