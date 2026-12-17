from lib import *

TITLE = "European Exploration and Conquest (1450-1650)"
INTRO = "Europe started as a minor player in a giant Asian-centered trade world. Portugal and Spain sailed out for spices, gold and souls, conquered huge empires in the Americas, and kicked off the first global economy."

SECTIONS = [
S("The world before Columbus", "globe", """
- The [[afro|Afroeurasian trade world]] linked Asia, Africa and Europe; **Europe was a minor outpost** with few goods Asians wanted.
- **Venetian** middlemen bought spices from Muslim traders.
- Ming China was booming: Admiral [[zheng|Zheng He]] sailed as far as Egypt, but China **abandoned** the voyages after he and the emperor died.
- The [[ottomans|Ottomans]] took **Constantinople (1453)** and controlled routes east, so Europeans wanted routes around them.
"""),
S("Why Europeans went exploring", "ship", """
- **Spices and wealth**, with the Ottomans blocking old routes.
- **Crusading spirit**: Spain's reconquista ended with **Granada (1492)**, seven months before Columbus sailed.
- **Few chances at home** for younger sons; stronger monarchies could pay for voyages.
- **Technology:** the Portuguese [[caravel|caravel]], the triangular lateen sail for maneuvering, the compass, and the astrolabe for finding position.
- [[ptolemy|Ptolemy's Geography]]: a round world with latitude and longitude, but **too small**, so Asia seemed close.
- **Genoese** bankers and sailors financed and ran much of Iberian expansion.
- [[conquistador|Conquistadors]] ("conquerors") sought gold, glory and converts.
"""),
S("Portugal leads the way", "ship", """
- [[henry|Prince Henry the Navigator]] backed voyages to Atlantic islands like **Madeira** (sugar) and down Africa's coast for **gold, slaves and a route to India**.
- [[gama|Vasco da Gama]] rounded the **Cape of Good Hope** and reached **Calicut, India (1498)**, with an Indian pilot's help.
- Portugal used bombardment and treaties to build forts at **Calicut, Malacca, Hormuz and Goa**, fighting Muslim spice traders.
- **Cabral** claimed **Brazil** (1500).
"""),
S("Columbus and the Treaty of Tordesillas", "star", """
- [[columbus|Columbus]], a **Genoese** sailor, wanted a **westward route** to Asia. Portugal said no; **Ferdinand and Isabella** backed him (1492).
- Expecting Japan (thanks to Ptolemy), he landed at **San Salvador** and insisted Cuba was Asia.
- Second voyage: **conquered Hispaniola** and enslaved its people. A poor governor; the Crown kept control.
- **Amerigo Vespucci** realized it was a new continent.
- [[tordesillas|Treaty of Tordesillas (1494)]]: a line down the Atlantic; **Spain west, Portugal east**, which let Portugal claim **Brazil**.
"""),
S("Magellan and other explorers", "ship", """
- [[magellan|Magellan]], a **Portuguese** mariner sailing for **Spain** (Charles V, 1519), sought a western route to the spice islands.
- Rounded South America, crossed the Pacific, **died in the Philippines**; one ship returned (1522).
- Proved the earth was **much larger** than Columbus thought; the western route was too long for trade.
- **John Cabot** (Genoese, for England) reached Newfoundland (1497); **Cartier** explored the St. Lawrence for France.
- English **Jamestown (1607)** and French **Quebec (1608)**. English colonies hugged the coast and had **their own assemblies**; Spain conquered whole empires.
"""),
S("Conquest of the Mexica (Aztec) Empire", "cannon", """
- [[cortes|Cortes]] landed in **1519** with about 600 men.
- The [[mexica|Mexica Empire]], ruled by [[montezuma|Montezuma II]] from **Tenochtitlan**, was **resented by neighbors** it raided for sacrifice and tribute.
- Interpreter [[marina|Dona Marina]] (spoke **Nahuatl and Mayan**) helped Cortes win **native allies**.
- Montezuma **welcomed** Cortes; a Spanish massacre at a festival sparked an uprising in which he died (1520).
- **1521:** Tenochtitlan fell to about 1,000 Spaniards plus **75,000 native allies**, with **disease** devastating the defenders.
"""),
S("Conquest of the Inca Empire", "castle", """
- The [[inca|Inca Empire]] in the Andes had roads and a postal system.
- Weakened by an **epidemic** (possibly smallpox) and a **civil war**.
- [[pizarro|Pizarro]] landed in **1532**, the day **Atahualpa** won the civil war; he captured Atahualpa.
- **Cuzco** fell in **1533**; Spain seized huge amounts of gold and silver.
"""),
S("Running the Spanish empire", "castle", """
- [[viceroyalties|Viceroyalties]]: **New Spain** (Mexico City) and **Peru** (Lima), later New Granada and La Plata.
- Conquerors also built **haciendas** (large estates). A **viceroy** had broad military and civil power, advised by an **audiencia** (board of judges).
- [[encomienda|Encomienda]]: the Crown let conquerors use Native Americans as **laborers or tribute-payers**, supposedly for food, shelter and Christian teaching.
- **Silver** found around 1550 (Bolivia, Mexico).
- Natives died of **smallpox, typhus, flu**, forced labor and violence. **Las Casas**, a missionary, condemned Spanish brutality.
"""),
S("The Columbian exchange", "fire", """
- [[columbian|Columbian exchange]]: plants, animals and diseases crossing between the Old and New Worlds.
- **To the Americas:** horses, cattle, sheep, pigs, wheat, sugar. The **horse** changed travel and war.
- **To Europe:** **maize, potatoes, tomatoes**, beans, squash, peppers. Europeans **first distrusted** potatoes and tomatoes, then they fed Europe.
- **Worst effect:** Old World diseases killed huge numbers of Native Americans.
"""),
S("Slavery, silver and the first global economy", "coin", """
- [[global|A first global economy]]: Spanish **silver flowed to China**, which had huge demand for it; **Manila** linked Spain's empire across the Pacific.
- [[sugar|Sugar plantations]] (Atlantic islands, then **Brazil** and the Caribbean) used enslaved Africans; over **10 million** shipped.
- High deaths on plantations kept demand for new slaves high.
- Slavery built a new level of **racial inequality**; Brazil developed a complex racial mix.
- New doubt: [[montaigne|Montaigne]] said people call "barbaric" whatever differs from their own customs.
"""),
]

