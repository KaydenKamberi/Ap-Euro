from lib import *

TITLE = "The Revolution in Energy and Industry (1780-1850)"
INTRO = "The Industrial Revolution swapped hand tools and muscle for machines, coal and steam. It started in Britain and began the sustained economic growth we still live with, along with new classes, new kinds of work and new conflicts."

SECTIONS = [
S("Why Britain industrialized first", "coin", """
- The [[indrev|Industrial Revolution]] (Britain, about 1780-1850): machines plus coal and steam. Its key feature: **sustained, continuous growth**. Wages rose only modestly until the mid-1800s.
- **Farming improvements and enclosure:** more food, plus landless poor ready to work.
- **Rapid population growth.**
- **Coal and iron**, and cheap transport: nowhere in England was more than **50 miles from navigable water**.
- **Atlantic economy** and trade with India and China: markets and capital.
- An **advanced economy**: skilled workers, precision parts, capital.
"""),
S("Cotton: new machines, new factories", "factory", """
- Cotton cloth sold well at home and abroad (even traded for slaves in West Africa). **Spinning** thread was the bottleneck, so inventors attacked it first.
- [[jenny|Spinning jenny]] (**Hargreaves**): cheap, **hand-powered**, fit in **cottages**.
- [[waterframe|Water frame]] (**Arkwright**): **water-powered**, needed big **mills by rivers**: the first factories.
- **Mule** (**Crompton**, about 1790): a hybrid spinning fine, strong thread in large amounts.
- Big brick mills looked like poorhouses, so cottage workers avoided them and owners used **pauper children** sent by parishes; Parliament banned pauper apprentices in **1802**.
"""),
S("The steam engine", "fire", """
- Flooded **coal mines** needed pumps. **Savery** (1698) and **Newcomen** (1705) built early, wasteful [[steam|steam engines]].
- **James Watt** (Scot) added a **separate condenser** to cut waste.
- Patented it (1769), then partnered with industrialist **Matthew Boulton** (capital and business skill) in 1775.
- Steam drained mines (so more coal could be dug), then powered factories **anywhere**, not just beside rivers.
- **Josiah Wedgwood**: the "pottery king," a model of new factory owners and clever marketing.
"""),
S("Iron and the railroads", "cannon", """
- Iron made with **coke** instead of charcoal, plus **Cort's puddling furnace**: an iron boom.
- [[railroad|Railroads]]: **Stephenson's Rocket** won the 1829 race on the Liverpool and Manchester line (about 24 mph).
- Cut the **cost and uncertainty** of land shipping; needed huge capital and armies of unskilled labor, helping create an urban working class.
- The 1851 Great Exhibition in the [[crystal|Crystal Palace]], a glass-and-iron hall, showed off Britain's lead.
"""),
S("Industrialization beyond Britain", "globe", """
- Others could **borrow** British methods but had less coal, capital and skilled labor.
- **Belgium** went first on the Continent: rich in coal and iron; **Cockerill**'s firm at Liege built machines, steam engines and locomotives.
- **France**: gradual, no sudden burst.
- **German states**: **Harkort** used British mechanics; **Friedrich List** backed the **Zollverein** customs union.
- Governments built railroads and used [[tariff|tariff protection]] to shield new industries.
- **Russia** stayed a supplier of raw materials (timber, grain). By the 1870s a few nations had closed the gap with Britain. The gap between the West and the rest widened.
"""),
S("Work in the factory: child labor and the Factory Acts", "skull", """
- Harsh **discipline**: workers had to keep the machine's relentless pace, and owners used fines, beatings and long hours to enforce it.
- **Children** worked in mills and mines; poor families needed their wages, and parents often brought them.
- Children also worked in **mines**, sorting coal and opening ventilation doors. Reformers like **Robert Owen** testified for limits.
- [[factoryacts|Factory Act of 1833]]: limited **children's** factory work; child labor fell fast.
- [[mines|Mines Act of 1842]]: **no underground work** for women, girls, or boys **under ten**.
"""),
S("Women and separate spheres", "heart", """
- [[spheres|Separate spheres]]: husband as **breadwinner** outside; wife as mother and homemaker.
- Married working women usually left full-time wage work **after the first child**: factory discipline clashed with child care.
- Many still earned at home (putting-out, taking in boarders). **Young single women** kept working.
- Household earnings stayed **about the same** as children and wives withdrew, because men's wages made up the difference.
"""),
S("New classes, Luddites and unions", "hat", """
- **Factory owners**: a fiercely competitive world where many failed; most successful owners came from established families with money and contacts.
- Workers built [[classc|class-consciousness]] from shared conditions. **Engels** charged capitalism with exploitation; Marx built on him.
- [[luddites|Luddites]] (from 1811): **handicraft workers** in northern England who **smashed machines** they blamed for taking their jobs.
- [[combination|Combination Acts]] (1799) **outlawed unions and strikes**; repealed **1824**.
- **Owen**'s Grand National Consolidated Trades Union (1834) collapsed.
- **Chartists** demanded the **vote for all men**; others campaigned for the ten-hour day and cheaper bread.
"""),
S("Gloomy economists: Malthus and Ricardo", "scroll", """
- **Thomas Malthus** (1798): **population grows faster than food**, so misery checks numbers.
- **David Ricardo**: the [[ironlaw|iron law of wages]]: population pressure keeps **wages at subsistence**.
- Contrast **Adam Smith** (Ch. 17), the optimist: free markets and self-interest **raise** living standards; he welcomed rising wages.
- Malthus and Ricardo were **wrong in the long run**: industry raised productivity far beyond what they imagined.
"""),
]

