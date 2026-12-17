from lib import *

TITLE = "Reformations and Religious Wars (1500-1600)"
INTRO = "In 1517 Martin Luther attacked indulgences and split Western Christianity. Princes, kings and city councils decided how reform spread, the Catholic Church fought back with its own reform, and religious wars tore through France and the Netherlands. For each reformer, ruler and treaty, learn who, what they believed or did, and which look-alike it gets confused with."

SECTIONS = [
S("Luther, indulgences and the Ninety-five Theses", "cross", """
- Background: **anticlericalism**, resentment of the clergy's wealth and privilege.
- The spark: selling [[indulgences|indulgences]], papal certificates said to cut time in **purgatory** ("As soon as coin in coffer rings...").
- **1517:** Martin **Luther**, a professor, posted the **Ninety-five Theses**.
- Core ideas: salvation by **faith alone** (not good works or buying indulgences) and **Scripture alone** as authority.
- **Printing** spread his ideas fast. Luther was **excommunicated** and called before the emperor at the **Diet of Worms (1521)**.
"""),
S("How politics shaped the Reformation in Germany", "crown", """
- **Charles V** (Habsburg) became emperor at nineteen. He opposed Luther but was **distracted by wars with France and the Ottomans**.
- **German princes protected Luther**; princes and city councils often chose their territory's religion.
- Charles called a **Diet at Augsburg (1530)** to stop the religious split; it failed.
- The name [[protestant|Protestant]] came from princes who **protested** attempts to halt reform.
- **Zwingli** led reform in **Zurich** with the city council: Scripture as the sole basis of truth.
- [[anabaptists|Anabaptists]]: **adult baptism** (only believers who choose faith) and **separation of church and state**; persecuted by Catholics and Protestants alike, since both sides tied church to state.
"""),
S("Calvin, Geneva and predestination", "bulb", """
- [[calvin|John Calvin]], the key **second-generation** reformer, wrote **The Institutes of the Christian Religion**.
- **Geneva** became a model city of **strict moral discipline**, where church and city leaders policed behavior.
- [[predestination|Predestination]]: God decided **in advance** who would be saved or damned.
- Calvinism stressed intellectual seriousness and **moral gravity**; it spread to **Scotland**, **France** (Huguenots), the **Netherlands**, and **England** (Puritans).
- Don't mix up: **Luther** = faith alone; **Calvin** = predestination; **Zwingli** = Zurich; **Anabaptists** = adult baptism.
"""),
S("England: Henry VIII, Mary and Elizabeth", "crown", """
- **Henry VIII** broke with Rome mainly to get an **annulment** from Catherine of Aragon; the pope wouldn't agree because her nephew was **Charles V**.
- **Parliament** made Henry **head of the English church**: a break driven by **politics more than doctrine**.
- **Mary I** (Catholic, r. 1553-1558), Henry's daughter, executed hundreds of Protestants, turning the English against her.
- **Elizabeth I** took a **middle course** between Catholic and Puritan extremes: the **Anglican Church**. **Puritans** wanted to "purify" it further.
- Don't mix up: **Henry VIII** (English break with Rome) vs. **Henry IV** (French Edict of Nantes).
- 1588: Philip II's [[armada|Spanish Armada]] (130+ ships) sailed to invade England and was **defeated**.
"""),
S("The Catholic Reformation and the Jesuits", "swords", """
- The [[trent|Council of Trent]] fixed abuses: bishops had to **live in their dioceses**; **selling indulgences was banned**; Catholic doctrine was **reaffirmed**, not changed.
- The [[holyoffice|Holy Office]] (Inquisition) issued the **Index of Prohibited Books**.
- The [[jesuits|Jesuits]], founded by **Ignatius Loyola**: disciplined and flexible; they became teachers, overseas **missionaries**, and advisers to Catholic kings.
- Trent's approach: **reform from within**, with no compromise on doctrine with the Protestants.
- The **Ursulines** educated girls. Catholic reform revived piety in places like **Bohemia**.
"""),
S("The French wars of religion and the Edict of Nantes", "fire", """
- [[huguenots|Huguenots]]: French **Calvinists**, strong in cities like Paris, Lyon and Rouen.
- Civil wars in the later 1500s included the **St. Bartholomew's Day Massacre** of Huguenots.
- [[politiques|Politiques]]: moderates who put **the unity of France above religion** and would accept the Huguenots.
- **1598:** **Henry IV** issued the [[nantes|Edict of Nantes]], giving Huguenots **toleration** and ending the wars.
- Keep the dates straight: Diet of Worms **1521**, Union of Utrecht **1579**, Armada **1588**, Edict of Nantes **1598**.
"""),
S("The Dutch Revolt", "castle", """
- **Charles V** had inherited the **seventeen provinces** (today's Belgium and Netherlands).
- His son **Philip II**, a strict Catholic, imposed **Spanish rule and religious conformity**; **Calvinists** rebelled.
- Philip sent **20,000 troops** under the **duke of Alva** to crush the rebels, which only hardened resistance.
- Don't mix up: **Charles V** (emperor, fought Luther) and his son **Philip II** (king of Spain, Armada, Dutch Revolt).
- The **northern** provinces formed the [[utrecht|Union of Utrecht]] (1579) and declared independence as the **United Provinces**; the south stayed Spanish and Catholic.
"""),
S("The witch hunts", "skull", """
- Religious tension and **fear of God's wrath** fed [[witch|witch hunts]] in the 1500s-1600s.
- The idea of a witch changed to someone who made a **pact with the Devil**; ideas about **women** shaped who was accused.
- **Cheap pamphlets** spread the stories, and most of the accused were **women**.
- Hunts faded as **science and reason** made people doubt witchcraft.
- Not a final topic, but a good example of how religious fear shaped daily life.
"""),
]

