from lib import *
TITLE = "Absolutism and Constitutionalism"
INTRO = "The 1600s were a century of crisis, war and revolt. Most states answered with [[absolutism|absolutism]]: kings with nearly total power, like France's Louis XIV. A few, England and the Dutch Republic, went the other way and built [[constitutionalism|constitutional states]] where power was shared."
SECTIONS = [
S("Crisis and rebuilding","fire","""
The seventeenth century was full of wars, economic trouble and rebellions. Rulers needed money and armies, so many states built bigger bureaucracies and armies. Traditionally, historians divide Europe into **absolutist** states (France, Spain, central Europe, Russia) and **constitutionalist** states (England, the Dutch Republic). Absolutism meant the monarch held sovereignty; constitutionalism put sovereignty in the hands of privileged groups such as Parliament or the estates.
"""),
S("Thirty Years' War and the Peace of Westphalia","swords","""
The Holy Roman Empire was a loose confederation of hundreds of states under an elected emperor. The Thirty Years' War (1618-1648) started as a religious fight but became a power struggle: the Spanish Habsburgs backed their Austrian cousins, while Catholic France under Cardinal Richelieu paid Protestant Sweden to weaken the Habsburgs. The [[westphalia|Peace of Westphalia]] (1648) ended it and was a turning point in European history. France emerged as the strongest power; the empire was left weak and divided.
"""),
S("France: Richelieu, Mazarin and the Fronde","crown","""
Cardinal [[richelieu|Richelieu]] became first minister in 1628 and strengthened the French state with royal **intendants** (agents of the crown), crushed Protestant political power, and fought the Habsburgs. His successor Cardinal Mazarin ruled for the child-king Louis XIV. In 1648-1653 the [[fronde|Fronde]], a series of noble rebellions and popular riots, shook France. The violence left the French wishing for peace and a strong monarch.
"""),
S("Louis XIV: the Sun King","star","""
[[louis|Louis XIV]] (r. 1643-1715) is the epitome of the absolute monarch. He built the giant palace of [[versailles|Versailles]] and made nobles live at court under his eye, so French culture dominated Europe. His controller general Jean-Baptiste Colbert was a financial genius who applied [[mercantilism15|mercantilism]]: encouraging industries (especially textiles), regulating production, creating guilds, and supporting colonies like Quebec. Louis fought huge wars that cost enormous sums. He revoked the Edict of Nantes in 1685, ending toleration of Huguenots. The War of the Spanish Succession (1701-1713) began when Louis accepted the Spanish crown for his grandson; it ended with the Peace of Utrecht, a balance-of-power settlement limiting French growth. France gave up the Spanish Netherlands to Austria and recognized the Hohenzollern rulers of Prussia.
"""),
S("Austria and Prussia","castle","""
Eastern Europe's social base was **serfdom** and a strong nobility. After the Thirty Years' War the Austrian Habsburgs were exhausted but rebuilt, relying on the nobility; Hungarian nobles rebelled repeatedly (the last under Francis Rakoczy in 1703). In Prussia, Frederick William, the "Great Elector" (r. from 1640), united his scattered provinces and in 1660 persuaded the Junkers (nobles) to accept taxation without consent to fund an army. His descendant Frederick William I, the "Soldiers' King," made all Prussian men serve as reservists (1733), building a militarized state.
"""),
S("Russia and the Ottomans","cannon","""
Ivan the Great expanded Moscow; Ivan the Terrible (r. 1533-1584) created a new service nobility whose loyalty depended on the state; Michael Romanov took the throne in 1613. [[peter|Peter the Great]] (r. 1682-1725) wanted Russia to catch up with the West, especially the Dutch and English. He reformed the army, defeated Sweden at Poltava (Great Northern War), and built a Western-style capital, **St. Petersburg**, on the Baltic. The Ottoman Empire remained a distinctive absolutist state under the sultan.
"""),
S("England: from Civil War to Glorious Revolution","scroll","""
Charles I clashed with Parliament over taxes and religion. The Commons passed the Triennial Act (1641). Civil war broke out; Parliament formed the **New Model Army** and, under **Oliver Cromwell**, won; Charles I was executed in 1649. Cromwell ruled as lord protector under the Instrument of Government (1653) with Puritan morality (closed theaters). The [[restoration|Restoration]] of 1660 brought Charles II to the throne. Chaos under Cromwell convinced the English of the value of monarchy, but with checks. In the [[glorious|Glorious Revolution]] (1688-1689) James II was replaced, with almost no bloodshed, by William and Mary, who accepted the English Bill of Rights limiting royal power. England became a constitutional monarchy.
"""),
S("The Dutch Republic","coin","""
After winning independence from Spain (recognized 1648), the Dutch rejected monarchy and set up a republic where the Estates held supreme power. Each province had a stadholder for ceremony and military defense. Amsterdam was a commercial powerhouse.
"""),
S("Hobbes and Locke","bulb","""
Thomas Hobbes (Leviathan, 1651) had a pessimistic view of human nature: left alone people would compete violently, so he argued people should surrender power to an absolute ruler. Few English people agreed. John Locke (Two Treatises of Government, 1690) argued government rests on consent and protects natural rights, an idea that legitimized the Glorious Revolution.
"""),
S("Baroque art and music","star","""
The baroque style in art and music (dramatic, emotional, grand) began in Rome and the revitalized Catholic Church but spread widely. J. S. Bach's organ music is a famous example of the baroque spirit of invention and emotion.
"""),
]
TERMS = [
T("absolutism","Absolutism","A system where the monarch holds sovereignty and nearly total power.","Louis XIV, Frederick William, Peter the Great.","Answer to crisis and war.","Large armies, bureaucracy, taxes.","Defining term.","crown",True),
T("constitutionalism","Constitutionalism","Government where power is limited by laws and shared with privileged groups.","England and the Dutch Republic.","Reaction to royal power.","Parliament and estates held power.","Contrasts with absolutism.","scroll",True),
T("westphalia","Peace of Westphalia (1648)","Treaties ending the Thirty Years' War.","Habsburgs, France, Sweden.","War exhaustion.","France became strongest; the empire weakened.","Turning point.","scroll",True),
T("richelieu","Cardinal Richelieu","French first minister (from 1628).","Louis XIII.","To strengthen the monarchy.","Used intendants, crushed Protestant power, fought Habsburgs.","Key figure.","hat",True),
T("fronde","The Fronde","Noble and popular rebellions in France (1648-1653).","Nobles and Parisians vs the regency.","Taxes and royal power under Mazarin.","Led the French to want strong monarchy.","Key event.","fire",True),
T("louis","Louis XIV","King of France (r. 1643-1715), model absolute monarch.","Louis and Colbert.","Wanted glory and power.","Versailles, wars, mercantilism, Edict of Nantes revoked.","Key figure.","crown",True),
T("versailles","Versailles","Louis XIV's huge palace that became the center of French politics.","Louis and the nobles.","To control nobles and show power.","French culture gained prestige.","Symbol of absolutism.","castle",True),
T("mercantilism15","Mercantilism (Colbert)","Policy that a nation's power depends on its supply of gold and silver.","Colbert.","To boost exports and industry.","New industries and colonies.","Colbert's policy.","coin",True),
T("peter","Peter the Great","Russian tsar (r. 1682-1725) who westernized Russia.","Peter.","To catch up with the West.","Built St. Petersburg; won at Poltava.","Key figure.","crown",True),
T("restoration","Restoration (1660)","Return of the monarchy under Charles II.","Charles II.","Chaos after Cromwell.","Monarchy with checks.","England.","crown",False),
T("glorious","Glorious Revolution","1688-89 overthrow of James II with little bloodshed.","William and Mary vs James II.","Fear of Catholic absolutism.","English Bill of Rights; constitutional monarchy.","Key event.","crown",True),
]
FT_ = [
FT("abs","Absolutism vs constitutionalism","absolutism"),
FT("west","Thirty Years' War and the Peace of Westphalia","westphalia"),
FT("rich","Richelieu and the Fronde","richelieu"),
FT("lou","Louis XIV, Versailles and Colbert","louis"),
FT("pr","Prussia and Austria","absolutism"),
FT("rus","Peter the Great","peter"),
FT("eng","The English Civil War, Restoration and Glorious Revolution","glorious"),
FT("hl","Hobbes and Locke","constitutionalism"),
]
QUESTIONS = [
Q("abs","What is absolutism?","A system where the monarch holds nearly total power","Rule by Parliament","Rule by priests","Rule by the people","Louis XIV is the classic example."),
Q("abs","Which states were constitutionalist rather than absolutist?","England and the Dutch Republic","France and Spain","Russia and Prussia","Austria and Spain","Power was shared with privileged groups."),
Q("abs","What drove the growth of absolutism?","War, crisis and the need for armies and taxes","Peace","Free trade","Weak armies","States built larger bureaucracies."),
Q("west","What did the Peace of Westphalia (1648) do?","Ended the Thirty Years' War and made France the strongest power","Started the war","Made Spain strongest","United Germany","It was a turning point."),
Q("west","Which Catholic power paid Protestant Sweden to weaken the Habsburgs?","France under Richelieu","Spain","Austria","Poland","Richelieu subsidized Gustavus Adolphus."),
Q("west","What was the Holy Roman Empire in this period?","A loose confederation of many states","A strong centralized state","A republic","An Italian state","It had an elected emperor."),
Q("rich","What did Richelieu do to strengthen the French state?","Used intendants and repressed Protestant political power","Gave nobles power","Reduced taxes","Abolished intendants","He became first minister in 1628."),
Q("rich","What was the Fronde?","Noble and popular rebellions against the crown (1648-1653)","A trade union","A war with Spain","A religious order","It made people want a strong monarch."),
Q("rich","Who succeeded Richelieu as chief minister for the child Louis XIV?","Cardinal Mazarin","Colbert","Louvois","Henry IV","He ruled until 1661."),
Q("lou","What was Colbert's role?","Controller general who applied mercantilism","General","Pope","Rival king","He supported industries and colonies."),
Q("lou","What was Versailles?","Louis XIV's palace and center of French politics","A battle","A treaty","A fort","Nobles lived at court there."),
Q("lou","What did the Peace of Utrecht (1713) represent?","The balance-of-power principle limiting French expansion","French victory","The end of Habsburgs","Union of France and Spain","It ended the War of the Spanish Succession."),
Q("lou","What was mercantilism's idea?","A nation's power depends on its supply of gold and silver","Free trade is best","Agriculture only","Labor is wealth","Colbert used it."),
Q("pr","What did Prussia's Great Elector Frederick William do in 1660?","Persuaded the Junkers to accept taxation without consent to fund an army","Freed serfs","Declared a republic","Allied with France","He built a strong army."),
Q("pr","What did Frederick William I do in 1733?","Required all Prussian men to be army reservists","Abolished the army","Made peace","Freed serfs","He was the Soldiers' King."),
Q("pr","What characterized eastern European society?","Serfdom and a strong nobility","Free peasants","Democracy","Trade guilds","Absolutists built on it."),
Q("rus","What did Peter the Great build on the Baltic?","St. Petersburg","Moscow","Kiev","Vladimir","A Western-style capital."),
Q("rus","What was Peter the Great's goal?","To catch up with the West","To isolate Russia","To abolish serfdom","To avoid war","He admired the Dutch and English."),
Q("rus","Which battle did Peter win against Sweden?","Poltava","Waterloo","Austerlitz","Crecy","It led to Russian Baltic power."),
Q("eng","What happened to Charles I?","He was executed in 1649 after the Civil War","He fled to France","He abdicated","He won","Cromwell's army won."),
Q("eng","Who was Oliver Cromwell?","Puritan army leader who ruled as lord protector","A king","A pope","An admiral","He ruled under the Instrument of Government (1653)."),
Q("eng","What was the Glorious Revolution?","The 1688-89 replacement of James II by William and Mary with little bloodshed","A civil war","A republic","A Catholic revolt","It led to the Bill of Rights."),
Q("eng","What did the Restoration of 1660 do?","Brought Charles II to the throne","Created a republic","Executed Charles II","Ended Parliament","The English preferred monarchy with checks."),
Q("eng","What were Cromwell's Puritan policies?","Banned sports, closed theaters and censored the press","Promoted theater","Freed the press","Encouraged dancing","He enforced Puritan morality."),
M("eng","Match each English event with its result:",[("Civil War","Parliament's army beat the king"),("Instrument of Government (1653)","Cromwell as lord protector"),("Restoration (1660)","Charles II returns"),("Glorious Revolution","William and Mary accept limits on power")],"England moved toward constitutional monarchy."),
Q("hl","What did Thomas Hobbes believe?","People need a strong ruler because they are violent by nature","People are good","Kings should be limited","Democracy is best","He had a pessimistic view."),
Q("hl","What did Locke argue?","Government rests on consent and protects natural rights","Kings are divine","People should obey absolute rulers","Rights don't exist","He supported the Glorious Revolution."),
Q("hl","How did the Dutch Republic govern itself?","Elected estates held supreme power, with a stadholder","A king","A dictator","An emperor","It rejected monarchy."),
Q("","What did Louis XIV revoke in 1685?","The Edict of Nantes","The Fronde","Colbert's policies","Versailles","It ended toleration of Huguenots."),
Q("","What started the War of the Spanish Succession?","Louis accepted the Spanish crown for his grandson","A plague","The Fronde","English revolt","It ran 1701-1713."),
Q("","What is baroque?","A dramatic, emotional art and music style","A war","A religion","A treaty","It began in Rome."),
Q("","Which composer's organ music shows the baroque spirit?","J. S. Bach","Mozart","Beethoven","Handel only","His music strives toward the infinite."),
Q("","Who created a new service nobility depending on the state?","Ivan the Terrible","Peter the Great","Michael Romanov","Ivan the Great","His loyal nobles depended on state land."),
Q("","What did Habsburg Hungarian nobles do?","Repeatedly rebelled against absolute rule","Supported it","Became serfs","Left","The last revolt was under Rakoczy in 1703."),
Q("","Who was the first Romanov tsar?","Michael Romanov","Peter","Ivan","Alexis","He took the throne in 1613."),
Q("","What was the New Model Army?","Parliament's army in the English Civil War","The royal army","A French force","A Dutch force","It helped defeat Charles."),
Q("","What was a stadholder?","A Dutch provincial executive for ceremony and defense","A king","A priest","A general","Estates appointed them."),
Q("","Which treaty ended the War of the Spanish Succession?","Peace of Utrecht","Treaty of Paris","Westphalia","Vienna","It set limits on France."),
Q("","What did the Commons pass in 1641?","The Triennial Act requiring a Parliament every three years","The Bill of Rights","The Restoration","A tax","It limited the king."),
Q("","What was a result of the Fronde?","The French wished for a strong monarch to restore order","The king abdicated","A republic","Nobles won","Noble rebellion and riots caused fear."),
]
QUESTIONS += [
M("lou","Match each French figure with his role:",[("Richelieu","First minister under Louis XIII"),("Mazarin","Chief minister during Louis XIV's childhood"),("Colbert","Controller general applying mercantilism"),("Louis XIV","Sun King who built Versailles")],"Key figures in French absolutism."),
M("rus","Match each ruler with his action:",[("Ivan the Terrible","Created a service nobility"),("Michael Romanov","First Romanov tsar"),("Peter the Great","Built St. Petersburg"),("Frederick William the Great Elector","Built a Prussian army")],"Eastern absolutist rulers."),
]
CH = dict(id=15, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FT_, questions=QUESTIONS)