TERMS = [
T("indrev","Industrial Revolution","Shift to machines, coal and steam.","Inventors, entrepreneurs, workers.","Britain's resources, capital, markets, workforce.","Sustained economic growth; new classes.","Britain first, about 1780-1850.","factory",True),
T("jenny","Spinning jenny","Cheap hand-powered spinning machine.","James Hargreaves.","Spinning was a bottleneck.","Used in cottages.","Hand power, home use.","factory",True),
T("waterframe","Water frame","Water-powered spinning machine.","Richard Arkwright.","Needed big mills by rivers.","Created the first factories.","Water power, factory use.","factory",True),
T("steam","Steam engine","Engine turning heat into power.","Savery, Newcomen, Watt, Boulton.","Mines needed pumps.","Watt's separate condenser made it efficient; powered factories anywhere.","Watt = condenser; Boulton = capital.","fire",True),
T("railroad","Railroads and the Rocket","Steam on iron rails.","George Stephenson.","Cheaper, surer land transport.","Rocket won the 1829 race; boom in capital and jobs.","Stephenson, not Watt.","cannon",True),
T("crystal","Crystal Palace","Glass-and-iron hall of the 1851 Great Exhibition.","Britain.","Show off industry.","Symbol of British power.","London, 1851.","castle",True),
T("tariff","Tariff protection","Import taxes to protect new industries.","Continental governments.","Britain was far ahead.","Helped Belgium, France, German states.","Opposite of Smith's free trade.","coin",True),
T("factoryacts","Factory Act of 1833","Limits on children's factory work.","Parliament, reformers.","Concern over exploited children.","Child labor fell quickly.","Children in factories; the Mines Act covered mines.","scroll",True),
T("mines","Mines Act of 1842","Banned underground work for women, girls, boys under ten.","Parliament.","Reports on women and child miners.","Some women protested losing wages.","Mines, not factories.","skull",True),
T("spheres","Separate spheres","Men earn outside; women run the home.","Working and middle classes.","Factory discipline clashed with child care.","Fewer married women in full-time wage work.","Single women still worked.","heart",True),
T("classc","Class-consciousness","Workers' sense of shared class interests.","Workers; Engels described them.","Shared factory conditions.","Fed unions and Chartism.","Solidarity, not machine-breaking.","hat",True),
T("luddites","Luddites","Machine-breakers from 1811.","Northern English handicraft workers.","Machines threatened their jobs.","Failed.","Craft workers, not factory hands.","swords",True),
T("combination","Combination Acts (1799)","Laws banning unions and strikes.","Parliament.","Favored owners.","Repealed 1824.","Banned, then legal again in 1824.","scroll",True),
T("ironlaw","Iron law of wages","Ricardo: wages sink to subsistence.","David Ricardo.","Population pressure.","Wrong in the long run.","Ricardo = wages; Malthus = population vs food.","coin",True),
]

