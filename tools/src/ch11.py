from lib import *

TITLE = "The Later Middle Ages (1300-1450)"
INTRO = "The 1300s threw everything at Europe at once: famine, the Black Death, the Hundred Years' War, a church with two (then three) popes, and peasant revolts. Out of the chaos came higher wages, national feeling, and writing in everyday languages."

SECTIONS = [
S("Climate change and Edward II's failed famine relief", "fire", """
- About 1300 the weather turned **colder and wetter** (the "little ice age").
- The [[famine|Great Famine]] (1315-1322) hit northern Europe: disease, abandoned villages, rising prices; **Jews and lepers** were scapegoated.
- France: Philip the Fair's sons condemned speculators and **banned grain exports**, with little effect.
- England: [[edward2|Edward II]] (r. 1307-1327) condemned speculators, set **price controls on livestock and ale**, and tried to **buy grain abroad**. Little came, and looters stole it. **His famine relief failed.**
- Note: your PDF does **not** describe Edward II's conflict with the nobles (see BLOCKERS.md).
"""),
S("The Black Death and its consequences", "skull", """
- The [[blackdeath|Black Death]] arrived in **1347** on **Genoese ships**; most likely **bubonic plague** (fleas on rats). Killed about **one-third** of Europeans; returned until about 1400.
- **Labor shortage, higher wages:** surviving workers could demand more; living standards and mobility rose.
- **Land use:** poor land abandoned; shift to **sheep and wine grapes**.
- **Inflation** from shortages of goods.
- **Religion:** more piety; [[flagellants|flagellants]] whipped themselves as penance.
- **Violence against Jews**, accused of poisoning wells (Strasbourg: hundreds burned).
- **Culture:** obsession with death (Dance of Death).
"""),
S("The Statute of Laborers (1351)", "scroll", """
- [[statute|Statute of Laborers]]: **Edward III** and Parliament froze wages at **pre-plague (1346) levels**.
- Able-bodied people under sixty had to **work for whoever asked**; it tried to bind workers to manors.
- Lords' answer to workers' new **bargaining power** after the plague.
- It **failed** and fed the resentment behind the **Peasants' Revolt of 1381**.
"""),
S("The Hundred Years' War: what started it", "swords", """
- The [[hyw|Hundred Years' War]] (1337-1453): England vs. France over land, the throne and trade.
- **Aquitaine**, a duchy in southern France held by the English crown, was the sore spot.
- **Succession:** Charles IV died (1328) with no son. French nobles chose **Philip VI of Valois**; England's **Edward III**, son of Charles's sister **Isabella**, also claimed the throne.
- **The spark (1337):** Philip **confiscated Aquitaine**; Edward called it a cause for war and claimed the French crown.
- Partly a French civil war: **Burgundy** backed England; **Scotland** allied with France.
"""),
S("The course of the war and the French turning point", "cannon", """
- English **longbowmen** won at **Crecy (1346)**, Poitiers, and **Agincourt (1415, Henry V)**.
- Henry V took Normandy and was made heir to France, but died in 1422.
- The English besieged **Orleans**.
- **Turning point:** [[joan|Joan of Arc]], a peasant girl guided by saints' voices, lifted the siege of **Orleans (1429)**; **Charles VII was crowned at Reims**.
- Joan was captured and **burned (1431)** after a trial by pro-English clergy, but French confidence soared. By 1453 England held only **Calais**.
- Results: **nationalism** in both countries; England's **Commons** grew as kings needed taxes (no tax without Parliament's consent, 1341). France got no single national assembly. Cannon made castles vulnerable.
"""),
S("Avignon and the Great Schism", "cross", """
- Under pressure from **Philip the Fair**, popes lived at **Avignon** (about 1309-1376): the [[babylon|Babylonian Captivity]]. Critics called them worldly and French-controlled.
- After the return to Rome, **Urban VI**'s election (1378) was declared invalid; cardinals chose **Clement VII** at Avignon.
- The [[schism|Great Schism]] (1378-1417): rival popes; states picked sides **by politics**, hurting the church's prestige.
"""),
S("The conciliar movement", "scroll", """
- [[conciliarists|Conciliarists]] (building on **Marsiglio of Padua** and **William of Occam**): a **general council representing all Christians** should reform the church and be **above the pope**.
- **Council of Pisa (1409):** deposed both popes and elected a third; neither quit, so there were **three** popes.
- **Council of Constance (1414-1418)**, pushed by Emperor **Sigismund**: goals were end heresy, end the schism, reform the church.
- Results: **burned Jan Hus** (1415); deposed the rivals; elected **Martin V** (1417), **ending the schism**.
- It **failed at reform**: Martin V dissolved the council. The need for reform helped set up the Reformation.
"""),
S("Reformers and peasant revolts", "fire", """
- [[wyclif|John Wyclif]] (England): **Scripture alone**; church should give up property; English Bible; followers = **Lollards**.
- **Jan Hus** (Bohemia) built on Wyclif, rejected papal authority; a Czech national symbol.
- Revolts: **Flanders** (1320s); the French [[jacquerie|Jacquerie]] (1358).
- **English Peasants' Revolt (1381):** sparked by a **new tax on all adult males**; rebels killed the archbishop of Canterbury. It failed, but serfdom faded and was gone in England by 1550.
"""),
S("Vernacular literature: The Canterbury Tales", "quill", """
- Writers turned from Latin to **vernacular** (everyday) languages.
- **Dante**'s Divine Comedy: first major work in **Italian**.
- [[canterbury|The Canterbury Tales]] (Chaucer): rhymed stories told by about **thirty pilgrims** of **different social ranks** traveling to **Thomas Becket's shrine**.
- **Why it matters:** a rich **panorama of English social life** in the 1300s, and proof that **English** could be a great literary language.
- **Christine de Pizan** defended women in her writing.
"""),
]

