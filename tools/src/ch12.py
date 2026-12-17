from lib import *

TITLE = "European Society in the Age of the Renaissance (1350-1550)"
INTRO = "The Renaissance was a 'rebirth' of classical learning that began in the rich city-states of Italy, spread north, and was supercharged by printing. Meanwhile kings in France, England and Spain built stronger states, and Spain turned on its converted Jews. For each topic below, focus on who did what and what made it different from the look-alikes."

SECTIONS = [
S("Wealth, power and patronage in Renaissance Italy", "coin", """
- The [[renaissance|Renaissance]] began in **Italy** because of trade wealth and city rivalry.
- Northern Italian cities were self-governing [[communes|communes]]; fights among merchants, nobles and the **popolo** often ended in rule by one strongman (**signori**).
- [[patronage|Patronage]]: rulers, popes and rich families paid for art and scholarship, largely **to show status**. Their **courts** became centers of culture.
- The **Medici** of Florence were bankers; **Cosimo** backed Ficino's Platonic Academy.
- 1494: **Charles VIII** of France invaded Italy, starting long wars that drew in Spain. **Savonarola**, a friar, preached that God was punishing Italy's corruption; he got the king to spare Florence, but was later excommunicated and burned.
"""),
S("Humanism and Petrarch", "bulb", """
- [[humanism|Humanism]]: studying **Greek and Roman classics** and valuing human nature and achievement.
- **Petrarch** (1304-1374), the "father of humanism," saw himself living in a new era and called the time since Rome the "**dark ages**."
- Stressed good Latin, **rhetoric, history and moral philosophy**; humanist schooling became the norm for well-off boys.
- **Pico della Mirandola**, "On the Dignity of Man": humans can **shape their own nature**.
- Contrast: Italian humanists = classics and human dignity; northern **Christian humanists** = classics plus **church reform**.
- [[virtu|Virtu]]: talent, ability and strength of character (not religious virtue). **Castiglione**'s The Courtier described the ideal courtier.
- Women such as **Cassandra Fedele** argued for women's learning, but humanist schooling mostly served boys.
"""),
S("Machiavelli's The Prince", "crown", """
- [[machiavelli|Machiavelli]], a Florentine official, wrote **The Prince**.
- Judge rulers by whether they provide **security, order and safety**, not by religious or moral ideals.
- A ruler may need to be **ruthless** to keep power: a **secular** view of politics. Scholars still argue whether he meant it literally.
- Don't mix up: **Machiavelli** = secular power politics; **More** = moral satire of Europe; **Erasmus** = reform the church by returning to early Christianity.
- He had served Florence's republican government; he was **tortured and jailed** when the Medici returned to power.
"""),
S("Christian humanists: Erasmus and More", "cross", """
- Northern [[christianhum|Christian humanists]] combined **classical learning with Christian piety**, aiming at **church reform**.
- **Erasmus** of Rotterdam: a "rebirth" of the ideals of the **early church**; criticized the church of his day.
- **Thomas More**'s [[utopia|Utopia]] (1516): an imaginary perfect society used to **criticize European society**.
- Their sharp criticism of church abuses, spread by printing, helped prepare the Reformation.
"""),
S("Printing and Gutenberg", "book", """
- [[gutenberg|Gutenberg]]: printing with **movable metal type** (the technique began in **China and Korea**).
- Books became much **cheaper**; ideas spread fast instead of by slow, error-prone hand copying, and more people could read the same texts.
- About **15-20 million** books by 1500, a flood compared with hand-copied manuscripts. Printing prepared the way for the **Reformation**.
"""),
S("Renaissance art and artists", "star", """
- Ideals: **realism**, classical models, individual **genius**. Artists went from anonymous craftsmen to celebrated individuals, but most work was still **commissioned** by patrons.
- **Leonardo da Vinci**: painter, scientist, engineer; studied anatomy by dissection; the model "genius."
- **Michelangelo**: the statue **David** (1501-1504); the **Sistine Chapel** ceiling for **Pope Julius II**; the Last Judgment.
- **Raphael**: frescoes in the papal apartments; Europe's most sought-after artist.
- North: **Jan van Eyck** and Flemish painters, seen as equal to the Italians.
- **Sofonisba Anguissola**: a successful woman artist. **Palladio**'s villas copied classical architecture.
"""),
S("Social hierarchies and gender", "hat", """
- Ranks: clergy, nobles, commoners, the poor; **clothing laws** (sumptuary laws) showed rank, and new wealth from trade blurred old lines.
- Firm gender roles and a long "**debate about women**" over their nature and proper place; wealthy men showed power through rich clothing.
"""),
S("Nation-states: France, England, Spain", "crown", """
- [[newmon|New monarchs]] built stronger states with **new taxes and better tax collection**.
- **France: Charles VII** (crowned at Reims thanks to Joan of Arc) drove out the English except Calais and reorganized the royal council.
- **England: Henry VII** (r. 1485-1509), the first **Tudor**, ended years of noble feuding, crushed noble power, restored royal prestige, filled the treasury.
- **Spain:** **Ferdinand and Isabella** married (1469), joining Aragon and Castile, which kept **separate administrations**. They took **Granada (1492)**, ending the reconquista.
- Don't mix up: **Charles VII** expelled the English from France; **Charles VIII** invaded Italy in 1494.
"""),
S("Conversos and the Inquisition", "cross", """
- Spain **expelled Jews** who refused to convert and forced conversions.
- [[conversos|Conversos]] ("New Christians"): converted Jews, many educated and prominent.
- The **Inquisition** investigated them with suspicion and built a new **anti-Semitism based on "blood"** rather than religion.
"""),
]