TERMS = [
T("afro","Afroeurasian trade world","Late medieval trade network linking Asia, Africa and Europe.","Chinese, Indian, Arab, African and Venetian merchants.","Demand for spices, silks and luxuries.","Europeans explored to get a bigger share.","Europe was a minor player, not the center.","globe",True),
T("zheng","Zheng He","Ming Chinese admiral.","Ming China.","China's wealth after the Mongols fell.","Sailed as far as Egypt; voyages abandoned after his death.","China out-sailed Europe, then stopped.","ship",True),
T("ottomans","Ottoman Empire","Muslim empire that took Constantinople in 1453.","Ottoman Turks.","Expansion; control of eastern trade.","Europeans sought sea routes around them.","A key push factor for exploration.","crown",True),
T("conquistador","Conquistador","Spanish 'conqueror' such as Cortes or Pizarro.","Spanish adventurers, often younger sons.","Gold, glory, converts; few chances at home.","Conquered the Mexica and Inca Empires.","Motives: 'God, gold and glory'.","swords",True),
T("caravel","Caravel","Small, light, three-mast Portuguese ship.","Portuguese shipbuilders.","Galleys could not handle the Atlantic.","Made Atlantic and African voyages possible.","Portuguese technology.","ship",True),
T("ptolemy","Ptolemy's Geography","Classical work showing a round world with latitude and longitude.","Reintroduced to Europe about 1410.","Mapmakers combined it with new knowledge.","Made the world too small, so Columbus expected Asia nearby.","Explains Columbus's mistake.","book",True),
T("henry","Prince Henry the Navigator","Portuguese prince (1394-1460) who sponsored voyages.","Portugal.","Gold, slaves, converts, a route to India.","Madeira sugar; African coast forts.","Portugal's early leader, not a sailor himself.","crown",True),
T("gama","Vasco da Gama","Portuguese captain who reached Calicut, India, in 1498.","Helped by an Indian pilot.","Sea route to India's spices.","Led to forts at Calicut, Malacca, Hormuz, Goa.","Around Africa, east to India.","ship",True),
T("columbus","Christopher Columbus","Genoese navigator who sailed west for Spain in 1492.","Backed by Ferdinand and Isabella.","Westward route to Asia; spread Christianity.","Thought he reached Asia; enslaved people on Hispaniola.","West to the Americas, not around Africa.","ship",True),
T("tordesillas","Treaty of Tordesillas (1494)","Divided new lands between Spain and Portugal.","Spain and Portugal.","Avoid conflict over discoveries.","Spain west of the line; Portugal east, so Brazil was Portuguese.","Explains Portuguese Brazil.","scroll",True),
T("magellan","Ferdinand Magellan","Portuguese mariner sailing for Spain (1519).","Sent by Charles V.","Western route to the spice islands.","Died in the Philippines; one ship completed the voyage in 1522.","Proved the earth was much bigger.","ship",True),
T("cortes","Hernando Cortes","Conqueror of the Mexica (1519-1521).","With native allies and Dona Marina.","Gold and glory; Mexica's neighbors resented them.","Took Tenochtitlan in 1521.","Mexico, not Peru.","swords",True),
T("mexica","Mexica (Aztec) Empire","Empire in Mexico with capital Tenochtitlan.","Ruled by Montezuma II.","Warred on neighbors for captives and tribute.","Fell in 1521.","Allies and disease mattered as much as Spanish guns.","castle",True),
T("montezuma","Montezuma II","Mexica ruler (r. 1502-1520).","Mexica Empire.","Welcomed Cortes instead of attacking.","Died in the 1520 uprising.","Mexica, not Inca, ruler.","crown",True),
T("marina","Dona Marina (Malintzin)","Cortes's native interpreter.","Spoke Nahuatl and Mayan; given to the Spanish as a slave.","Cortes needed translation and diplomacy.","Helped win alliances.","Key to Cortes's alliances.","quill",True),
T("inca","Inca Empire","Andean empire with roads and a postal system.","Atahualpa; conquered by Pizarro.","Weakened by epidemic and civil war.","Cuzco fell in 1533.","Peru, not Mexico.","castle",True),
T("pizarro","Francisco Pizarro","Conqueror of the Incas.","Captured Atahualpa.","Gold and silver.","Took Cuzco (1533).","Landed just as the civil war ended.","swords",True),
T("viceroyalties","Viceroyalties","Spanish imperial provinces ruled by viceroys.","New Spain (Mexico City), Peru (Lima); later New Granada, La Plata.","Control of a huge empire.","Viceroys advised by audiencias.","Know the two capitals.","scroll",True),
T("encomienda","Encomienda system","Crown grant of Native labor or tribute to conquerors.","Spanish conquerors and Native Americans.","Labor for farms, ranches, mines.","Abuse; Las Casas protested.","A grant of people's labor, not of land.","scroll",True),
T("columbian","Columbian exchange","Swap of plants, animals and diseases between hemispheres.","Europeans, Africans, Native Americans.","Followed Columbus's voyages.","New crops fed Europe; diseases devastated Native Americans.","Horses went west; potatoes and maize came east.","fire",True),
T("global","First global economy","Trade linking the Americas, Europe, Africa and Asia.","Spain, Portugal, China.","China's huge demand for silver.","Silver flowed to China via Europe and Manila.","Silver was the link.","coin",True),
T("sugar","Sugar plantations and slavery","Plantations worked by enslaved Africans.","Portuguese and Spanish planters.","Labor demand; high deaths.","Over 10 million Africans shipped.","Began on Atlantic islands, then Brazil and the Caribbean.","coin",True),
T("montaigne","Michel de Montaigne","French essayist.","Montaigne.","Saw Europeans judging others by their own customs.","Began an era of doubt about European superiority.","Skepticism, not racism.","book",True),
]