TERMS = [
T("famine","Great Famine (1315-1322)","Northern European famine.","Peasants and the poor.","Colder, wetter weather ruined harvests.","Disease, abandoned villages, scapegoating of Jews and lepers.","Came before, not after, the plague.","skull",False),
T("edward2","Edward II","King of England (r. 1307-1327).","Edward II.","The Great Famine.","Price controls on livestock and ale and grain purchases abroad failed.","PDF covers only his failed famine relief, not the nobles.","crown",True),
T("blackdeath","Black Death","Plague from 1347 that killed about a third of Europe.","Fleas on rats; Genoese ships.","Year-round shipping; weakened people.","Labor shortage, higher wages, piety, attacks on Jews, death-themed art.","Consequences are the test focus.","skull",True),
T("flagellants","Flagellants","Groups who whipped themselves in penance.","Lay religious groups.","Saw the plague as God's punishment.","Often stirred violence against Jews.","Religious reaction to the plague.","fire",True),
T("statute","Statute of Laborers (1351)","English law freezing wages at pre-plague levels.","Edward III and Parliament vs. workers.","Plague labor shortage raised wages.","Failed; fed the 1381 Peasants' Revolt.","Lords fighting workers' bargaining power.","scroll",True),
T("hyw","Hundred Years' War","England vs. France, 1337-1453.","Edward III, Philip VI, Henry V, Joan of Arc, Charles VII.","Aquitaine and the French succession.","England kept only Calais; nationalism grew.","Spark: Philip VI took Aquitaine; Edward claimed the crown.","swords",True),
T("joan","Joan of Arc","Peasant girl who led French forces.","Joan, Charles VII.","Said saints' voices told her to save France.","Lifted the siege of Orleans (1429); Charles crowned at Reims; burned 1431.","The French turning point.","swords",True),
T("babylon","Babylonian Captivity","Popes living at Avignon (about 1309-1376).","Popes under French pressure.","Philip the Fair's power.","Popes seen as worldly and French.","Avignon came before the schism.","cross",False),
T("schism","Great Schism","Rival popes, 1378-1417.","Urban VI (Rome), Clement VII (Avignon).","Disputed election of 1378.","Ended at Constance with Martin V.","States chose popes by politics.","cross",True),
T("conciliarists","Conciliarists","Believed councils should be above the pope.","Built on Marsiglio and Occam.","The schism and papal failures.","Pisa (three popes); Constance ended schism but not abuses.","Ended the schism, failed at reform.","scroll",True),
T("wyclif","John Wyclif","English reformer.","Followers called Lollards.","Saw church wealth and corruption.","Scripture alone; English Bible.","Inspired Hus.","book",False),
T("jacquerie","Jacquerie","1358 French peasant revolt.","French peasants vs. nobles.","War and taxes.","Crushed.","French, not English (1381).","fire",False),
T("canterbury","The Canterbury Tales","Chaucer's rhymed pilgrim stories.","About thirty pilgrims of different ranks.","Pilgrimage to Becket's shrine.","Panorama of English society; English as a literary language.","Vernacular English, not Latin or Italian.","quill",True),
]