TERMS = [
T("renaissance","Renaissance","'Rebirth' of classical learning and culture.","Italian city-states, patrons, humanists, artists.","Trade wealth and city rivalry.","New art, humanism, spread north.","Began in Italy, not the north.","star",True),
T("communes","Communes","Self-governing northern Italian cities.","Merchants, nobles, the popolo.","Independence from emperors and popes.","Often fell to strongmen (signori).","Self-rule that often became one-man rule.","castle",True),
T("patronage","Patronage","Paying for art and scholarship.","Medici, popes, princes.","Show status and power.","Shaped what artists made.","Art as display of power.","coin",True),
T("humanism","Humanism","Study of the classics valuing human achievement.","Petrarch, Pico.","Rediscovered Greek and Roman texts.","Shaped elite education.","Classics plus human dignity.","bulb",True),
T("virtu","Virtu","Talent and strength of character.","Humanists, rulers.","Admiration for ancient heroes.","Ideal of the Renaissance man.","Ability, not virtue in the religious sense.","star",True),
T("machiavelli","Niccolo Machiavelli","Florentine author of The Prince.","Served Florence; jailed by the Medici.","Wanted a practical view of power.","Rulers judged by security and order.","Secular politics.","crown",True),
T("christianhum","Christian humanists","Northern humanists joining classics and Christianity.","Erasmus, Thomas More.","Wanted church reform.","Prepared the Reformation.","Northern and religious, unlike Italian humanism.","cross",True),
T("utopia","Utopia","More's 1516 book about an ideal island society.","Thomas More.","Criticize Europe.","Widely read.","Satire of Europe, not a plan for a colony.","globe",True),
T("gutenberg","Johannes Gutenberg","Developed movable metal type in Europe.","Gutenberg.","Demand for books.","Cheap books; 15-20 million by 1500.","Technique first came from China and Korea.","book",True),
T("newmon","New monarchs","Rulers who built stronger, centralized states.","Charles VII, Henry VII, Ferdinand and Isabella.","Recovery after war and disorder.","Better taxes, weaker nobles, larger states.","Know who did what.","crown",True),
T("conversos","Conversos","Spanish Jews who converted to Christianity.","Conversos, the Inquisition.","Forced conversion.","Suspicion; 'blood' anti-Semitism.","Persecuted even after converting.","cross",True),
]

FINAL_TOPICS = [
FT("ital","Wealth, power and patronage in Renaissance Italy","patronage"),
FT("hum","Humanism and Petrarch","humanism"),
FT("mach","Machiavelli's The Prince","machiavelli"),
FT("chr","Christian humanists: Erasmus and More","christianhum"),
FT("print","Printing and Gutenberg","gutenberg"),
FT("art","Renaissance art and artists","renaissance"),
FT("states","Nation-states: France, England, Spain","newmon"),
FT("conv","Conversos and the Inquisition","conversos"),
]