FINAL_TOPICS = [
FT("why","Why Britain industrialized first","indrev"),
FT("cot","Cotton and the new textile machines","waterframe"),
FT("stm","The steam engine","steam"),
FT("rail","Railroads","railroad"),
FT("beyond","Industrialization beyond Britain","tariff"),
FT("fac","Factory work, child labor and the Factory Acts","factoryacts"),
FT("sph","Women and separate spheres","spheres"),
FT("cls","New classes, Luddites and unions","luddites"),
FT("eco","Malthus and Ricardo","ironlaw"),
]

QUESTIONS = [
# why
Q("why","What was the most remarkable feature of the Industrial Revolution?",
 "It began sustained, continuous economic growth","It raised workers' wages sharply right away in Britain","It ended the need for agricultural labor","It spread evenly across Europe at once",
 "Wages rose only modestly until the mid-1800s."),
Q("why","How did enclosure help Britain industrialize?",
 "It raised food output and left landless poor ready to work","It gave peasants land to start small factories","It moved workers from towns back to the farms","It created a large class of independent small farmers who owned land",
 "More food and a ready workforce."),
Q("why","Why was transport cheap in England?",
 "No place was more than 50 miles from navigable water","The state built a national railroad network in the 1700s","Canals were built by French engineers","Coal was found only along the coasts",
 "Cheap water shipping."),
Q("why","Which advantage came from Britain's Atlantic trade?",
 "Markets and capital for new industries","A large supply of free factory labor from the colonies","Protection from foreign competition","New coal deposits overseas",
 "Trade with the Atlantic, India and China."),
Q("why","Which set lists British advantages?",
 "Farm improvements, population growth, coal and iron, markets","Farm improvements, guild protections, tariffs, slavery at home","State-owned factories, coal, and a large peasant class","A strong guild system, tariffs and cheap foreign coal",
 "Guilds and state factories were not British advantages."),
# cotton
Q("cot","What was the key difference between the spinning jenny and the water frame?",
 "Jenny: hand power in cottages; frame: water power in mills","The jenny needed river mills; the frame was hand-powered for cottages","The jenny wove cloth; the frame spun thread","The jenny used steam; the frame used water",
 "The water frame created the factory."),
Q("cot","Who invented the water frame?",
 "Richard Arkwright","James Hargreaves of the jenny","Samuel Crompton","James Watt",
 "Hargreaves = jenny; Crompton = mule."),
Q("cot","Why did early mill owners use pauper children?",
 "Cottage workers avoided the harsh factories","Parliament required them to train orphans","Children were better at running steam engines","Adult workers were banned from mills",
 "Pauper apprentices were banned in 1802."),
Q("cot","What was the mule?",
 "Crompton's hybrid machine for fine, strong thread","Hargreaves's hand-powered spinner used in cottages","Arkwright's water-powered loom","Stephenson's early locomotive",
 "About 1790."),
M("cot","Match each inventor to the invention:",
 [("Hargreaves","Spinning jenny"),("Arkwright","Water frame"),("Crompton","Mule"),("Watt","Separate condenser")],
 "Textile inventors are easy to scramble."),
# steam
Q("stm","What was James Watt's key improvement to the steam engine?",
 "A separate condenser that cut wasted energy","The first engine able to pump water out of coal mines","A locomotive that ran on iron rails","Coke-fired furnaces for making iron",
 "Savery and Newcomen built the first pumps; Stephenson the locomotive."),
Q("stm","What did Matthew Boulton contribute to Watt's success?",
 "Capital and business skill","The idea of the separate condenser","Skilled mechanics from France","A patent on the water frame",
 "They teamed up in 1775."),
Q("stm","Why were steam engines first built?",
 "To pump water out of flooded mines","To power the new cotton mills built beside rivers","To run locomotives","To heat London homes",
 "Savery and Newcomen built early engines for mines."),
Q("stm","Why did steam power change where factories could be built?",
 "Factories no longer had to sit beside rivers","Factories had to move next to the coal ports on the coast","Factories moved back into cottages","Factories needed to be near iron mines",
 "Water frames needed rivers; steam didn't."),
Q("stm","Josiah Wedgwood is an example of",
 "a new factory owner with clever marketing","an inventor of new cotton-spinning machines","a reformer against child labor","a Luddite leader",
 "The 'pottery king.'"),
# rail
Q("rail","What was the Rocket?",
 "Stephenson's locomotive that won the 1829 race","Watt's improved pumping engine","Arkwright's first water-powered mill","The glass-and-iron hall of the 1851 Great Exhibition",
 "On the Liverpool and Manchester Railway."),
Q("rail","What was the main economic effect of railroads?",
 "They cut the cost and uncertainty of shipping over land","They ended Britain's need for both coal and iron imports from abroad","They replaced all canals within a decade","They reduced demand for unskilled labor",
 "They needed huge capital and unskilled labor."),
Q("rail","What made Britain's iron boom possible?",
 "Coke instead of charcoal, and Cort's puddling furnace","Charcoal from newly planted forests, and Watt's separate condenser","Imported Swedish iron and tariff protection","Steam looms and Crompton's mule",
 "Iron then combined with steam in railroads."),
Q("rail","What was the Crystal Palace?",
 "A glass-and-iron hall for the 1851 Great Exhibition","The first steam-powered cotton mill","Watt and Boulton's factory","A royal palace in London funded by railroad profits",
 "It showed off British industry."),
# beyond
Q("beyond","Which country industrialized first on the Continent?",
 "Belgium","France","Prussia","Russia under the tsars",
 "Rich in coal and iron; Cockerill's firm at Liege."),
Q("beyond","How did continental governments help industry?",
 "Building railroads and using tariff protection","Lowering tariffs to copy Britain's free-trade policies","Banning British machines and mechanics","Outlawing banks that lent to industry",
 "Tariffs shielded new industries from Britain."),
Q("beyond","What did Friedrich List support?",
 "A German customs union, the Zollverein","Free trade with Britain","State ownership of all factories","Machine-breaking to save craft jobs in the German states",
 "List wanted unified German markets."),
Q("beyond","How did French industrialization differ from Britain's?",
 "It was gradual, with no sudden burst","It came earlier and faster","It relied mostly on child labor","It was blocked by tariffs on machines",
 "France grew steadily."),
Q("beyond","What role did Russia play in the early industrial economy?",
 "Supplier of raw materials like timber and grain","Leader in building steam engines and railroads for export","Home of the Zollverein customs union","Main buyer of British cotton cloth",
 "Russia lagged behind."),
M("beyond","Match each place to its industrial role:",
 [("Belgium","First on the Continent"),("France","Gradual growth"),("German states","Zollverein customs union"),("Russia","Raw materials supplier")],
 "Different paths to industry."),
# factory
Q("fac","What did the Factory Act of 1833 do?",
 "Limited children's work in factories","Banned underground work for women","Legalized trade unions","Set a ten-hour day for all adult workers",
 "Mines Act = underground; Combination Acts repeal = unions."),
Q("fac","What did the Mines Act of 1842 do?",
 "Banned underground work for women, girls and boys under ten","Banned all children under fourteen from working in any factory","Limited all miners to ten hours","Outlawed coal mining unions",
 "It covered mines, not factories."),
Q("fac","Why did many poor families send children to work?",
 "They depended on children's wages","The law required child apprenticeships","Factory owners paid children more than adults","Schools were closed by the Factory Acts",
 "Parents often helped bring children to the mills."),
Q("fac","Which reformer testified for limits on child labor?",
 "Robert Owen","David Ricardo","Thomas Malthus","Friedrich List",
 "Owen also helped found a national union."),
Q("fac","What made factory work so hard for workers?",
 "The machine's relentless pace and strict discipline","The lack of any fixed working hours","Pay that was much lower than in the old cottage industry","Rules forcing workers to live in the mill",
 "Fines and beatings enforced discipline."),
M("fac","Match each law to what it did:",
 [("Combination Acts (1799)","Outlawed unions and strikes"),("Factory Act (1833)","Limited children's factory work"),("Mines Act (1842)","Barred women from underground work"),("1802 law","Banned pauper apprentices")],
 "Know which law covered what."),
# spheres
Q("sph","The idea of separate spheres held that",
 "the husband earned outside the home while the wife ran it","husband and wife both earned in the factory","the wife earned factory wages while the husband ran the home","children earned wages while parents stayed home",
 "Married women's full-time wage work fell."),
Q("sph","Why did many married women leave full-time factory work?",
 "Factory discipline clashed with caring for children","The Mines Act of 1842 banned women from all factories","Husbands' wages had risen sharply","Unions excluded women from mills",
 "The Mines Act covered underground work only."),
Q("sph","Which women were most likely to keep working for wages?",
 "Young single women and poor women","Married women with young children","Middle-class wives","Women in mining families after 1842",
 "Many married women still earned at home."),
Q("sph","What happened to total household earnings as wives and children left paid work?",
 "They stayed about the same","They fell by half","They doubled","They fell to subsistence, as Ricardo predicted",
 "Men's wages made up the difference."),
# classes
Q("cls","Who were the Luddites?",
 "Handicraft workers who smashed machines","Factory workers who formed the first unions","Reformers who passed the Factory Acts","Economists who opposed machines",
 "Northern England, from 1811."),
Q("cls","What did the Combination Acts do?",
 "Outlawed unions and strikes until repealed in 1824","Legalized unions and strikes in 1799","Created Owen's national union in 1834","Limited child labor in factories",
 "Repealed in 1824."),
Q("cls","What did the Chartists demand?",
 "The vote for all men","An end to machines in textile mills","A ban on child labor in mines","Tariff protection for British goods",
 "Also the ten-hour day and cheaper bread."),
Q("cls","Class-consciousness grew mainly from",
 "workers' shared conditions in workshops and factories","the Combination Acts' official support for unions","factory owners' shared family contacts","the Great Exhibition's displays",
 "Engels described exploitation."),
Q("cls","Who charged that capitalism exploited workers, influencing Marx?",
 "Friedrich Engels","Robert Owen","David Ricardo","Matthew Boulton, Watt's partner",
 "Owen was a reformer and union organizer."),
M("cls","Match each worker response to its description:",
 [("Luddites","Smashed machines"),("Grand National union","Owen's union that collapsed"),("Chartists","Vote for all men"),("Class-consciousness","Shared sense of class interest")],
 "Different responses to industry."),
# economists
Q("eco","Which idea belongs to David Ricardo?",
 "Population pressure keeps wages at bare subsistence","Population grows faster than the food supply","Free markets and self-interest raise living standards","Government should limit itself to defense, courts and works",
 "Malthus = population vs food; Smith = free markets."),
Q("eco","Which idea belongs to Thomas Malthus?",
 "Population grows faster than food","Wages sink to subsistence by an iron law","Competition raises wages over time","Workers will overthrow the owners",
 "Ricardo = iron law; Marx = revolution."),
Q("eco","Why were Malthus and Ricardo proved wrong in the long run?",
 "Industry raised productivity far beyond their expectations","Governments set high minimum wages","Population stopped growing after 1800","Emigration to America removed most surplus workers and their families",
 "Growth outran their gloomy predictions."),
M("eco","Match each economist to his idea:",
 [("Adam Smith","Free markets raise living standards"),("Thomas Malthus","Population outgrows food"),("David Ricardo","Iron law of wages"),("Friedrich List","German customs union")],
 "Smith vs. Malthus vs. Ricardo is a classic mix-up."),
Q("eco","How did Adam Smith's view of wages differ from Ricardo's?",
 "Smith welcomed rising wages; Ricardo: wages sink to subsistence","Smith said wages sink to subsistence; Ricardo welcomed rising wages","Both said wages must stay at subsistence","Both said governments should set wages",
 "Smith was more optimistic."),
]

CH = dict(id=20, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