FINAL_TOPICS = [
FT("bd","Consequences of the Black Death","blackdeath"),
FT("e2","Edward II (PDF covers only his failed famine relief)","edward2"),
FT("hywStart","The issue that started the Hundred Years' War","hyw"),
FT("turn","The turning point of the Hundred Years' War for the French","joan"),
FT("stat","The English Statute of Laborers (1351)","statute"),
FT("conc","The conciliar movement","conciliarists"),
FT("ct","The importance of The Canterbury Tales","canterbury"),
]

QUESTIONS = [
# Black Death
Q("bd","Which was an economic consequence of the Black Death?",
 "A labor shortage that let workers demand higher wages","A labor surplus that pushed wages to new lows in the towns","A collapse of prices as goods piled up unsold","A rapid return of peasants to serfdom",
 "Fewer workers meant more bargaining power; prices actually rose (inflation)."),
Q("bd","How did farming change after the Black Death?",
 "Poor land was abandoned and farmers shifted to sheep and grapes","Farmers cleared new marginal land to grow much more grain for towns","Lords replaced wine and wool with wheat for bread","Peasants were forced off sheep farms to grow grain",
 "Specialized farming replaced grain on poor land."),
Q("bd","Why did prices rise after the plague?",
 "Shortages of goods caused inflation","The Statute of Laborers raised prices","Kings debased coins to fight the war","Grain exports were banned in England",
 "Shortages drove inflation."),
Q("bd","How did flagellants respond to the plague?",
 "They whipped themselves as penance for sin","They blamed the pope and demanded a church council","They fled to monasteries to care for the sick","They attacked lords who raised rents",
 "Flagellants often stirred violence against Jews."),
Q("bd","Why were Jews attacked during the Black Death?",
 "They were falsely accused of poisoning wells","They were blamed for raising grain prices during famine","They refused to pay the new poll tax","They supported the Avignon popes",
 "Thousands were murdered, as in Strasbourg."),
Q("bd","How did the Black Death most likely reach Europe in 1347?",
 "On Genoese ships, with fleas on rats","On Venetian ships, with infected cattle","With English armies returning from Crecy","With pilgrims returning from Canterbury",
 "Year-round shipping helped spread it."),
Q("bd","Which cultural effect followed the Black Death?",
 "An obsession with death, as in the Dance of Death","A turn to cheerful classical themes in art and poetry","A ban on religious art","A decline in pilgrimages to shrines",
 "Death imagery spread in art and poetry."),
M("bd","Match each Black Death consequence to its category:",
 [("Higher wages","Labor"),("Sheep and wine grapes","Land use"),("Flagellants","Religion"),("Dance of Death","Culture")],
 "Know consequences by category."),
Q("bd","About what share of Europe's population died in the Black Death?",
 "About one-third","About one-tenth","About two-thirds","About one-half in England only",
 "Roughly a third."),
# Edward II
Q("e2","How did Edward II respond to the Great Famine?",
 "Price controls on livestock and ale, and buying grain abroad","A ban on grain exports and a heavy new tax on grain speculators","Freezing wages at pre-famine levels","Opening royal storehouses to the poor",
 "Banning exports was France's response; wage freezes were the 1351 Statute."),
Q("e2","What was the result of Edward II's famine relief?",
 "It failed; little grain came and looters stole what did","It worked and ended the famine in England within a year","It caused a war with France over grain","It led to the Statute of Laborers",
 "His relief efforts failed."),
Q("e2","Which statement about Edward II and Edward III is accurate?",
 "Edward II: famine relief; Edward III: Statute of Laborers","Edward II issued the Statute of Laborers; Edward III fought the famine","Edward II started the Hundred Years' War; Edward III fought the famine","Edward II won at Crecy; Edward III lost Aquitaine",
 "Edward II reigned 1307-1327; Edward III began the war and the 1351 statute."),
Q("e2","When did Edward II reign?",
 "1307-1327","1327-1377","1337-1453, during the war","1347-1351",
 "1337-1453 is the war; 1327-1377 is roughly Edward III."),
# HYW start
Q("hywStart","What issue directly started the Hundred Years' War in 1337?",
 "Philip VI seized Aquitaine; Edward III claimed France's throne","Edward III invaded Normandy, and Philip VI claimed the English throne","Philip VI allied with Burgundy, and Edward III took Calais","Charles IV left France to Edward III, and Philip VI refused",
 "The duchy and the succession were linked."),
Q("hywStart","What was Edward III's claim to the French throne?",
 "His mother Isabella was the sister of Charles IV","His father had been crowned at Reims","He was the nephew of Philip the Fair through his father","He had married the daughter of Charles IV",
 "Philip VI was Philip the Fair's nephew."),
Q("hywStart","Why was Aquitaine a source of conflict?",
 "It was a duchy in France held by the English crown","It was an English county claimed by France","It was a Burgundian duchy that had allied itself with England","It was a papal territory near Avignon",
 "English kings held it as vassals of the French king."),
Q("hywStart","Who did the French nobles choose as king in 1328?",
 "Philip VI of Valois","Edward III of England","Charles VII","Henry V",
 "Charles IV died without a son."),
Q("hywStart","Why was the Hundred Years' War partly a French civil war?",
 "Many French nobles, including Burgundy, backed England","Scotland invaded France on England's side","Normandy's nobles declared independence from both kings","The pope backed England against France",
 "Scotland allied with France."),
M("hywStart","Match each figure to his role in the war's origins:",
 [("Charles IV","Died in 1328 with no son"),("Philip VI","Chosen king; seized Aquitaine"),("Edward III","Claimed the French crown"),("Isabella","Linked Edward to the French throne")],
 "The succession puzzle."),
# turning point
Q("turn","What was the turning point of the war for the French?",
 "Joan of Arc lifting the siege of Orleans","The French victory at Crecy","Henry V's death at Agincourt","The capture of Calais by Charles VII's army",
 "Crecy and Agincourt were English victories; Calais stayed English."),
Q("turn","What happened soon after the siege of Orleans was lifted?",
 "Charles VII was crowned at Reims","Henry V was crowned king of France","Joan was burned at Rouen","England gave up Aquitaine by treaty",
 "Joan was burned later, in 1431."),
Q("turn","Why had the English won at Crecy and Agincourt?",
 "Their longbowmen beat French knights","Their cannon broke French castles","Burgundy's army attacked the French rear","Joan of Arc had been captured",
 "Longbows won those battles."),
Q("turn","What happened to Joan of Arc?",
 "She was tried by pro-English clergy and burned","She was crowned queen at Reims","She died at the Battle of Orleans","She was pardoned by the English and retired to a convent",
 "Burned in 1431."),
Q("turn","By 1453, what did England still hold in France?",
 "Only Calais","Only Aquitaine","Normandy and Calais","Paris and Orleans",
 "Everything else was lost."),
Q("turn","How did the war affect England's Parliament?",
 "Kings needing taxes strengthened the Commons","Kings abolished Parliament to raise money","Parliament lost its old power to approve new taxes","The nobility replaced the Commons",
 "A 1341 statute required Parliament's consent for taxes."),
M("turn","Match each battle or event to its result:",
 [("Crecy","English longbow victory"),("Agincourt","Henry V's victory"),("Orleans","Siege lifted by Joan"),("Reims","Charles VII crowned")],
 "Early English wins, then the French turn."),
# statute
Q("stat","What did the Statute of Laborers (1351) do?",
 "Froze wages at pre-plague levels and required people to work","Raised wages to match post-plague prices and rents","Freed serfs who had survived the plague","Banned grain exports during the famine",
 "It tried to undo workers' new bargaining power."),
Q("stat","Why did Parliament pass the Statute of Laborers?",
 "The plague's labor shortage was pushing wages up","The Great Famine had driven wages down","Peasants had stopped paying the poll tax","War with France had emptied the royal treasury",
 "Lords wanted to stop rising wages."),
Q("stat","What was the long-term result of the Statute of Laborers?",
 "It failed and fed resentment behind the 1381 revolt","It succeeded in keeping wages low for more than a century","It ended serfdom in England by 1400","It led directly to the Jacquerie",
 "The Jacquerie was French (1358)."),
Q("stat","Which king issued the Statute of Laborers with Parliament?",
 "Edward III","Edward II","Henry V","Philip VI of Valois",
 "Edward II reigned before the plague."),
Q("stat","What set off the English Peasants' Revolt of 1381?",
 "A new tax on all adult males","A wage increase demanded by laborers","The burning of Jan Hus","The loss of Calais",
 "Rebels also killed the archbishop of Canterbury."),
# conciliar
Q("conc","What did conciliarists believe?",
 "A general council representing all Christians stood above the pope","The pope stood above councils and kings alike","Kings should choose popes in national councils","Scripture alone, not councils or popes, held final authority",
 "The last option is Wyclif's view."),
Q("conc","What was the result of the Council of Pisa (1409)?",
 "Three rival popes instead of two","The end of the Great Schism under one pope","The burning of Jan Hus","The election of Martin V",
 "Neither deposed pope stepped down."),
Q("conc","What did the Council of Constance achieve?",
 "It ended the schism but failed to reform the church","It reformed the church's abuses but failed to end the schism","It ended the schism and reformed the church","It failed to end the schism or reform the church",
 "Martin V was elected (1417), then dissolved the council."),
Q("conc","Which emperor pushed for the Council of Constance?",
 "Sigismund","Charles V","Frederick II","Charles IV",
 "Sigismund pressed for the council."),
Q("conc","How did the Council of Constance deal with Jan Hus?",
 "It burned him as a heretic","It made him a cardinal","It banished him to Avignon for life","It adopted his reforms",
 "Ending heresy was one of its goals."),
Q("conc","Which earlier thinkers inspired the conciliarists?",
 "Marsiglio of Padua and William of Occam","John Wyclif and Jan Hus","Dante and Chaucer","Philip the Fair and Pope Clement VII of Avignon",
 "They argued councils should govern the church."),
M("conc","Match each church event to its outcome:",
 [("Babylonian Captivity","Popes at Avignon"),("Great Schism","Rival popes in Rome and Avignon"),("Council of Pisa","Three popes"),("Council of Constance","Martin V ends the schism")],
 "Four steps, easy to blur."),
Q("conc","Why did the conciliar movement fail at reform?",
 "Martin V dissolved the council","The emperor withdrew his support","The council elected two popes","Hus's followers seized the council",
 "Once restored, the papacy resisted council control."),
Q("","How did states choose sides during the Great Schism?",
 "Mostly along political lines","Mostly by the popes' nationality","By a vote of all bishops","By order of the emperor",
 "This hurt the church's spiritual prestige."),
# Canterbury
Q("ct","Why is The Canterbury Tales historically important?",
 "It shows English social life and proved English could be literary","It was the first major work in Italian vernacular","It attacked the Avignon popes and called for a general church council","It recorded the Black Death's death toll in England",
 "Dante wrote the first major Italian work."),
Q("ct","Who tells the stories in The Canterbury Tales?",
 "About thirty pilgrims of different social ranks","About thirty nobles gathered at the royal court in London","Monks copying stories in a monastery","Soldiers returning from Agincourt",
 "The range of ranks is why it shows English society."),
Q("ct","Where are Chaucer's pilgrims traveling?",
 "To Thomas Becket's shrine","To the pope at Avignon","To the Council of Constance","To the battlefield at Crecy",
 "Becket's shrine at Canterbury."),
M("ct","Match each writer to the work or role:",
 [("Chaucer","The Canterbury Tales"),("Dante","The Divine Comedy"),("Christine de Pizan","Defended women"),("John Wyclif","English Bible")],
 "Vernacular writers of the era."),
Q("ct","What links Dante and Chaucer?",
 "Both wrote major works in vernacular languages","Both wrote in Latin for church scholars and universities","Both attacked the conciliar movement","Both served as advisers to Edward III",
 "Italian and English vernaculars."),
Q("","What did John Wyclif teach?",
 "Scripture alone is the standard, and the church should give up property","Councils representing all Christians should rule the church above the pope","The pope should return from Avignon to Rome","Peasants should refuse the poll tax",
 "His followers were the Lollards."),
]

CH = dict(id=11, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
