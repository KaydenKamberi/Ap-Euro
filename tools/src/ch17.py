from lib import *

TITLE = "The Expansion of Europe (1650-1800)"
INTRO = "In the 1700s Europe's economy grew again, led by the Atlantic powers (the Dutch Republic, France and above all England). More food, more people, rural industry, trade wars and colonies all pushed each other forward."

SECTIONS = [
S("Farming: from open fields to enclosure", "castle", """
- In 1700 at least **80%** of western Europeans farmed; a bad harvest every 8-9 years could kill a third of a village.
- Old way: the [[openfield|open-field system]]: village land in long strips, one shared schedule, land left **fallow** to recover.
- Breakthrough: **crop rotation that ended the fallow year**, alternating grain with nitrogen-restoring crops (**clover**, peas, beans, turnips). More fodder meant more animals and manure.
- **The Dutch led**; Dutch engineer **Vermuyden** drained English fens. In England, **Jethro Tull** pushed seed drills and horse plowing; **Arthur Young** promoted enclosure.
- [[enclosure|Enclosure]]: fencing fields and dividing the **commons** into private plots. The poor lost grazing and firewood rights. Widespread only in **England and the Low Countries** by 1800.
- Result in England: [[proletarian|proletarianization]], small farmers turned into landless wage workers.
"""),
S("The population explosion", "heart", """
- Before 1700, **famine, disease and war** held population down. From 1700 to 1835 Europe's population **doubled**.
- Main cause: **fewer deaths**, not more births.
- **Plague disappeared:** last big western outbreak at **Marseilles (1720)**; quarantines helped.
- Better water and drainage; **smallpox inoculation** (mostly in England at first).
- Better **roads and canals** moved emergency food, softening famines.
- Rural industry let some women marry younger.
"""),
S("Cottage industry and the putting-out system", "factory", """
- [[cottage|Cottage industry]]: goods made with hand tools in peasants' homes, mostly **textiles**.
- [[putting|Putting-out system]]: a **merchant capitalist** supplies raw materials; rural workers process them at home and are paid by the piece.
- Why it grew: cheap rural labor and **no guild rules** in the countryside.
- Strongest in **England**, Flanders and the Dutch Republic.
- [[industrious|Industrious revolution]] (Jan de Vries): families worked more for wages to **buy consumer goods**; women's paid work rose; households less self-sufficient.
"""),
S("Guilds and the debate over them", "scroll", """
- [[guilds|Guilds]]: urban trade associations with a **monopoly** over their trade; controlled apprentices, hiring and shops.
- Members paid fees and made a masterpiece; masters' sons got in easily. Guilds gave social and religious identity.
- France: **Colbert** revived guilds for quality control and taxes (Paris: 60 guilds in 1672, 129 by 1691).
- Critics: guilds blocked competition and raised prices.
"""),
S("Adam Smith and economic liberalism", "bulb", """
- [[smith|Adam Smith]], The Wealth of Nations (**1776**): free competition plus self-interest improves everyone's life.
- Attacked **mercantilism** and guild monopolies.
- Government's only three duties: **defense, courts and police, and public works** private investors won't fund.
- Basis of [[econlib|economic liberalism]] (later called laissez faire).
- Not pure "greedy capitalism": he **welcomed rising wages** and worried the division of labor could **demoralize workers**.
"""),
S("Mercantilism and the Navigation Acts", "coin", """
- [[mercantilism|Mercantilism]]: state regulation to build **national power** via a **favorable balance of trade** and stored gold for wars.
- England's [[navacts|Navigation Acts]] (Cromwell, **1651**; extended 1660, 1663): imports on British ships; colonists ship on British ships and buy European goods through Britain.
- Aimed at the **Dutch**. With three **Anglo-Dutch wars**, they hurt Dutch shipping; England took **New Amsterdam** (New York) in 1664.
- Great Britain formed in **1707** (England plus Scotland).
"""),
S("Wars for empire and the Treaty of Paris", "swords", """
- [[spansucc|War of the Spanish Succession]] (from 1701): Britain won the **asiento** (Spain's African slave trade) and one trade ship a year to Spanish colonies.
- [[austsucc|War of the Austrian Succession]] (1740-1748): began when **Frederick the Great** seized **Silesia**; spread to Anglo-French fights in India and North America.
- **Seven Years' War** (1756-1763) ended with the [[paris1763|Treaty of Paris (1763)]]:
- France lost **North America and India** (kept only **Pondicherry**).
- France **kept its sugar islands** (Saint-Domingue, Martinique, Guadeloupe).
- **Spain got Louisiana** from France. Britain became the leading colonial power.
"""),
S("The Atlantic slave trade", "ship", """
- [[slavetrade|Atlantic slave trade]]: driven by **plantation agriculture**; peaked in the 1700s; more than **12 million Africans** forced across the Atlantic.
- The "triangle trade" (goods to Africa, slaves to the Americas, sugar, tobacco and cotton to Europe) oversimplifies; much trade ran between colonies.
- Some African rulers grew rich and bought guns, but slave-raiding wars spread; harm outweighed gains.
- **Saint-Domingue** (Haiti): about 500,000 slaves by 1789; top coffee and sugar producer.
- Opposition: former slave **Olaudah Equiano**; abolition became Britain's first mass public-opinion movement. Britain banned the **slave trade in 1807** (slavery itself lasted longer).
- Paradox: the Enlightenment era also saw slavery expand.
"""),
S("Colonies and India", "globe", """
- Spain's empire revived with silver mining. Landowners used [[peonage|debt peonage]]: workers bound by endless debt, like serfdom. Societies had complex racial hierarchies.
- British colonies: whole **families** migrated; laws banned marriage between whites and Africans or Native Americans.
- Enlightenment ideas pushed colonists to want **more autonomy**.
- India: the English and Dutch **East India Companies** competed as Mughal power faded. [[plassey|Robert Clive]] won **Plassey (1757)** and took **Bengal**.
- 1765: the Mughal emperor granted the Company **diwani**, the right to collect taxes and run Bengal.
"""),
]

