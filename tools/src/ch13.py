from lib import *
TITLE = "Reformations and Religious Wars"
INTRO = "In 1517 a German monk named Martin Luther started a fight over [[indulgences|indulgences]] that split Western Christianity in two. The next 130 years brought new Protestant churches, a Catholic comeback, and some of the bloodiest wars in European history."
SECTIONS = [
S("Luther and the start of the Reformation","cross","""
Before the Reformation, **anticlericalism** (resentment of the clergy's wealth and privilege) was common. The spark was the sale of [[indulgences|indulgences]]: papal certificates promising to reduce time in purgatory. Sellers used slogans like "As soon as coin in coffer rings, the soul from purgatory springs." In **1517** Martin Luther, a professor, published his Ninety-five Theses attacking this practice. He argued that people are saved by **faith alone**, not by good works or buying indulgences, and that Scripture alone is the authority. Printing spread his ideas quickly. Luther was excommunicated and was called before the emperor at the Diet of Worms (1521).
"""),
S("Politics and the spread of Protestantism","crown","""
Two years after the Theses, **Charles V** (a nineteen-year-old Habsburg) became Holy Roman Emperor. He opposed Luther but was distracted by wars with France and the Ottoman Turks, and German princes protected Luther. Princes and city councils often decided religion for their territories. Charles called a Diet at Augsburg in 1530 to halt religious division. The [[protestant|Protestant]] label came from princes who "protested" attempts to stop reform. Ulrich Zwingli led reform in Zurich with the city council, saying Scripture is the sole basis of religious truth. [[anabaptists|Anabaptists]] insisted on adult baptism and separation of church from state and were persecuted.
"""),
S("John Calvin and Geneva","bulb","""
[[calvin|John Calvin]] was the most important second-generation reformer. His book The Institutes of the Christian Religion set out his ideas, and his Geneva became a model of strict moral discipline. His key teaching was [[predestination|predestination]]: God has decreed in advance who will be saved or damned. Calvinism spread to Scotland, France (the Huguenots), the Netherlands and England (the Puritans). It stressed intellectual seriousness and moral gravity.
"""),
S("England: Henry VIII, Mary and Elizabeth","crown","""
Henry VIII broke with Rome mainly because he wanted an annulment of his marriage to Catherine of Aragon (whose nephew was Emperor Charles V, so the pope wouldn't agree). Parliament made Henry head of the English church. Under his Catholic daughter Mary I (r. 1553-1558) hundreds of Protestants were executed, which turned the English against her. **Elizabeth I** chose a **middle course** between Catholic and Puritan extremes, creating the Anglican Church. Puritans wanted to "purify" it more. In 1588 Philip II's [[armada|Spanish Armada]], more than 130 ships, sailed to invade England and was defeated.
"""),
S("The Catholic Reformation","swords","""
The Catholic Church responded with the Catholic Reformation (also called the Counter-Reformation). The Council of Trent tackled abuses: bishops had to live in their dioceses, the sale of indulgences was forbidden, and doctrine was reaffirmed. The [[holyoffice|Holy Office]] (Inquisition) published the **Index of Prohibited Books**. The [[jesuits|Jesuits]], founded by Ignatius Loyola, were disciplined and flexible, becoming great teachers, missionaries and advisers to kings. New orders such as the Ursulines educated girls. Catholic reform also revived piety in places like Bohemia.
"""),
S("Wars of religion in France","fire","""
In France the Calvinists, called [[huguenots|Huguenots]], lived in cities like Paris, Lyon and Rouen. Religious wars shook France in the later 1500s, including the St. Bartholomew's Day Massacre. The moderate [[politiques|politiques]] put the unity of France above religion and favored accepting the Huguenots. In 1598 Henry IV issued the [[nantes|Edict of Nantes]], granting Huguenots toleration and ending the wars.
"""),
S("The Dutch Revolt","castle","""
Charles V had inherited the seventeen provinces of present-day Belgium and the Netherlands. His son Philip II, a strict Catholic, tried to impose Spanish rule and religious conformity; Calvinists rebelled and Philip sent 20,000 troops under the duke of Alva. The northern provinces formed the [[utrecht|Union of Utrecht]] (1579) and declared independence, forming the United Provinces of the Netherlands.
"""),
S("The witch hunts","skull","""
Religious tension and fear of divine wrath helped fuel witch-hunts in the 1500s-1600s. The idea of a witch changed to someone who made a pact with the Devil, and ideas about women shaped who was accused. Cheap pamphlets spread stories. As science and reason advanced, many began to doubt witchcraft.
"""),
]
TERMS = [
T("indulgences","Indulgences","Church certificates reducing punishment for sins, often sold for money.","Popes, sellers like Tetzel, Luther as critic.","Raising money; belief in purgatory.","Luther's attack on them started the Reformation.","Starting point.","scroll",True),
T("protestant","Protestant","Followers of reform movements that broke with Rome.","Lutherans, Calvinists, Anglicans.","Princes 'protested' attempts to halt reform.","New churches.","Key term.","cross",True),
T("anabaptists","Anabaptists","Radical Protestants who insisted on adult baptism.","Persecuted by Catholics and Protestants.","They wanted a church of believers separate from the state.","Many migrated to tolerant lands.","Radical reformers.","cross",False),
T("calvin","John Calvin","Second-generation reformer whose Geneva was a model Protestant city.","Calvin.","Wrote The Institutes of the Christian Religion.","Calvinism spread widely.","Key figure.","book",True),
T("predestination","Predestination","The teaching that God decided in advance who will be saved or damned.","Calvin.","Stress on God's power.","Shaped Calvinist moral seriousness.","Key term.","bulb",True),
T("armada","Spanish Armada","Philip II's 1588 fleet of 130+ ships sent against England.","Philip II vs Elizabeth I.","To restore Catholicism in England.","Defeated, weakening Spain.","Key term.","ship",True),
T("holyoffice","Holy Office","The Inquisition, which published the Index of Prohibited Books.","The Catholic Church.","To fight heresy.","Banned books even by humanists such as Erasmus.","Key term.","scroll",True),
T("jesuits","Jesuits","Catholic order founded by Ignatius Loyola.","Jesuits.","To renew Catholicism.","Became teachers, missionaries and royal confessors.","Key term.","hat",True),
T("huguenots","Huguenots","French Calvinists.","Huguenots vs Catholics.","Calvinist conversion in France.","Fought religious wars; protected by the Edict of Nantes.","Key term.","cross",True),
T("politiques","Politiques","French moderates who put peace and unity above religion.","Moderate Catholics.","They wanted an end to civil war.","Supported accepting Huguenots.","Key term.","scroll",True),
T("nantes","Edict of Nantes (1598)","Henry IV's decree granting toleration to Huguenots.","Henry IV.","To end the wars of religion.","Ended the wars for a time.","Key term.","scroll",True),
T("utrecht","Union of Utrecht (1579)","Alliance of northern Dutch provinces against Spain.","The northern provinces and Philip II.","Resistance to Spanish rule and Catholicism.","Led to the independent United Provinces.","Key term.","flag",True),
]
FT_ = [
FT("luther","Luther, indulgences and the Ninety-five Theses","indulgences"),
FT("spread","How politics shaped the Reformation in Germany","protestant"),
FT("calv","Calvin, Geneva and predestination","calvin"),
FT("eng","The Reformation in England and the Armada","armada"),
FT("cath","The Catholic Reformation and the Jesuits","jesuits"),
FT("fr","The French wars of religion and the Edict of Nantes","nantes"),
FT("dutch","The Dutch Revolt and the Union of Utrecht","utrecht"),
]
QUESTIONS = [
Q("luther","What practice did Luther first criticize openly?","The sale of indulgences","Priests marrying","Latin Mass","Pilgrimages","Indulgences were sold widely in Germany."),
Q("luther","What did indulgences promise?","Reduced time in purgatory","Free land","A pardon from the emperor","A place in government","Sellers used slogans about coins and souls."),
Q("luther","What year did Luther publish the Ninety-five Theses?","1517","1492","1555","1618","It began the Reformation."),
Q("luther","What is Luther's central teaching?","Salvation by faith alone and Scripture alone","Salvation by works","Salvation by indulgences","Predestination","He rejected papal authority."),
Q("spread","Why could Luther survive despite opposing the emperor?","German princes protected him and Charles V was distracted by wars","Charles V supported him","The pope protected him","He fled to England","Charles V faced France and the Ottomans."),
Q("spread","Who became Holy Roman Emperor in 1519?","Charles V","Philip II","Henry VIII","Ferdinand","He was a nineteen-year-old Habsburg."),
Q("spread","Who led Zurich's reform with the city council?","Ulrich Zwingli","Calvin","Luther","Knox","He said Scripture is the sole basis of truth."),
Q("spread","What did Anabaptists insist on?","Adult baptism","Infant baptism","Pope's authority","Indulgences","They were persecuted."),
Q("calv","What is predestination?","God decides in advance who is saved or damned","Salvation by works","Salvation by faith","Free will","Calvin taught it."),
Q("calv","Which book set out Calvin's ideas?","The Institutes of the Christian Religion","The Prince","Utopia","Ninety-five Theses","He lived in Geneva."),
Q("calv","Where did Calvinism spread?","Scotland, France, the Netherlands and England","Italy","Spain","Russia","Huguenots and Puritans were Calvinists."),
Q("eng","Why did Henry VIII break with Rome?","He wanted an annulment from Catherine of Aragon","He loved Luther","He wanted wealth only","He was Calvinist","Charles V opposed it."),
Q("eng","What middle path did Elizabeth I choose?","Between Catholic and Puritan extremes","Full Catholic","Full Puritan","No religion","She created the Anglican Church."),
Q("eng","What happened to the Spanish Armada in 1588?","It was defeated","It conquered England","It sank Dutch ships","It reached Calais","More than 130 ships sailed."),
Q("eng","Why was Mary I unpopular?","She executed several hundred Protestants","She was Protestant","She was weak","She was foreign","Her husband Philip II was unpopular too."),
Q("cath","What did the Index of Prohibited Books do?","Listed forbidden reading including works by Erasmus","Listed saints","Listed popes","Listed heretics","The Holy Office published it."),
Q("cath","Who were the Jesuits?","A disciplined Catholic order of teachers and missionaries","A Protestant group","A guild","A court","They influenced kings as confessors."),
Q("cath","What did the Council of Trent require of bishops?","To reside in their own dioceses","To marry","To tax","To fight","It also ended the sale of indulgences."),
Q("fr","Who were the Huguenots?","French Calvinists","French Catholics","English Puritans","Dutch rebels","They lived in cities like Paris and Lyon."),
Q("fr","Who were the politiques?","Moderates who put French unity above religion","Radical Catholics","Huguenots","Jesuits","They favored accepting Huguenots."),
Q("fr","What did the Edict of Nantes (1598) do?","Granted toleration to Huguenots","Banned Huguenots","Started the wars","Created a republic","Henry IV issued it."),
Q("dutch","Who sent 20,000 troops to the Low Countries under Alva?","Philip II","Charles V","Henry IV","Elizabeth","He wanted to pacify the Calvinists."),
Q("dutch","What was the Union of Utrecht (1579)?","Alliance of northern provinces that led to Dutch independence","A treaty with Spain","A church","A war","It formed the United Provinces."),
Q("dutch","Who inherited the seventeen provinces of the Netherlands?","Charles V","Philip II","Henry VIII","Louis XIV","He passed them to his son."),
M("cath","Match each Catholic Reformation item with its role:",[("Jesuits","Teachers and missionaries"),("Holy Office","Inquisition and Index of banned books"),("Council of Trent","Reformed abuses"),("Ursulines","Order that educated girls")],"The Catholic Church reformed itself."),
M("fr","Match each term with its meaning:",[("Huguenots","French Calvinists"),("Politiques","Moderates valuing unity"),("Edict of Nantes","Toleration decree of 1598"),("Union of Utrecht","Northern Dutch alliance")],"Terms from religious wars."),
Q("","What does anticlericalism mean?","Resentment of the clergy's wealth and privilege","Support for clergy","Atheism","Opposition to Protestants","It was common before the Reformation."),
Q("","Why were Protestant sects divided?","Doctrinal differences among Calvinists, Lutherans and others","Politics only","Language","Geography","This helped Catholic revival."),
Q("","What changed about the idea of a witch?","Witches were seen as making pacts with the Devil","They became healers","They were ignored","They became saints","Gender ideas shaped accusations."),
Q("","What did Puritans want?","To purify the Church of England","To restore Catholicism","To abolish religion","To follow Luther","They opposed Elizabeth's middle course."),
Q("","Who wrote against indulgences in 1517 and was excommunicated?","Martin Luther","Calvin","Zwingli","Erasmus","He was a professor."),
Q("","Which Spanish woman mystic and reformer represents Catholic revival?","Teresa of Avila","Joan of Arc","Elizabeth","Mary","She reformed Carmelites."),
Q("","What did cheap pamphlets do during witch trials?","Spread stories about cases","Defended witches","Banned trials","Taught science","Printers wanted sales."),
Q("","What did Catherine of Aragon's nephew do?","Charles V opposed Henry VIII's annulment","He supported it","He died","He became pope","He feared the stigma for his cousin Mary."),
Q("","What did the Reformation do to Christendom?","Split Western Christianity","United it","Ended Christianity","Created Islam","Protestant and Catholic churches resulted."),
Q("","What caused religious wars?","Disputes between Catholic and Protestant rulers and subjects","Trade","Food","Climate","Violence included riots and wars."),
Q("","What did Calvinists think about images in churches?","Pictures and statues were sacrilegious","They loved them","They were required","They were gold","They sometimes removed them."),
]
CH = dict(id=13, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FT_, questions=QUESTIONS)