QUESTIONS = [
# italy
Q("ital","Why did the Renaissance begin in Italy?",
 "Trade wealth and rivalry among city-states","A strong united Italian monarchy","Support from the Holy Roman Emperor","The arrival of printing and cheap books from Germany",
 "Rich, competing cities funded culture."),
Q("ital","Why did wealthy Italians practice patronage?",
 "Largely to show their status and power","Mostly because guilds required it by law","To train artists for church service only","To spread Protestant ideas through art",
 "Art displayed wealth and status."),
Q("ital","What often happened to Italian communes?",
 "Power struggles led to rule by a single strongman","They united into one Italian kingdom","They were taken over by guilds of artists and craftsmen","They were ruled directly by the pope",
 "The signori took over."),
Q("ital","Which family dominated Florence as bankers and patrons?",
 "The Medici","The Sforza","The Borgia","The Habsburgs",
 "Cosimo de' Medici backed Ficino's Platonic Academy."),
Q("ital","What did Savonarola preach after the French invasion of 1494?",
 "God was punishing Italy for its corruption","Florence should ally with France against the pope","The Medici should return to power","Italy should unite under one king",
 "He was later excommunicated and burned."),
M("ital","Match each Italian term to its meaning:",
 [("Communes","Self-governing cities"),("Popolo","The middling people"),("Signori","Single strongmen rulers"),("Patronage","Paying for art to show status")],
 "Italian political vocabulary."),
# humanism
Q("hum","Why is Petrarch called the 'father of humanism'?",
 "He named the time since Rome the 'dark ages'","He invented movable type to spread classical texts","He wrote The Prince on secular politics","He called for a rebirth of the early church",
 "Gutenberg = printing; Machiavelli = The Prince; Erasmus = early church."),
Q("hum","What did Pico della Mirandola argue in 'On the Dignity of Man'?",
 "Humans can shape their own nature","Humans are bound by original sin","Rulers must be feared rather than loved","Society should be organized like Utopia",
 "A core humanist claim."),
Q("hum","Which subjects did humanist education stress?",
 "Latin, rhetoric, history and moral philosophy","Latin, theology, canon law and logic","Greek, mathematics, astronomy, and medicine for doctors","Rhetoric, engineering, anatomy and law",
 "The second option is a medieval university curriculum."),
Q("hum","The Renaissance idea of virtu meant",
 "talent and strength of character","religious devotion and humility before God","obedience to the church","wealth gained through trade",
 "It described the ideal of the capable individual."),
Q("hum","Which work described the ideal courtier?",
 "Castiglione's The Courtier","Machiavelli's The Prince","More's Utopia","Pico's On the Dignity of Man",
 "The Prince describes a ruler, not a courtier."),
# machiavelli
Q("mach","According to Machiavelli, how should rulers be judged?",
 "By whether they provide security, order and safety","By whether they follow Christian moral teaching and the church","By whether they protect the church's lands","By whether they share power with assemblies",
 "A secular standard."),
Q("mach","Why is The Prince considered a secular work?",
 "It judges politics by results, not by religious ideals","It attacks the papacy and calls for its complete abolition","It was written in Italian rather than Latin","It praises ancient Roman gods over Christianity",
 "Results, not religion."),
Q("mach","What happened to Machiavelli when the Medici returned to Florence?",
 "He was tortured and imprisoned","He became their chief adviser","He fled to France with Charles VIII","He was burned with Savonarola",
 "Savonarola was burned, not Machiavelli."),
Q("mach","Which statement best fits Machiavelli's advice?",
 "A ruler may have to act ruthlessly to keep power","A ruler should rule only by Christian virtue and mercy","A ruler should share power with the communes","A ruler should rely on mercenaries",
 "Security comes first."),
# christian humanists
Q("chr","How did Christian humanists differ from Italian humanists?",
 "They focused on church reform and Christian piety","They focused on secular politics and power","They rejected classical learning entirely","They worked mainly as painters and sculptors for patrons",
 "Classical plus Christian ideals."),
Q("chr","What did Erasmus call for?",
 "A rebirth of the ideals of the early church","A new church run by national kings instead of popes","An end to all classical learning","A council to elect a new pope",
 "He criticized the church of his day."),
Q("chr","What was the purpose of More's Utopia?",
 "To criticize European society through an imaginary one","To plan a real colony in the New World","To defend the pope against reformers","To praise Henry VII's strong, centralized Tudor government",
 "A satire, not a plan."),
M("chr","Match each thinker to his work or idea:",
 [("Erasmus","Rebirth of early church ideals"),("Thomas More","Utopia"),("Machiavelli","The Prince"),("Petrarch","Called the past the 'dark ages'")],
 "Humanists north and south."),
Q("chr","How did Christian humanists influence the Reformation?",
 "Their criticism of the church prepared the way","They led the Protestant armies","They invented the printing press","They wrote the Council of Trent's decrees on doctrine",
 "Printing also helped spread their ideas."),
# printing
Q("print","What did Gutenberg develop?",
 "Printing with movable metal type","The first paper made in Europe","Woodblock printing for playing cards","A copying system for monasteries",
 "The technique began in China and Korea."),
Q("print","Where did movable type printing originate?",
 "China and Korea","Germany and Italy","Byzantium","The Ottoman Empire",
 "Gutenberg developed it in Europe."),
Q("print","What was the most important effect of printing?",
 "Ideas spread quickly and cheaply","Books became rare and expensive luxury items","Latin replaced local languages","The church controlled all books",
 "It prepared the way for the Reformation."),
Q("print","About how many books had been printed by 1500?",
 "15-20 million","1-2 million","150-200 million","About 50,000",
 "A huge jump."),
# art
Q("art","Which ideals did Renaissance art stress?",
 "Realism, classical models and individual genius","Symbolism, flat images and anonymous craftsmen","Emotion, drama and wild nature","Pastel colors and ornate interiors",
 "Rococo and romanticism came later."),
Q("art","Who commissioned Michelangelo to paint the Sistine Chapel ceiling?",
 "Pope Julius II","Cosimo de' Medici","Charles VIII","Ferdinand of Aragon",
 "Most Renaissance art was commissioned."),
Q("art","Which artist was the model of the Renaissance 'genius'?",
 "Leonardo da Vinci","Raphael","Jan van Eyck of Flanders","Palladio",
 "Painter, scientist, engineer, anatomist."),
M("art","Match each artist to the work or fact:",
 [("Michelangelo","David and the Sistine ceiling"),("Raphael","Frescoes in the papal apartments"),("Jan van Eyck","Flemish master equal to the Italians"),("Sofonisba Anguissola","Successful woman artist")],
 "Renaissance artists."),
Q("art","How did most Renaissance artists get their work?",
 "On commission from wealthy patrons","By selling paintings in open markets","As salaried guild officials","Through state art academies",
 "Patrons shaped the art."),
Q("art","Palladio is known for",
 "villas modeled on classical architecture","frescoes in the Sistine Chapel for the pope","Flemish oil paintings","statues of biblical heroes",
 "Architecture copied classical styles."),
# states
Q("states","What did Henry VII do as the first Tudor king?",
 "Crushed noble power and filled the treasury","Married Isabella and joined two kingdoms","Drove the English out of France except Calais","Took Granada and ended the reconquista",
 "Charles VII expelled the English; Ferdinand and Isabella took Granada."),
Q("states","What did the marriage of Ferdinand and Isabella do?",
 "United Aragon and Castile, but with separate administrations","Joined Aragon and Castile into one fully unified government","Joined Spain and Portugal under one crown","Ended the Hundred Years' War",
 "Administration stayed separate."),
Q("states","What did Ferdinand and Isabella achieve in 1492?",
 "The capture of Granada, ending the reconquista","The conquest of Naples from France","The union of Spain and Portugal","The final defeat of the English at Calais",
 "Granada was the last Muslim kingdom in Spain."),
Q("states","Which French king drove the English out of all of France except Calais?",
 "Charles VII","Charles VIII","Louis XI","Philip VI",
 "Charles VIII invaded Italy in 1494."),
M("states","Match each new monarch to his or her achievement:",
 [("Charles VII","Expelled the English but for Calais"),("Henry VII","Crushed English noble power"),("Ferdinand and Isabella","Took Granada"),("Charles VIII","Invaded Italy in 1494")],
 "New monarchs."),
Q("states","What helped all the new monarchs build stronger states?",
 "New taxes and better tax collection","Elected national assemblies","Alliances with the Italian communes","Support from the conciliar movement and councils",
 "Money made strong states."),
# conversos
Q("conv","Who were the conversos?",
 "Spanish Jews who converted to Christianity","Spanish Muslims who fled to North Africa after 1492","Christian converts to Judaism","Inquisitors who tried heretics",
 "Also called New Christians."),
Q("conv","What new form of anti-Semitism did the Spanish Inquisition develop?",
 "Suspicion based on 'blood' rather than religion","Suspicion based on wealth and trade rather than religion","Suspicion based on language rather than blood","Suspicion based on refusal to convert",
 "Even converts were suspected."),
Q("conv","What happened to Jews in Spain who refused to convert?",
 "They were expelled","They were made conversos by law","They were given special protection","They were sent to Granada",
 "The crown expelled them."),
Q("conv","Why were conversos especially targeted?",
 "Many were educated and held prominent positions","Most had refused baptism","They led Muslim revolts in Granada","They openly backed the French invasion of Italy in 1494",
 "Their success bred suspicion."),
]

CH = dict(id=12, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