TERMS = [
T("openfield","Open-field system","Village fields cut into narrow strips, farmed on one shared schedule.","Peasant villages.","Tradition; soil needed fallow time.","Low yields; challenged by new rotation and enclosure.","The 'before' picture of farming.","castle",True),
T("enclosure","Enclosure","Fencing fields and dividing common land into private plots.","Landowners, improvers like Arthur Young; opposed by the poor.","Improvers said new methods needed compact fields.","Widespread only in England and the Low Countries by 1800.","Progress for owners, loss of the commons for the poor.","castle",True),
T("proletarian","Proletarianization","Small farmers turned into landless rural wage workers.","English peasants.","Enclosure ended access to the commons.","A big landless labor force in England.","Sets up the Industrial Revolution's workforce.","factory",True),
T("cottage","Cottage industry","Hand-tool manufacturing in rural homes.","Rural families; merchant capitalists.","Population growth left people with little land.","Crucial in English textiles.","Step toward industrialization.","factory",True),
T("putting","Putting-out system","Merchant supplies raw materials; workers process at home, paid by the piece.","Merchant capitalists and rural workers.","Cheap labor; no guild rules in the countryside.","Grew fast in England, Flanders, the Dutch Republic.","Rural, home-based, merchant-run: not a guild and not a factory.","scroll",True),
T("industrious","Industrious revolution","Jan de Vries's term: households working more to buy consumer goods.","Families, especially women.","Desire for consumer goods and cash.","Less self-sufficient, more buying power, more women earning wages.","About consumption and work hours, not machines.","coin",True),
T("guilds","Guild system","Urban trade associations with monopolies.","Masters and apprentices; Colbert revived them.","Quality control, limits on competition, social identity.","Attacked by Smith and other critics.","Urban monopoly vs. rural putting-out.","hat",True),
T("smith","Adam Smith","Author of The Wealth of Nations (1776).","Critic of mercantilism and guilds.","Believed competition and self-interest help society.","Government limited to defense, courts and police, and some public works.","Also welcomed rising wages and worried about bored workers.","bulb",True),
T("econlib","Economic liberalism","Free competition with minimal government interference.","Smith and free-trade supporters.","Reaction against mercantilism and guilds.","Later called laissez faire.","Opposite of mercantilism.","coin",True),
T("mercantilism","Mercantilism","State economic regulation to increase national power.","Colbert in France; England's Navigation Acts.","Gold paid for wars.","Trade restrictions and colonial monopolies.","Goal = favorable balance of trade.","coin",True),
T("navacts","Navigation Acts","English trade laws (1651, 1660, 1663).","Cromwell, then Charles II; aimed at the Dutch.","Kill foreign competition; build shipping.","Hurt the Dutch; England took New Amsterdam (1664).","Mercantilism in action.","ship",True),
T("spansucc","War of the Spanish Succession","War beginning in 1701 over Spain's throne.","Britain and allies vs France and Spain.","Fear of French-Spanish union.","Britain gained the asiento and one ship a year to Spanish colonies.","Gave Britain a slave-trade monopoly.","swords",True),
T("austsucc","War of the Austrian Succession","1740-1748 war.","Prussia, Austria, Britain, France.","Frederick the Great seized Silesia.","Grew into Anglo-French war in India and North America.","Started over Silesia, not colonies.","swords",True),
T("paris1763","Treaty of Paris (1763)","Treaty ending the Seven Years' War.","Britain, France, Spain.","British victory on all colonial fronts.","France lost North America and India (but Pondicherry), kept sugar islands; Spain got Louisiana.","Britain's colonial triumph.","scroll",True),
T("slavetrade","Atlantic slave trade","Forced migration of over 12 million Africans.","European traders, African rulers, planters.","Plantation agriculture's labor demand.","British slave trade banned 1807.","Peaked in the Enlightenment century.","ship",True),
T("peonage","Debt peonage","Workers kept in permanent debt to a landowner.","Spanish colonial landowners and Indigenous workers.","Stable labor supply.","Bound families to estates for generations.","Spanish colonies, like serfdom.","money",True),
T("plassey","Battle of Plassey (1757)","East India Company victory that won Bengal.","Robert Clive.","British-French rivalry; Mughal decline.","Diwani granted in 1765.","Start of British rule in India.","cannon",True),
]