TERMS = [
T("indulgences","Indulgences","Papal certificates said to reduce time in purgatory.","Popes and sellers; Luther as critic.","Raising money; belief in purgatory.","Sparked the Ninety-five Theses (1517).","Luther attacked the sale, not just corruption in general.","scroll",True),
T("protestant","Protestant","Member of a church that broke from Rome.","Lutherans, Calvinists, Anglicans.","Princes protested efforts to halt reform.","New churches across Europe.","Name came from princes, not peasants.","cross",True),
T("anabaptists","Anabaptists","Radical reformers.","Persecuted by Catholics and Protestants.","Wanted a church of adult believers.","Adult baptism; church separate from state.","Persecuted by both sides.","cross",True),
T("calvin","John Calvin","Second-generation reformer in Geneva.","Calvin.","Wrote the Institutes.","Calvinism spread to Scotland, France, Netherlands, England.","Predestination and strict discipline.","book",True),
T("predestination","Predestination","God decides in advance who is saved.","Calvin.","Stress on God's absolute power.","Moral seriousness among Calvinists.","Calvin, not Luther.","bulb",True),
T("armada","Spanish Armada","Philip II's 1588 invasion fleet.","Philip II vs. Elizabeth I.","Restore Catholicism in England.","Defeated.","1588, against Elizabeth.","ship",True),
T("trent","Council of Trent","Catholic reform council.","Catholic Church.","Respond to Protestantism and abuses.","Bishops in dioceses; no selling indulgences; doctrine reaffirmed.","Fixed abuses but kept doctrine.","cross",True),
T("holyoffice","Holy Office","The Inquisition.","Catholic Church.","Fight heresy.","Index of Prohibited Books.","Index = banned books.","scroll",True),
T("jesuits","Jesuits","Order founded by Ignatius Loyola.","Jesuits.","Renew Catholicism.","Teachers, missionaries, royal advisers.","Education and missions.","hat",True),
T("huguenots","Huguenots","French Calvinists.","Huguenots vs. Catholics.","Calvinism spread to France.","Wars of religion; toleration in 1598.","Calvinist, not Lutheran.","cross",True),
T("politiques","Politiques","French moderates.","Moderate Catholics.","Wanted to end civil war.","Put national unity above religion.","Unity over religion.","scroll",True),
T("nantes","Edict of Nantes (1598)","Henry IV's grant of toleration to Huguenots.","Henry IV.","End the wars of religion.","Ended the wars.","Later revoked by Louis XIV (1685).","scroll",True),
T("utrecht","Union of Utrecht (1579)","Alliance of the northern Dutch provinces.","Northern provinces vs. Philip II.","Spanish rule and Catholic conformity.","Independence as the United Provinces.","North broke away; south stayed Spanish.","castle",True),
T("witch","Witch hunts","Mass trials of accused witches.","Mostly women accused.","Religious tension and fear.","Faded with science and reason.","Witch = pact with the Devil.","skull",False),
]

FINAL_TOPICS = [
FT("luther","Luther, indulgences and the Ninety-five Theses","indulgences"),
FT("spread","How politics shaped the Reformation in Germany","protestant"),
FT("calv","Calvin, Geneva and predestination","calvin"),
FT("eng","The Reformation in England and the Armada","armada"),
FT("cath","The Catholic Reformation and the Jesuits","jesuits"),
FT("fr","The French wars of religion and the Edict of Nantes","nantes"),
FT("dutch","The Dutch Revolt and the Union of Utrecht","utrecht"),
]

