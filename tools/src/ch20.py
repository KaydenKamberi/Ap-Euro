from lib import *
TITLE = "The Revolution in Energy and Industry"
INTRO = "Around 1780 Britain started doing something no society had ever done: producing more and more stuff, year after year, with machines and new energy. The [[indrev|Industrial Revolution]] changed how people worked, where they lived, and how they fought over money and power."
SECTIONS = [
S("What was the Industrial Revolution?","factory","""
The [[indrev|Industrial Revolution]] was the shift from hand tools and animal/human power to machines and new energy (coal and steam). Its most remarkable feature: it began **sustained, continuous economic growth** that has lasted to today. Britain went first (about 1780 to 1850), with no models to copy, so it pioneered not just technology but also new social relations and city life. Wages only rose modestly until the mid-1800s.
"""),
S("Why Britain went first","coin","""
Britain had a mix of advantages:
- **Agricultural improvement** and enclosure produced more food. Enclosure also left many landless poor who worked as laborers or in cottage industry, a ready workforce.
- **Rapid population growth.**
- **Rich natural resources** (coal and iron) and good infrastructure: no part of England was more than fifty miles from navigable water, which made shipping cheap.
- **The expanding Atlantic economy** and trade with India and China created markets and capital.
- A relatively **advanced economy** with skilled workers, precision parts and capital (Watt needed these).
"""),
S("Cotton: new machines, new factories","factory","""
Cotton textiles led the way. Cotton cloth sold well, including in West Africa, where Europeans traded it for slaves. Spinning thread was the bottleneck, so inventors fixed it:
- The [[jenny|spinning jenny]] (James Hargreaves): simple, cheap, hand-powered, so it fit in cottages.
- The [[waterframe|water frame]] (Richard Arkwright): powered by water, so it needed big specialized **mills** next to rivers. This created the factory.
- The mule (Samuel Crompton, about 1790): a hybrid that spun fine, strong thread in large quantities.

Cottage workers hated the noisy, dangerous factories (large brick factories resembled poorhouses), so early mill owners turned to **pauper children** from parishes as workers. Parliament banned pauper apprentices in 1802.
"""),
S("Steam power","fire","""
Coal had long heated homes in London and industry. But flooded mines needed pumps. Thomas Savery (1698) and Thomas Newcomen (1705) built the first primitive [[steam|steam engines]], which wasted lots of energy. In 1763 the Scot **James Watt** studied the engine and saw that adding a **separate condenser** cut the waste. After patenting it (1769) and teaming up in 1775 with the wealthy industrialist **Matthew Boulton** (who had business skills and capital), Watt's engine took off. It drained mines (making more coal) and eventually powered factories anywhere.

Josiah Wedgwood, the "pottery king," is an example of the new class of factory owners and savvy marketing (his "Queen's ware").
"""),
S("Iron and the railroads","cannon","""
Making iron with coke instead of charcoal, and Henry Cort's puddling furnace (1780s), set off a boom in the British iron industry. Iron and steam combined in the [[railroad|railroad]]: in 1829 George Stephenson's locomotive **Rocket** won a race on the new Liverpool and Manchester Railway, reaching about 24 mph. Railroads cut the cost and uncertainty of shipping goods over land, needed huge amounts of capital and unskilled labor, and helped create urban workers. The 1851 Great Exhibition in London was held in the [[crystal|Crystal Palace]], a giant building of glass and iron.
"""),
S("Industrialization beyond Britain","globe","""
Other countries could simply **borrow** British methods, but they had less coal, capital and skilled workers. **Belgium** (independent from the Netherlands in 1831, rich in coal and iron) industrialized first on the Continent; John Cockerill's firm in Liege built machinery, steam engines and locomotives. **France** industrialized more gradually, with no clear "revolutionary" burst. In the **German states**, entrepreneurs like Fritz Harkort relied on British mechanics, and economist Friedrich List backed a customs union, the Zollverein, to unify markets. Governments helped: they paid for railroads and used [[tariff|tariff protection]] (taxes on imports) to shield new industries. **Russia** remained a supplier of raw materials (timber, grain). By the 1870s a handful of nations had closed the gap with Britain, and the gap between the West and the rest of the world widened.
"""),
S("Work in the factory: child labor and the Factory Acts","skull","""
Factory discipline was harsh: workers had to keep up with the machine's relentless tempo, were fined and beaten, and worked long hours. **Children** were common workers, in factories and in mines (sorting coal, working ventilation doors). Poor families depended on children's wages, and parents often helped. Reformers like Robert Owen testified for limits. The [[factoryacts|Factory Acts]] (starting 1833) limited children's work and were a major victory; after 1833 the number of children in industry fell quickly. The [[mines|Mines Act of 1842]] banned underground work for all women and girls and for boys under ten.
"""),
S("Women, home and the 'separate spheres'","heart","""
A new pattern of [[spheres|separate spheres]] emerged: the husband as breadwinner outside the home, the wife as mother and homemaker. Married working-class women were far less likely to work full-time for wages after their first child (factory discipline clashed with child care), though many did putting-out work at home or took in boarders. Young single women and poor women kept working. As children and married women withdrew from paid work, household earnings stayed about the same.
"""),
S("New classes: owners and workers","hat","""
Industrialization created new social groups. **Factory owners** worked in a very competitive system, and many came from well-established families with contacts. **Workers** developed [[classc|class-consciousness]]: solidarity from shared conditions in workshops and factories. Friedrich Engels charged capitalism with exploitation and growing worker poverty, which Marx later built on.

Worker responses:
- The [[luddites|Luddites]]: handicraft workers who smashed machines in northern England starting in 1811.
- Unions: Parliament's [[combination|Combination Acts]] of 1799 outlawed unions and strikes; they were repealed in 1824. Robert Owen helped organize the Grand National Consolidated Trades Union (1834), which collapsed.
- The **Chartist** movement, which demanded the vote for all men, and campaigns for the ten-hour day and cheaper bread.
"""),
S("Gloomy economists: Malthus and Ricardo","scroll","""
Thomas Malthus (Essay on the Principle of Population, 1798) argued population grows faster than food. David Ricardo's [[ironlaw|iron law of wages]] said that because of population pressure, wages would always sink to bare subsistence. They were proved wrong in the long run because industrialization boosted productivity beyond what they imagined.
"""),
S("Great Exhibition timeline (extra)","scroll","""
- 1698/1705: Savery and Newcomen steam engines
- 1769: Watt's engine patented; 1775 Boulton partnership
- 1799: Combination Acts; repealed 1824
- 1811: Luddites
- 1829: Rocket
- 1833: Factory Act; 1842 Mines Act; 1847 Ten Hours Act
- 1851: Great Exhibition at the Crystal Palace
""", extra=True),
]
TERMS = [
T("indrev","Industrial Revolution","The shift to machine production and new energy, starting in Britain about 1780.","Inventors, entrepreneurs, workers.","British advantages in resources, capital and markets.","Sustained economic growth; new classes and cities.","Core chapter concept.","factory",True),
T("jenny","Spinning jenny","Hand-powered multi-spindle spinning machine invented by Hargreaves.","James Hargreaves.","To speed up thread production.","Used in cottages, a step toward factories.","Key term.","factory",True),
T("waterframe","Water frame","Spinning machine invented by Richard Arkwright powered by water.","Arkwright.","Needed large specialized mills by rivers.","Created the first big factories.","Key term.","factory",True),
T("steam","Steam engine","Machine converting heat into power, improved by James Watt.","Savery, Newcomen, Watt, Boulton.","Mines needed pumps.","Powered mines, factories and later railroads.","Key term.","fire",True),
T("railroad","Railroad / the Rocket","Steam-powered rails, symbolized by Stephenson's Rocket (1829).","George Stephenson.","Cheaper, faster freight.","Boosted industry, created demand for labor and capital.","Key term (Rocket).","cannon",True),
T("crystal","Crystal Palace","Glass-and-iron building for the 1851 Great Exhibition in London.","Britain.","Showcased industrial achievements.","Symbol of British industrial power.","Key term.","castle",False),
T("tariff","Tariff protection","Government taxes on imports to protect new industries.","Governments of Belgium, France, German states.","Britain was far ahead.","Helped continental industries grow.","Key term.","coin",True),
T("factoryacts","Factory Acts","British laws limiting child labor in factories (from 1833).","Parliament and reformers.","Public concern over exploited children.","Number of working children fell quickly.","Key term.","scroll",True),
T("mines","Mines Act of 1842","Law banning underground work for women, girls and boys under ten.","Parliament.","Shocking reports on child and women miners.","Some women protested losing higher wages.","Key term.","skull",True),
T("spheres","Separate spheres","The idea that men work outside the home and women manage the home.","Middle and working classes.","Factory discipline conflicted with child care.","Fewer married women in paid work.","Key term.","heart",True),
T("classc","Class-consciousness","Workers' awareness of shared interests as a class.","Workers.","Shared conditions in workshops and factories.","Fueled unions and political movements.","Key term.","hat",True),
T("luddites","Luddites","Handicraft workers who smashed machines (from 1811).","Northern English workers.","They believed machines put them out of work.","Failed to stop industrialization.","Key term.","swords",True),
T("combination","Combination Acts","British laws (1799) that outlawed unions and strikes.","Parliament.","To favor capitalist owners.","Repealed in 1824.","Key term.","scroll",True),
T("ironlaw","Iron law of wages","Ricardo's idea that wages sink to subsistence level.","David Ricardo.","Population pressure.","Proved wrong in the long run.","Key term.","coin",True),
]
FT_ = [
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
Q("why","What was most remarkable about the Industrial Revolution?","It started sustained, continuous economic growth","It lasted only a few years","It ended poverty at once","It began in Asia","Growth has continued to the present."),
Q("why","Which factor helped Britain industrialize first?","Rich coal and iron resources and good water transport","Lack of capital","A weak navy","Absolute monarchy","No part of England was more than fifty miles from navigable water."),
Q("why","How did enclosure help industrialization?","It left landless poor who became laborers and workers","It banned cottage industry","It ended trade","It gave land to workers","Landless poor provided cheap labor."),
Q("why","How did the Atlantic economy help Britain's industrialization?","It supplied markets and capital","It supplied coal","It banned imports","It ended colonies","Trade with India and China also helped."),
Q("cot","Which invention was a simple, cheap hand-powered spinning machine?","The spinning jenny","The water frame","The steam engine","The Rocket","Hargreaves invented it."),
Q("cot","Why did the water frame lead to factories?","It needed large mills to use river currents","It was small","It used steam","It was hand-powered","Arkwright's machine required big specialized mills."),
Q("cot","Who invented the water frame?","Richard Arkwright","James Hargreaves","Samuel Crompton","James Watt","He was a barber turned manufacturer."),
Q("cot","Why did early mill owners hire pauper children?","Adult cottage workers refused to work in factories","Children were stronger","Children were paid more","Laws required it","Parishes saved money and owners had control."),
M("cot","Match each inventor with his invention:",[("James Hargreaves","Spinning jenny"),("Richard Arkwright","Water frame"),("Samuel Crompton","Hybrid spinning machine (mule)"),("James Watt","Separate condenser for steam engine")],"These inventions transformed textiles and power."),
Q("stm","What did James Watt add to the steam engine?","A separate condenser to reduce wasted energy","A rocket","A wheel","A boiler","This made the engine far more efficient."),
Q("stm","Who partnered with Watt, providing capital and sales skills?","Matthew Boulton","Josiah Wedgwood","George Stephenson","Henry Cort","The partnership began in 1775."),
Q("stm","Why did steam engines first spread in mines?","They pumped water out of flooded mines","They heated houses","They powered trains first","They ran looms","Pumping allowed more coal to be mined."),
Q("stm","Which two men built the first primitive steam engines?","Thomas Savery and Thomas Newcomen","Watt and Boulton","Hargreaves and Arkwright","Stephenson and Cort","Savery in 1698, Newcomen in 1705."),
Q("rail","What was the Rocket?","A locomotive designed by George Stephenson","A rocket ship","A textile machine","A canal boat","It won a race in 1829 on the Liverpool and Manchester Railway."),
Q("rail","What was a major economic effect of railroads?","They cut the cost and uncertainty of shipping freight over land","They stopped coal use","They ended factories","They reduced capital needs","They also needed vast amounts of capital and labor."),
Q("rail","What was the Crystal Palace?","A giant glass-and-iron building for the 1851 Great Exhibition","A royal palace","A factory","A railroad station","It symbolized industrial power."),
Q("beyond","Which country first industrialized on the Continent?","Belgium","Russia","Spain","Italy","It was rich in coal and iron and independent from 1831."),
Q("beyond","What was the Zollverein?","A customs union of German states","A trade union","A bank","A railroad","Friedrich List supported it."),
Q("beyond","What is tariff protection?","Government taxes on imports to protect new industries","Free trade","Unions","Government spending","Continental governments used it."),
Q("beyond","What role did Russia play in the industrial economy?","Provider of raw materials like timber and grain","Industrial leader","Textile leader","Iron producer","It lagged behind."),
Q("beyond","How did France industrialize?","Gradually, with no clear revolutionary burst","Rapidly","Not at all","Before Britain","Historians detect no acceleration that can be called revolutionary."),
Q("fac","What did the Factory Acts do?","Limited child labor in factories","Banned factories","Raised wages","Legalized strikes","After 1833 the number of children in industry fell quickly."),
Q("fac","What did the Mines Act of 1842 ban?","Underground work for all women and girls and for boys under ten","All mining","Steam engines","Strikes","Some women protested since mining paid well."),
Q("fac","What was factory work like?","Relentless machine tempo, strict discipline and long hours","Flexible","Safe","Well paid","Children were often beaten."),
Q("fac","Who testified before Parliament in 1816 about child labor?","Robert Owen","Marx","Engels","Ricardo","He was a Scottish manufacturer."),
Q("sph","What does 'separate spheres' mean?","Men work outside the home and women manage the home","Men and women work together","Women work in factories","Children rule","A new pattern for industrial families."),
Q("sph","Why did married women often leave factory work?","Factory discipline conflicted with child care","Laws banned it","Pay was high","They were rich","They often did home work instead."),
Q("cls","Who were the Luddites?","Handicraft workers who smashed machines","Factory owners","Reformers","Chartists","They believed machines put them out of work."),
Q("cls","What did the Combination Acts of 1799 do?","Outlawed unions and strikes","Created unions","Banned machines","Limited hours","They were repealed in 1824."),
Q("cls","What did the Chartists demand?","The vote for all men","Free trade","Child labor limits","Machine bans","A movement for political democracy."),
Q("cls","What is class-consciousness?","Workers' awareness of shared interests as a class","Wealth","A school class","A prize","It developed in workshops and factories."),
M("cls","Match each movement or law with its goal:",[("Luddites","Smash machines"),("Combination Acts","Ban unions"),("Chartists","Vote for all men"),("Grand National Consolidated Trades Union","Early national union (1834)")],"Workers and the state clashed over power."),
Q("eco","What did Ricardo's iron law of wages say?","Wages tend to sink to subsistence level","Wages always rise","Wages equal profits","Wages are fixed by law","Population pressure was the cause."),
Q("eco","What did Malthus argue in 1798?","Population grows faster than food supply","Population shrinks","Food is unlimited","Machines are bad","He wrote Essay on the Principle of Population."),
Q("","What did Watt's partner Matthew Boulton provide?","Capital and salesmanship","Iron","Labor","Land","The relatively advanced British economy proved essential."),
Q("","Which potter exemplified the new factory owners?","Josiah Wedgwood","Watt","Arkwright","Boulton","He marketed 'Queen's ware'."),
Q("","Which man developed the puddling furnace?","Henry Cort","Watt","Stephenson","Newcomen","It refined pig iron with coke."),
Q("","In what year was the Rocket's race?","1829","1769","1851","1799","It reached 24 mph."),
Q("","Which Belgian entrepreneur built a big industrial firm in Liege?","John Cockerill","Fritz Harkort","Friedrich List","Watt","His firm built steam engines and locomotives."),
Q("","Which German economist backed a customs union?","Friedrich List","Fritz Harkort","Marx","Ricardo","The Zollverein was the result."),
Q("","What did Parliament do in 1802 about pauper apprentices?","Forbade their use","Encouraged them","Taxed them","Ignored them","Their use was in decline."),
Q("","What did Friedrich Engels charge?","Capitalist exploitation and increasing worker poverty","Free trade","Child labor","Capitalism's success","Marx later built on this."),
Q("","What was one effect of railroad construction on labor?","A strong demand for unskilled labor and growth of urban workers","Fewer workers","Higher wages for all","Fewer factories","Railroads required huge amounts of labor."),
Q("","Which industry led early industrialization in Britain?","Cotton textiles","Shipbuilding","Pottery","Glass","Technological innovation created a new production system."),
Q("","Why did cottage workers dislike factories?","Noisy, dangerous, strict, with air full of cotton fibers","They paid too much","They were too clean","They were too close","They resembled poorhouses."),
Q("","What was one effect of cotton trade in West Africa?","Cotton cloth was traded for slaves","Cotton ended slavery","Cotton was banned","Africans made cotton","English traders exchanged cotton for slaves."),
Q("","What helped Watt succeed with his engine?","Skilled workers, precision parts and capital in Britain","Free land","Royal funding only","Foreign engineers","The advanced British economy was essential."),
Q("","What happened to wages in Britain until the mid-nineteenth century?","Wage increases were modest","They doubled","They fell to zero","They were fixed","Household earnings stayed roughly the same."),
Q("","What was one result of the Great Exhibition?","It showed the world Britain's industrial power","It ended wars","It banned machines","It created unions","It was held in the Crystal Palace."),
Q("","How did the gap between the West and rest of world change?","It widened","It narrowed","It disappeared","It reversed","Industrialization gave Western countries an advantage."),
]
QUESTIONS += [
Q("sph","Which statement about women's work in industrial Britain is accurate?","Young single women and poor women continued to work, while married women limited paid work when possible","All women worked in factories","No women worked","Only married women worked","This fits the separate-spheres pattern."),
Q("eco","Why were Malthus and Ricardo proved wrong in the long run?","Industrialization improved productivity beyond what they imagined","Population shrank","Wages were fixed","Unions won","Their pessimism did not account for productivity gains."),
M("sph","Match each person or group with their role in the new industrial family:",[("Husband","Breadwinner outside the home"),("Wife","Mother and homemaker"),("Young single women","Often continued to work for wages"),("Pauper children","Early cotton mill workers")],"Industrialization reshaped households."),
]
CH = dict(id=20, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FT_, questions=QUESTIONS)