FINAL_TOPICS = [
FT("afroT","The Afroeurasian trade world and why Europeans explored","afro"),
FT("tech","Technology and ideas that made voyages possible","caravel"),
FT("port","Portuguese exploration and empire","henry"),
FT("col","Columbus and the Treaty of Tordesillas","columbus"),
FT("mag","Magellan and other explorers","magellan"),
FT("mex","Conquest of the Mexica Empire","cortes"),
FT("inc","Conquest of the Inca Empire","inca"),
FT("spain","Running the Spanish empire","viceroyalties"),
FT("exch","The Columbian exchange","columbian"),
FT("slaveE","Slavery, silver and the global economy","global"),
]

QUESTIONS = [
# afro
Q("afroT","What was Europe's place in the Afroeurasian trade world before 1500?",
 "A minor outpost with few goods Asians wanted","The center, supplying most luxury goods traded","A major supplier of silver to Ming China already","The chief sea power of the Indian Ocean trade",
 "Europe was peripheral; Venetians bought spices from Muslim middlemen."),
Q("afroT","Why did the Ottoman capture of Constantinople push Europeans to explore?",
 "It gave the Ottomans control of trade routes to the East","It ended the Venetian spice trade with the Muslim world entirely","It sent Byzantine sailors west with new maps of Asia","It made Spain's reconquista impossible to finish",
 "Europeans wanted routes that bypassed the Ottomans."),
Q("afroT","What happened to China's great voyages under Zheng He?",
 "China abandoned them after he and the emperor died","They reached Europe and began trade with Venice","They were defeated by the Portuguese at Calicut","They were expanded to the Americas by later emperors",
 "Ming China stopped its voyages."),
Q("afroT","How did the reconquista contribute to Spanish exploration?",
 "It fed a crusading spirit and left younger nobles seeking fortune","It gave Spain control of the routes to the spice islands","It united Spain and Portugal under one crown for overseas exploration","It brought Genoese bankers to finance Spain's wars",
 "Granada fell in 1492, just seven months before Columbus sailed."),
Q("afroT","Which group helped finance and run Iberian expansion?",
 "Genoese merchants and bankers","Venetian merchants and bankers","Dutch merchants and bankers","Ottoman merchants and bankers",
 "Genoese money and skill; Venetians controlled the older eastern trade."),
Q("afroT","Who were the Venetians' main suppliers of spices before 1500?",
 "Muslim traders in the eastern Mediterranean","Portuguese traders based at the forts of Calicut and Goa","Chinese fleets sailing to Egypt","Genoese bankers in Seville",
 "Venice bought from Muslim middlemen."),
# tech
Q("tech","What was the caravel?",
 "A small, light, three-mast Portuguese ship","A large oared galley used in the Mediterranean","A navigational tool for measuring latitude","A Spanish warship built for the Pacific crossing",
 "The caravel handled the Atlantic better than galleys."),
Q("tech","How did Ptolemy's Geography shape Columbus's voyage?",
 "It made the world seem small, so Asia seemed near","It showed the Americas lying between Europe and Asia","It proved the earth was much larger than expected","It showed a safe sea route around Africa to India",
 "Ptolemy underestimated the earth's size."),
Q("tech","Which tool or idea did Ptolemy's Geography contribute?",
 "Latitude and longitude on a round world","The lateen sail for sailing into the wind","The magnetic compass from China","The caravel's three-mast design",
 "Ptolemy's maps used latitude and longitude."),
M("tech","Match each item to its role in exploration:",
 [("Caravel","Light Portuguese ship for the Atlantic"),("Ptolemy's Geography","Round world drawn too small"),("Astrolabe","Instrument for finding position"),("Lateen sail","Triangular sail for maneuvering")],
 "Ships, maps and instruments all mattered."),
Q("tech","Which statement about Ptolemy's Geography is accurate?",
 "It was right that the world was round but wrong about its size","It was right about the world's size but drew it as a flat disk","It correctly showed the Americas but misplaced Africa","It was written by a Portuguese mapmaker for Prince Henry",
 "Round, with latitude and longitude, but too small."),
# port
Q("port","What did Prince Henry the Navigator's voyages seek?",
 "Gold, slaves and a sea route to India","Gold, silver and a western route to China","Spices, silk and a northern route to Asia","Land, furs and a passage through North America",
 "Henry pushed down the African coast and settled Atlantic islands."),
Q("port","What did Vasco da Gama accomplish in 1498?",
 "He reached Calicut, India, by sailing around Africa","He reached the Philippines by sailing west for Spain","He claimed Brazil for Portugal on the way to India","He reached Newfoundland by sailing west for England",
 "Da Gama rounded the Cape of Good Hope with an Indian pilot's help."),
Q("port","How did Portugal build its Indian Ocean empire?",
 "With bombardment and treaties to set up trading forts","By conquering large inland kingdoms in India","By forming a lasting alliance with the Muslim spice traders","By settling large numbers of Portuguese farmers",
 "Forts at Calicut, Malacca, Hormuz and Goa."),
Q("port","Who claimed Brazil for Portugal in 1500?",
 "Pedro Cabral","Vasco da Gama","Ferdinand Magellan","Amerigo Vespucci",
 "Cabral, under the Tordesillas line."),
M("port","Match each explorer to his voyage:",
 [("Vasco da Gama","Around Africa to Calicut"),("Columbus","West to San Salvador"),("Magellan","Around South America to the Philippines"),("John Cabot","West to Newfoundland for England")],
 "Four voyages, four directions."),
Q("port","What crop thrived on Portugal's Atlantic island of Madeira?",
 "Sugar","Tobacco","Cotton","Pepper",
 "Madeira became a sugar island, a model for later plantations."),
# col
Q("col","Why did Ferdinand and Isabella back Columbus in 1492?",
 "He promised a westward route to Asia's wealth","He promised a route to India around Africa","He promised to find a new continent for settlement","He promised to conquer Granada for them",
 "Columbus sought a westward route; Portugal had already turned him down."),
Q("col","What did Columbus believe about the lands he reached?",
 "That they were part of Asia","That they were a new continent","That they were Atlantic islands like Madeira","That they belonged to Portugal by treaty",
 "He insisted Cuba was part of Asia; Vespucci realized it was a new continent."),
Q("col","Who realized that the lands Columbus reached were a new continent?",
 "Amerigo Vespucci","Christopher Columbus","Ferdinand Magellan","Pedro Cabral",
 "The Americas are named for Vespucci."),
Q("col","What did the Treaty of Tordesillas (1494) do?",
 "Spain got lands west of a line, Portugal lands east","Gave Portugal lands west of a line and Spain lands east","Gave Spain the Americas and Portugal all of Africa","Gave Spain Brazil and Portugal the Caribbean islands",
 "The line let Portugal claim Brazil."),
Q("col","How did Columbus treat the Taino of Hispaniola on his second voyage?",
 "He conquered the island and enslaved its people","He traded peacefully and left the Taino independent","He converted them and gave them self-rule","He moved them to Spain as paid sailors",
 "He forcibly subjugated Hispaniola."),
Q("col","Columbus's nationality and sponsor were",
 "Genoese, sailing for Spain","Spanish, sailing for Spain","Portuguese, sailing for Spain","Genoese, sailing for Portugal",
 "A Genoese sailor; Portugal turned him down."),
# mag
Q("mag","What did Magellan's voyage prove?",
 "The earth was much larger than Columbus thought","The earth was smaller than Ptolemy thought","A western route to Asia was short and profitable","The Americas were part of Asia",
 "The western route was too long for trade."),
Q("mag","Magellan was a",
 "Portuguese mariner sailing for Spain","Spanish mariner sailing for Spain","Genoese mariner sailing for England","Portuguese mariner sailing for Portugal",
 "Charles V of Spain sponsored him."),
Q("mag","What happened to Magellan himself?",
 "He died in the Philippines","He returned to Spain in 1522","He died rounding South America","He died in the Spice Islands",
 "Only one ship and 18 men made it home."),
Q("mag","How did English North American colonies differ from Spanish ones?",
 "They hugged the coast and had their own assemblies","They conquered large native empires far inland from the coast","They were run by viceroys with audiencias","They used the encomienda for native labor",
 "England settled the coast; Spain conquered empires."),
Q("mag","Which explorer is correctly matched to the country he sailed for?",
 "John Cabot: England","John Cabot: France","Jacques Cartier: England","Magellan: Portugal",
 "Cabot (Genoese) sailed for England; Cartier for France; Magellan for Spain."),
Q("mag","Which pair of settlements was founded by England and France?",
 "Jamestown (England) and Quebec (France)","Quebec (England) and Jamestown (France)","Jamestown (England) and Manila (France)","New Amsterdam (England) and Quebec (France)",
 "Jamestown 1607; Quebec 1608."),
# mex
Q("mex","What most helped Cortes defeat the Mexica?",
 "Native allies who resented the Mexica, plus disease","Native allies who resented the Inca, plus disease","A larger Spanish army than the Mexica could ever field","Montezuma's decision to surrender the empire",
 "About 1,000 Spaniards fought with 75,000 native allies."),
Q("mex","What was Dona Marina's role?",
 "Interpreter who spoke Nahuatl and Mayan","Mexica princess who led the uprising","Inca noblewoman who aided Pizarro","Spanish noblewoman who governed Mexico",
 "She helped Cortes build alliances."),
Q("mex","How did Montezuma II respond when Cortes arrived?",
 "He welcomed him into Tenochtitlan","He attacked the Spanish on the coast","He fled the capital at once","He allied with the Inca against him",
 "An uprising after a Spanish massacre led to his death in 1520."),
Q("mex","Why were many native peoples willing to ally with Cortes?",
 "The Mexica raided them for sacrifice and tribute","The Mexica had allied with the distant Inca against them","Cortes promised to end the encomienda system","They had converted to Christianity first",
 "Neighbors resented Mexica domination."),
Q("mex","What sparked the 1520 uprising in Tenochtitlan?",
 "A Spanish massacre of warriors at a festival","Montezuma's refusal to give up his gold and treasure","The arrival of smallpox in the city","A civil war between rival heirs",
 "Montezuma died in the uprising."),
M("mex","Match each person to the right empire or role:",
 [("Montezuma II","Ruler of the Mexica"),("Atahualpa","Ruler of the Inca"),("Dona Marina","Cortes's interpreter"),("Las Casas","Critic of Spanish brutality")],
 "Two rulers, an interpreter, and a critic."),
# inca
Q("inc","What weakened the Inca Empire before Pizarro arrived?",
 "An epidemic and a civil war","A Mexica invasion and famine","A Portuguese attack and famine","A revolt of its native allies",
 "Pizarro landed the day Atahualpa won the civil war."),
Q("inc","Who captured the Inca ruler Atahualpa?",
 "Francisco Pizarro","Hernando Cortes","Vasco da Gama","Pedro Cabral",
 "Cortes conquered the Mexica; Pizarro the Inca."),
Q("inc","Which feature was the Inca Empire known for?",
 "A network of roads and a postal system","An island capital in a lake","Huge fleets on the Pacific","Fortified trading posts along the Pacific coast",
 "The island capital was Tenochtitlan (Mexica)."),
Q("inc","Which Inca city fell to the Spanish in 1533?",
 "Cuzco","Tenochtitlan","Lima","Calicut",
 "Lima later became the capital of the Viceroyalty of Peru."),
M("inc","Match each conquest fact to the right empire:",
 [("Tenochtitlan","Mexica"),("Cuzco","Inca"),("Civil war before conquest","Inca"),("75,000 native allies","Mexica")],
 "Mixing up the two conquests is a classic mistake."),
# spain
Q("spain","What was the encomienda system?",
 "Crown grants letting conquerors use Native labor or tribute","Crown grants of land and estates to Spanish settlers in New Spain","Debt bondage that tied workers to estates","A board of judges advising each viceroy",
 "Encomienda = labor or tribute; audiencia = judges."),
Q("spain","What were the capitals of New Spain and Peru?",
 "Mexico City and Lima","Mexico City and Cuzco","Tenochtitlan and Cuzco","Havana and Lima",
 "Cuzco was the old Inca capital."),
Q("spain","What was an audiencia?",
 "A board of judges advising a viceroy","An estate worked by native laborers","A grant of tribute to a conqueror","A council that elected the viceroy",
 "The viceroy held broad power, advised by the audiencia."),
Q("spain","Who strongly criticized Spanish brutality toward Native Americans?",
 "Bartolome de Las Casas, a missionary","Amerigo Vespucci, a navigator","Michel de Montaigne, a Spanish bishop","Francisco Pizarro, a conquistador",
 "Las Casas condemned it."),
Q("spain","What was the biggest cause of Native American deaths?",
 "Old World diseases like smallpox","Wars between the Mexica and Inca","Famine caused by new crops","Emigration to Europe",
 "Natives had no immunity."),
Q("spain","What did the Spanish discover around 1550 that reshaped the empire's economy?",
 "Silver in Bolivia and Mexico","Gold in Brazil and Peru","Sugar in Mexico and Peru","Spices in the Philippines",
 "Native Americans worked the silver mines."),
M("spain","Match each Spanish institution to its description:",
 [("Viceroy","Governor with broad military and civil power"),("Audiencia","Board of judges"),("Encomienda","Grant of native labor or tribute"),("Hacienda","Large estate")],
 "Four parts of colonial rule."),
# exch
Q("exch","Which crops traveled from the Americas to Europe?",
 "Maize, potatoes and tomatoes","Wheat, rice and sugar","Maize, wheat, bananas and squash","Potatoes, rice and sugar",
 "Wheat, rice, sugar and bananas went the other way."),
Q("exch","Which animal transformed travel and warfare in the Americas?",
 "The horse","The pig","The ox","The camel",
 "Europeans brought horses, cattle, sheep and pigs."),
Q("exch","How did Europeans first react to potatoes and tomatoes?",
 "They distrusted them, but over time the crops fed Europe","They adopted them at once as luxury foods for the rich nobility","They banned them as foods from pagan lands","They grew them only for sale back to the Americas",
 "They were thought poisonous or fit for livestock."),
Q("exch","What was the most devastating effect of the Columbian exchange?",
 "Old World diseases killing huge numbers of Native Americans","American diseases killing large numbers of European settlers","New crops causing famine in Europe","European livestock replacing all native crops",
 "Smallpox, typhus and flu were catastrophic."),
Q("exch","Which went from Europe to the Americas?",
 "Wheat and sugar","Maize and squash","Potatoes and peppers","Tomatoes and beans",
 "The others came from the Americas."),
# slave/global
Q("slaveE","What tied together the first global economy?",
 "Spanish silver flowing to China","Portuguese sugar flowing to India","Chinese silk flowing to the Americas","African gold flowing to Spain",
 "China's huge demand for silver."),
Q("slaveE","What role did Manila play?",
 "It linked Spanish America to Asia across the Pacific","It was Portugal's main fortified port in the Indian Ocean","It was the capital of the Viceroyalty of Peru","It was where Magellan's last ship returned",
 "Silver crossed the Pacific through Manila."),
Q("slaveE","Why did sugar plantations keep demand for slaves so high?",
 "Death rates on plantations were extremely high","Plantation owners freed slaves after five years","Native workers were paid higher wages","Sugar needed workers only in the off-season",
 "High deaths kept demand for new shipments."),
Q("slaveE","Where did plantation slavery first develop before spreading to Brazil and the Caribbean?",
 "Portugal's Atlantic islands","Spain's silver mines in Mexico","England's colonies in Virginia","The Philippines",
 "Madeira and other islands came first."),
Q("slaveE","What did Montaigne argue about 'barbarism'?",
 "People call barbaric whatever differs from their own customs","Native Americans were barbaric and needed conversion by missionaries","Europeans were barbaric for practicing slavery","Barbarism came from a lack of written law",
 "He began an era of doubt about European superiority."),
Q("slaveE","Roughly how many Africans were shipped across the Atlantic in this era?",
 "Over 10 million","About 1 million","About 75,000","About 500,000",
 "Over 10 million."),
Q("col","Why was Brazil the one part of the Americas claimed by Portugal?",
 "It lay east of the Tordesillas line","It lay west of the Tordesillas line","Columbus had claimed it for Portugal","Magellan claimed it on his way west",
 "Tordesillas gave Portugal lands east of the line; Cabral claimed Brazil in 1500."),
Q("slaveE","What long-term social effect did Atlantic slavery have?",
 "A new level of racial inequality","The end of serfdom in Europe","Equal rights for free Africans","The decline of sugar production",
 "Slavery fostered racial inequality."),
]

CH = dict(id=14, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