QUESTIONS = [
# luther
Q("luther","What practice did Luther's Ninety-five Theses attack?",
 "The sale of indulgences","The selling of church offices to nobles","Clerical marriage among parish priests","The use of Latin in the Mass",
 "Indulgences promised less time in purgatory."),
Q("luther","What was Luther's core teaching on salvation?",
 "Salvation comes by faith alone","Salvation is decided by God in advance","Salvation requires faith and good works","Salvation comes through adult baptism",
 "Predestination = Calvin; adult baptism = Anabaptists; faith plus works = Catholic teaching."),
Q("luther","What helped Luther's ideas spread so quickly?",
 "The printing press","The Jesuits","The Council of Trent","The Edict of Nantes",
 "Printing spread pamphlets fast."),
Q("luther","What happened to Luther at the Diet of Worms (1521)?",
 "He was summoned before the emperor after being excommunicated","He was elected leader of the German princes at the Diet","He signed a peace with Charles V","He was burned as a heretic",
 "Princes protected him afterward."),
Q("luther","What did Luther name as the final religious authority?",
 "Scripture alone","Church councils led by bishops","The pope","The emperor",
 "Councils were the conciliarists' answer."),
# spread
Q("spread","Why couldn't Charles V crush Lutheranism early on?",
 "Wars with France and the Ottomans distracted him","He secretly supported Luther's reforms","The pope forbade him to act against Luther or the princes","The Jesuits persuaded him to tolerate it",
 "German princes also protected Luther."),
Q("spread","Where did the name 'Protestant' come from?",
 "Princes who protested efforts to halt reform","Peasants who protested high taxes","Luther's protest against indulgences","Swiss cities that protested Habsburg rule over their cantons",
 "A political origin."),
Q("spread","Who often decided the religion of a German territory?",
 "Its prince or city council","The pope","The emperor alone","An elected assembly of believers",
 "Politics shaped the Reformation."),
Q("spread","What did the Anabaptists insist on?",
 "Adult baptism and separation of church and state","Infant baptism and a state church","Predestination and strict moral discipline in Geneva","Faith alone and princely control",
 "Both Catholics and Protestants persecuted them."),
Q("spread","Who led the Reformation in Zurich?",
 "Ulrich Zwingli","John Calvin","Ignatius Loyola","Martin Luther",
 "Calvin led Geneva."),
M("spread","Match each reformer or group to the key idea:",
 [("Luther","Faith alone"),("Calvin","Predestination"),("Zwingli","Reform in Zurich"),("Anabaptists","Adult baptism")],
 "The classic Reformation mix-up."),
# calvin
Q("calv","What is predestination?",
 "God decided in advance who will be saved","Faith alone saves a believer","Good works earn salvation over time","Only adult believers can be baptized into the true church",
 "Calvin's key teaching."),
Q("calv","What was Calvin's Geneva known for?",
 "Strict moral discipline","Religious toleration of all faiths","Rule by a Catholic bishop","Adult baptism for all citizens",
 "It became a model Protestant city."),
Q("calv","Where did Calvinism spread?",
 "Scotland, France, the Netherlands and England","Spain, Italy, Portugal and Austria","Russia, Poland and the Ottoman lands in the east","Mostly the northern German states",
 "Huguenots in France; Puritans in England."),
Q("calv","Which group in France followed Calvin?",
 "The Huguenots","The politiques","The Jesuits","The Anabaptists",
 "The politiques were moderate Catholics."),
Q("calv","Calvin's main book was",
 "The Institutes of the Christian Religion","The Ninety-five Theses","The Index of Prohibited Books by Rome","The Edict of Nantes",
 "The Theses were Luther's."),
# england
Q("eng","Why did Henry VIII break with Rome?",
 "He wanted an annulment the pope would not grant","He had become convinced of faith alone","Parliament forced him to adopt Calvinism like Geneva","The pope had backed the Spanish Armada",
 "Catherine's nephew was Charles V."),
Q("eng","Why wouldn't the pope grant Henry VIII's annulment?",
 "Catherine of Aragon's nephew was Charles V","Catherine was secretly a Protestant follower of Luther","Henry had backed Luther","Henry had invaded Italy",
 "The pope did not want to anger the emperor."),
Q("eng","What was Elizabeth I's religious policy?",
 "A middle course between Catholic and Puritan extremes","A full return to Catholic rule","A strict Calvinist church modeled closely on Calvin's Geneva","Toleration for all religions",
 "The Anglican Church."),
Q("eng","Why did Mary I lose English support?",
 "She executed hundreds of Protestants","She made Henry VIII head of the church","She lost the Armada to Spain","She married a Puritan",
 "She was Catholic."),
Q("eng","What did the Puritans want?",
 "To purify the English church further","To restore Catholicism in England","To keep the church just as Elizabeth set it","To make the king head of the pope",
 "They were English Calvinists."),
Q("eng","What was the Spanish Armada?",
 "Philip II's fleet sent to invade England","Elizabeth's fleet sent to free the Dutch provinces","Charles V's fleet against the Ottomans","Henry IV's fleet against the Huguenots",
 "Defeated in 1588."),
M("eng","Match each English ruler to a religious action:",
 [("Henry VIII","Head of the English church"),("Mary I","Executed Protestants"),("Elizabeth I","Middle-course Anglican Church"),("Philip II","Sent the Armada")],
 "Tudor religious swings."),
# catholic
Q("cath","Which reform did the Council of Trent make?",
 "Bishops had to live in their dioceses","Priests were allowed to marry","The Bible was declared the only authority","Faith alone was accepted as doctrine",
 "Trent fixed abuses but reaffirmed doctrine."),
Q("cath","Who founded the Jesuits?",
 "Ignatius Loyola","Ulrich Zwingli of Zurich","John Calvin","Henry IV",
 "Jesuits became teachers and missionaries."),
Q("cath","What did the Holy Office publish?",
 "The Index of Prohibited Books","The Institutes of the Christian Religion","The Ninety-five Theses","The Edict of Nantes",
 "The Holy Office was the Inquisition."),
Q("cath","How did the Council of Trent treat Catholic doctrine?",
 "It reaffirmed it while fixing abuses","It accepted faith alone as a compromise","It abolished purgatory and indulgences","It let national kings set doctrine",
 "Selling indulgences was banned, but doctrine stood."),
Q("cath","Which group educated Catholic girls?",
 "The Ursulines","The Jesuits","The Huguenots","The politiques",
 "A new order of the Catholic Reformation."),
# france
Q("fr","Who were the politiques?",
 "Moderates who put French unity above religion","French Calvinists who fought for reform","Catholic extremists who led the St. Bartholomew's massacre","Advisers who wrote the Index",
 "They favored accepting the Huguenots."),
Q("fr","What did the Edict of Nantes (1598) do?",
 "Gave Huguenots toleration and ended the wars","Made Calvinism the official religion of all France","Expelled the Huguenots from France","Ended the Dutch Revolt",
 "Issued by Henry IV."),
Q("fr","Which event was part of the French wars of religion?",
 "The St. Bartholomew's Day Massacre","The Diet of Worms","The Union of Utrecht","The defeat of the Spanish Armada off England",
 "Huguenots were massacred."),
M("fr","Match each term to its country:",
 [("Huguenots","France"),("Puritans","England"),("Union of Utrecht","Netherlands"),("Diet of Worms","Holy Roman Empire")],
 "Where each happened."),
# dutch
Q("dutch","Why did the Dutch revolt against Philip II?",
 "He imposed Spanish rule and Catholic conformity","He refused to defend them against a French invasion","He converted to Calvinism","He tried to sell them to England",
 "Calvinists rebelled."),
Q("dutch","What did the Union of Utrecht (1579) create?",
 "A northern alliance that declared independence","An alliance of all seventeen provinces loyal to Spain","A treaty ending the French wars of religion","A union of England and the Netherlands",
 "The south stayed Spanish."),
Q("dutch","Whom did Philip II send to crush the Dutch revolt?",
 "The duke of Alva","Ignatius Loyola and his Jesuits","Henry IV","Charles V",
 "With 20,000 troops."),
# witch
Q("","How did the idea of a witch change in the 1500s?",
 "A witch became someone who made a pact with the Devil","A witch became anyone who refused to attend the Catholic Mass","A witch became a healer licensed by the church","A witch became a Protestant heretic",
 "Ideas about women shaped who was accused."),
Q("","Why did witch hunts decline?",
 "Science and reason made people doubt witchcraft","The Council of Trent banned them","Elizabeth I outlawed them across all of Protestant Europe","Printing stopped spreading the stories",
 "Pamphlets had helped spread them."),
]

CH = dict(id=13, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