FINAL_TOPICS = [
FT("agri","Agricultural change, enclosure and proletarianization","enclosure"),
FT("pop","The population explosion"),
FT("rural","Cottage industry and the putting-out system","putting"),
FT("guildsT","Guilds and the debate over them","guilds"),
FT("smithT","Adam Smith and economic liberalism","smith"),
FT("merc","Mercantilism and the Navigation Acts","mercantilism"),
FT("wars","Wars of empire and the Treaty of Paris","paris1763"),
FT("slave","The Atlantic slave trade","slavetrade"),
FT("colonies","Colonial societies and India","plassey"),
]

QUESTIONS = [
# agri
Q("agri","What made the new agricultural methods of the 1700s more productive?",
 "Rotating grain with clover and turnips, which ended the fallow year","Planting wheat every year, which kept all fields in grain production","Leaving more land fallow, which let the exhausted soil fully recover","Using enclosed fields only for wheat, which raised grain prices",
 "Nitrogen-restoring crops replaced the fallow year and fed more animals."),
Q("agri","Which country led Europe in the new farming methods?",
 "The Dutch Republic","France","The kingdom of Prussia","Spain",
 "The Dutch led; Vermuyden even drained English fens."),
Q("agri","Why did many poor villagers oppose enclosure?",
 "They lost the commons they used for grazing and firewood","They were forced by landlords to grow turnips and clover instead of wheat","They had to pay guild fees to keep farming","They lost their freedom and became serfs",
 "The commons were vital to the rural poor; enclosure took them away."),
Q("agri","By the end of the 1700s, enclosure was widespread mainly in",
 "England and the Low Countries","England and France","France and the western German states","Prussia and Russia",
 "Only England and the Low Countries had enclosed widely."),
Q("agri","What does proletarianization mean in this chapter?",
 "Small farmers becoming landless rural wage workers","Peasants becoming serfs bound to a lord's estate","Urban artisans becoming members of guilds","Rural workers taking raw materials from merchant capitalists",
 "Enclosure turned English small farmers into landless laborers. The last option describes putting-out."),
Q("agri","Which is accurate about Jethro Tull and Arthur Young?",
 "Tull promoted seed drills; Young promoted enclosure","Tull promoted enclosure; Young promoted seed drills","Tull drained the fens; Young promoted turnips","Tull wrote The Wealth of Nations; Young drained fens",
 "Tull = seed drills and horse plowing; Young = enclosure; Vermuyden = draining fens."),
M("agri","Match each person to their role in farming change:",
 [("Jethro Tull","Seed drills and horse-drawn plowing"),("Arthur Young","Cheered on enclosure"),("Cornelius Vermuyden","Drained English fens"),("Jan de Vries","Coined 'industrious revolution'")],
 "Three improvers and one historian, easy to blur."),
Q("agri","What did later research suggest about enclosure?",
 "Open-field villages could also adopt the new methods","Enclosure was strictly required for any new crop rotation","Enclosure lowered production in England","Enclosure spread fastest in eastern Europe",
 "Enclosure was not strictly required; open-field regions could innovate too."),
# pop
Q("pop","What mainly caused Europe's population to grow in the 1700s?",
 "Fewer deaths","More births","Immigration from the colonies","Earlier marriage everywhere",
 "Declining mortality was the main cause; earlier marriage mattered only in some areas."),
Q("pop","Where was the last great outbreak of plague in western Europe?",
 "Marseilles, 1720","London, 1665","Paris, 1720","Venice, 1630, and Naples",
 "About 100,000 died at Marseilles in 1720; then plague disappeared."),
Q("pop","Which medical advance did the most to reduce deaths in the 1700s?",
 "Smallpox inoculation, mostly in England at first","Smallpox vaccination, spread across Europe by French doctors","Quarantine of all cities hit by cholera","Germ theory, taught in medical schools",
 "Inoculation against smallpox, first common in England."),
Q("pop","How did better roads and canals help population grow?",
 "They moved emergency food and softened famines","They let surplus people move to the colonies","They spread smallpox inoculation to remote rural villages","They ended the wars that had killed so many",
 "Transport moved food to hungry areas."),
Q("pop","Which three factors had held Europe's population down before 1700?",
 "Famine, epidemic disease and war","Famine, emigration and late marriage","Disease, enclosure and war","War, guild rules and emigration",
 "Famine, disease and war kept deaths high."),
Q("pop","How fast did Europe's population grow from 1700 to 1835?",
 "It doubled","It tripled","It grew by about 10%","It stayed level until 1800",
 "It doubled."),
# rural
Q("rural","In the putting-out system, who supplied the raw materials?",
 "A merchant capitalist","The guild master","The village lord","The rural worker's family",
 "The merchant provided materials and paid by the piece."),
Q("rural","Why did rural industry grow especially fast in the 1700s?",
 "Cheap labor and no guild rules in the countryside","Cheap labor and new steam-powered spinning machines","Guild protection and royal subsidies","Mercantilist bans on urban workshops",
 "No guild restrictions plus cheap labor drew merchants to the countryside."),
Q("rural","Where was cottage industry strongest?",
 "England, Flanders and the Dutch Republic","France, Spain and Italy","Prussia, Austria and Russia","Scotland, Ireland and the Austrian Netherlands",
 "England led; by 1700 English industry was more rural than urban."),
Q("rural","Jan de Vries's 'industrious revolution' refers to",
 "households working more to buy consumer goods","workers moving from homes into factories","farmers adopting clover and turnips","merchants forming new guilds in the countryside villages",
 "Families worked harder for wages to buy goods; women's paid work rose."),
Q("rural","One effect of the industrious revolution on households was that they became",
 "less self-sufficient but better able to buy goods","more self-sufficient and less tied to the cash market","bound to merchants by permanent debt","organized into rural guilds",
 "They bought more and produced less for themselves."),
M("rural","Match each system to how it worked:",
 [("Putting-out system","Merchant supplies materials to rural homes"),("Guild system","Urban monopoly over a trade"),("Open-field system","Village strips on one shared schedule"),("Debt peonage","Workers bound by endless debt")],
 "Four ways of organizing work, easy to mix up."),
Q("rural","Which product dominated cottage industry?",
 "Textiles","Iron tools","Pottery","Furniture",
 "Textiles dominated."),
# guilds
Q("guildsT","What was the core privilege of a guild?",
 "A monopoly over its trade in a town","A monopoly on colonial trade","The right to collect royal taxes on its trade","Ownership of the village commons",
 "Guilds controlled who could work in their trade."),
Q("guildsT","Why did Colbert revive guilds in France?",
 "For quality control and tax collection","To break the power of merchant capitalists","To compete with Dutch shipping","To spread new farming methods",
 "Paris guilds grew from 60 (1672) to 129 (1691)."),
Q("guildsT","What was the main criticism of guilds?",
 "They blocked competition and kept prices high","They let anyone open a shop without training or fees","They taxed peasants to fund wars","They forced workers to use machines",
 "Smith and others said guilds hurt competition."),
Q("guildsT","Which was a typical guild membership rule?",
 "Making a masterpiece and paying fees","Owning land in the countryside","Being sponsored by a merchant capitalist","Serving in the royal army",
 "Masters' sons also got in easily."),
Q("guildsT","Compared with the putting-out system, guilds were",
 "urban and protected by monopoly rights","rural and free of regulations","run by merchants who paid rural workers by the piece","organized around shared village fields",
 "Guilds were urban monopolies; putting-out was rural and unregulated."),
# smith
Q("smithT","According to Adam Smith, government's only duties were",
 "defense, courts and police, and certain public works","defense, courts and police, and protective tariffs","defense, courts and police, and regulating wages","defense, public works, and granting colonial trade monopolies",
 "Smith limited government to defense, justice and public works private investors won't fund."),
Q("smithT","Which best describes Adam Smith's view of workers?",
 "He welcomed higher wages and feared dull work hurt them","He wanted wages kept low to keep exports cheap","He wanted guilds to protect workers' wages","He thought workers should own the factories",
 "Smith was more complex than 'greedy capitalism'."),
Q("smithT","Smith's Wealth of Nations was mainly an attack on",
 "mercantilism and guild monopolies","enclosure and proletarianization in England","the slave trade and plantations","the open-field system",
 "He criticized regulations that blocked free competition."),
Q("smithT","Economic liberalism holds that",
 "free competition and self-interest improve society","the state should store gold to pay for wars","guilds protect quality better than markets","colonies should trade only with the mother country's merchants",
 "The other three are mercantilist or guild ideas."),
Q("smithT","Which pair are opposites?",
 "Economic liberalism and mercantilism","Mercantilism and the English Navigation Acts","Cottage industry and putting-out","Enclosure and proletarianization",
 "The other pairs go together."),
# merc
Q("merc","The main goal of mercantilism was to",
 "build state power via a favorable trade balance","increase consumer choice through free trade","protect peasants from enclosure","let markets set prices without regulation",
 "Gold paid for wars."),
Q("merc","The Navigation Acts were aimed mainly at which rival?",
 "The Dutch","The French","The Spanish","The Portuguese",
 "They were economic warfare against Dutch shipping."),
Q("merc","Which rule was part of the Navigation Acts?",
 "Colonists had to buy European goods through Britain","Colonists could trade freely with any European state","Only Dutch ships could carry British imports","Colonies had to pay their taxes in gold",
 "Goods moved on British ships and through Britain."),
Q("merc","Which outcome followed the Navigation Acts and the Anglo-Dutch wars?",
 "England took New Amsterdam","England took Pondicherry","England took Saint-Domingue","England took Silesia",
 "New Amsterdam became New York in 1664."),
Q("merc","Who first passed the Navigation Acts in 1651?",
 "Oliver Cromwell","Charles II","Jean-Baptiste Colbert","Robert Walpole",
 "Cromwell in 1651; extended in 1660 and 1663."),
M("merc","Match each economic idea to its champion or example:",
 [("Mercantilism","Navigation Acts"),("Economic liberalism","The Wealth of Nations"),("Guild revival","Colbert's France"),("Industrious revolution","Jan de Vries")],
 "Ideas paired with their best-known example."),
Q("merc","When was Great Britain formed, and how?",
 "1707, by the union of England and Scotland","1707, by the union of England and Ireland","1660, by the union of England and Scotland under Charles II","1763, by the union of England and Wales",
 "England and Scotland united in 1707."),
# wars
Q("wars","What did Britain gain from the War of the Spanish Succession?",
 "The asiento and one trade ship a year to Spanish colonies","Louisiana and the Spanish sugar islands","Bengal and the right to collect all of its land taxes","New Amsterdam and Dutch shipping routes",
 "Britain won control of Spain's African slave trade."),
Q("wars","What started the War of the Austrian Succession?",
 "Frederick the Great's seizure of Silesia","British attacks on French trading posts in India","A dispute over Spain's throne","France's seizure of Louisiana",
 "It began in Europe and spread to the colonies."),
Q("wars","Under the 1763 Treaty of Paris, France",
 "lost North America and India but kept its sugar islands","lost its sugar islands but kept Canada","lost India but kept Canada and Louisiana","kept India but lost its rich Caribbean sugar islands",
 "France kept Saint-Domingue, Martinique and Guadeloupe and only Pondicherry in India."),
Q("wars","Who received Louisiana in 1763?",
 "Spain","Britain","The Dutch Republic","Portugal",
 "France gave Louisiana to Spain."),
Q("wars","Which Indian possession did France keep after 1763?",
 "Pondicherry","Bengal and Bihar","Bombay","Madras",
 "France kept only Pondicherry."),
M("wars","Match each war or treaty to its key result:",
 [("War of the Spanish Succession","Britain gains the asiento"),("War of the Austrian Succession","Prussia takes Silesia"),("Seven Years' War","Britain wins on all colonial fronts"),("Treaty of Paris, 1763","Spain gets Louisiana")],
 "Three wars and the treaty that ended the last."),
Q("wars","Which French colony was NOT lost under the 1763 Treaty of Paris?",
 "Martinique","Canada","Bengal","Louisiana",
 "France kept its sugar islands; Canada and Bengal went to Britain and Louisiana to Spain."),
# slave
Q("slave","What most drove the growth of the Atlantic slave trade?",
 "Plantation agriculture","Gold mining in Africa","Guild demand for cheap urban labor","Cottage industry",
 "Plantations demanded huge labor forces."),
Q("slave","Roughly how many Africans were forced across the Atlantic?",
 "More than 12 million","About 1 million","About 500,000","More than 50 million",
 "More than 12 million; 500,000 was Saint-Domingue's slave population in 1789."),
Q("slave","Why does the textbook call the 'triangle trade' model an oversimplification?",
 "Much trade also ran directly between colonies","Slaves were not usually sent on to the Americas","Europe exported nothing to Africa","Sugar went to Africa, not Europe",
 "The triangle shows main flows but ignores inter-colonial trade."),
Q("slave","Which statement about British abolition is accurate?",
 "It banned the trade in 1807; slavery lasted longer","Parliament banned slavery and the slave trade together in 1807","Parliament banned the slave trade in 1763 after the Seven Years' War","Abolition was led by planters in Saint-Domingue",
 "The trade ended in 1807; slavery itself continued."),
Q("slave","Olaudah Equiano is best known as",
 "a former slave who campaigned against slavery","a Portuguese slave trader","a Dutch planter in Batavia","an East India Company officer who later opposed Clive",
 "Abolition became Britain's first mass public-opinion movement."),
Q("slave","What paradox does the textbook point out about slavery in this era?",
 "Slavery expanded during the Enlightenment","Slavery ended during the Enlightenment","Abolition began in Spain before Britain","Africa as a whole grew richer from the slave trade overall",
 "The age of reason also saw slavery's peak."),
Q("slave","Which colony was the world's top sugar and coffee producer by 1789?",
 "Saint-Domingue","Martinique","Guadeloupe and its islands","Louisiana",
 "Saint-Domingue (Haiti) had about 500,000 slaves."),
Q("slave","How did the slave trade affect African societies overall?",
 "A few rulers gained, but raiding wars made harm outweigh gains","Most African states grew stronger and more stable","It had little effect because few Africans were taken","It ended warfare by giving rulers new wealth",
 "Gains for a few, wider harm overall."),
# colonies
Q("colonies","Debt peonage in Spanish America worked by",
 "keeping workers bound by advances they could not repay","renting land to tenants on short leases","paying rural workers by the piece for textiles they made at home","shipping workers from Africa in bondage",
 "Workers were kept in permanent debt, like serfdom."),
Q("colonies","How did British colonial settlement differ from Spanish?",
 "Families migrated; laws banned racial intermarriage","Single men migrated and married local women","Settlers relied on debt peonage for labor","Settlers were mostly convicts from the start",
 "British colonies had family migration and intermarriage bans."),
Q("colonies","What did Robert Clive's victory at Plassey (1757) achieve?",
 "Control of Bengal for the East India Company","Control of Pondicherry for the French","The right to collect Bengal's taxes for the Dutch company","The conquest of the Mughal capital",
 "Plassey won Bengal; diwani followed in 1765."),
Q("colonies","What was the diwani granted in 1765?",
 "The right to collect taxes and run Bengal","The right to ship one cargo to Spanish colonies","A monopoly on the African slave trade","A license to settle convicts in Australia",
 "Diwani = taxes and civil administration in Bengal."),
Q("colonies","What allowed the British East India Company to expand in India?",
 "The decline of Mughal power","A Dutch alliance against France","The Mughal emperor's invitation in 1600","The Navigation Acts",
 "The Company intervened as the Mughals weakened."),
M("colonies","Match each term to the place it belongs to:",
 [("Debt peonage","Spanish America"),("Diwani","Bengal"),("Asiento","Spain's African slave trade"),("New Amsterdam","Taken from the Dutch")],
 "Colonial terms are easy to scramble."),
Q("colonies","How did Enlightenment ideas affect colonists?",
 "They encouraged colonists to want more autonomy","They convinced most colonists to accept mercantilism and trade rules","They ended racial hierarchies in the colonies","They led colonists to restore guilds",
 "Colonists began to criticize the mother country."),
]

CH = dict(id=17, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
