from lib import *

TITLE = "Absolutism and Constitutionalism (1589-1725)"
INTRO = "The 1600s were a century of war, money trouble and revolt. Rulers answered by building bigger armies and bureaucracies. Some became absolute monarchs; in England and the Dutch Republic, power was shared with Parliament or the estates."

SECTIONS = [
S("Absolutism vs. constitutionalism", "fire", """
- Wars, economic trouble and revolts pushed states to build **bigger armies and bureaucracies**.
- [[absolutism|Absolutism]]: the **monarch holds sovereignty** (France, Spain, central Europe, Russia).
- [[constitutionalism|Constitutionalism]]: sovereignty shared with **privileged groups** such as **Parliament or the estates** (England, the Dutch Republic).
- Constitutional did **not** mean democratic: power went to elites, not the whole people.
- Both types built states that could tax more, field larger armies and control their nobles; the difference was **who held final authority**.
"""),
S("The Thirty Years' War and the Peace of Westphalia", "swords", """
- The **Holy Roman Empire**: a loose confederation of hundreds of states under an **elected** emperor.
- The **Thirty Years' War** (1618-1648) began as a **religious** war and became a **power struggle**.
- The Spanish Habsburgs backed their Austrian cousins; **Catholic France** (Richelieu) paid **Protestant Sweden** to weaken the Habsburgs.
- [[westphalia|Peace of Westphalia]] (1648): a turning point. **France** became the strongest power; the **empire was left weak and divided**.
- Spain recognized **Dutch independence** in 1648.
- Don't confuse: **Westphalia (1648)** made France the top power; **Utrecht (1713)** later **limited** France.
"""),
S("France: Richelieu, Mazarin and the Fronde", "crown", """
- Cardinal [[richelieu|Richelieu]] (first minister from 1628, under Louis XIII) used royal **intendants**, **crushed Protestant political power**, and fought the Habsburgs.
- **Mazarin** ruled for the child-king Louis XIV.
- The [[fronde|Fronde]] (1648-1653): **noble rebellions and popular riots** against royal power and taxes.
- Result: the French **longed for peace and a strong king**, which helped Louis XIV. 
- Don't confuse the cardinals: **Richelieu** built the state under Louis XIII; **Mazarin** governed during Louis XIV's childhood and the Fronde.
"""),
S("Louis XIV, Versailles and Colbert", "star", """
- [[louis|Louis XIV]] (r. 1643-1715): the model absolute monarch, the "Sun King."
- [[versailles|Versailles]]: nobles lived at court **under the king's eye**; French culture dominated Europe.
- **Colbert**'s [[mercantilism15|mercantilism]]: build industries (textiles), regulate production, create **guilds**, support colonies like **Quebec**.
- **Revoked the Edict of Nantes (1685)**, ending toleration of Huguenots.
- **War of the Spanish Succession** (1701-1713): Louis accepted Spain's crown for his **grandson**. The [[utrecht|Peace of Utrecht]] set a **balance of power**: France gave the Spanish Netherlands to Austria and recognized Prussia's Hohenzollern kings.
"""),
S("Austria and Prussia", "castle", """
- Eastern Europe rested on **serfdom** and strong nobles.
- **Austria**: the Habsburgs rebuilt after 1648 by **relying on the nobility**; **Hungarian nobles rebelled** repeatedly (last under **Rakoczy**, 1703).
- **Prussia**: [[elector|the Great Elector]] (Frederick William, from 1640) united scattered lands and got the **Junkers** (nobles) to accept **taxes without consent** to fund an army (1660).
- **Frederick William I**, the "**Soldiers' King**," made all men army reservists (1733): a militarized state where the army shaped society.
- Key contrast: in the east, rulers won power by **bargaining with nobles**, who kept tight control of their serfs.
"""),
S("Russia and the Ottomans", "cannon", """
- **Ivan the Terrible** created a **service nobility** whose loyalty depended on the state. **Michael Romanov** took the throne in 1613.
- [[peter|Peter the Great]] (r. 1682-1725) wanted to **catch up with the West** (especially the Dutch and English).
- Reformed the army, beat **Sweden at Poltava** (Great Northern War), built **St. Petersburg** on the **Baltic**.
- Peter forced Western ways on Russia **from above**, starting with a modern army.
- The **Ottoman Empire** remained a distinctive absolutist state under the sultan.
"""),
S("England: from Civil War to Glorious Revolution", "scroll", """
- **Charles I** clashed with Parliament over **taxes and religion**; the Commons passed the Triennial Act (1641).
- Civil war: Parliament's **New Model Army** under **Oliver Cromwell** won; **Charles I executed (1649)**.
- Cromwell ruled as **lord protector** under the Instrument of Government (1653): military rule with Puritan morality (theaters closed).
- The [[restoration|Restoration]] (1660) brought back **Charles II**; the chaos convinced the English they wanted **monarchy with checks**.
- [[glorious|Glorious Revolution]] (1688-1689): fearing Catholic absolutism, Parliament had **James II** replaced, almost without bloodshed, by **William and Mary**, who accepted the **Bill of Rights**. England became a **constitutional monarchy**.
"""),
S("The Dutch Republic", "coin", """
- Independence from Spain recognized in **1648**.
- No king: the **Estates** held supreme power; each province's **stadholder** handled ceremony and defense.
- **Amsterdam** was a commercial powerhouse; wealth came from trade and shipping, not a royal court.
- Contrast with England: the Dutch had **no monarch at all**, while England kept a king limited by Parliament.
"""),
S("Hobbes, Locke and baroque art", "bulb", """
- [[hobbes|Hobbes]] (**Leviathan**, 1651): humans are violent by nature, so people should give power to an **absolute ruler**. Few English agreed.
- [[locke|Locke]] (**Two Treatises of Government**, 1690): government rests on **consent** and protects **natural rights**; it **justified the Glorious Revolution**.
- [[baroque|Baroque art]]: dramatic, emotional, grand; began in **Rome** with the revived **Catholic Church**. Example: **J. S. Bach**'s organ music.
"""),
]

TERMS = [
T("absolutism","Absolutism","The monarch holds sovereignty.","Louis XIV, the Great Elector, Peter the Great.","Answer to war and crisis.","Big armies and bureaucracies; nobles tamed.","Sovereignty in the king.","crown",True),
T("constitutionalism","Constitutionalism","Sovereignty shared with privileged groups.","England, the Dutch Republic.","Reaction against royal power.","Parliament or estates limit rulers.","Not democracy.","scroll",True),
T("westphalia","Peace of Westphalia (1648)","Treaties ending the Thirty Years' War.","Habsburgs, France, Sweden.","Exhaustion after 30 years.","France strongest; empire weak; Dutch independence recognized.","Ended the Thirty Years' War, not the Spanish Succession war.","scroll",True),
T("richelieu","Cardinal Richelieu","French first minister from 1628.","Under Louis XIII.","Strengthen the monarchy.","Intendants; crushed Huguenot political power; paid Sweden against the Habsburgs.","Catholic cardinal funding Protestants.","hat",True),
T("fronde","The Fronde","Noble and popular revolts (1648-1653).","Nobles and Parisians vs. Mazarin's regency.","Taxes and royal power.","French wanted peace and a strong king.","Helped Louis XIV.","fire",True),
T("louis","Louis XIV","King of France (1643-1715).","With Colbert.","Glory and control.","Versailles, wars, Edict of Nantes revoked.","The model absolute monarch.","star",True),
T("versailles","Versailles","Louis XIV's palace.","King and nobles.","Control nobles.","French culture dominated Europe.","Nobles kept under watch.","castle",True),
T("mercantilism15","Mercantilism (Colbert)","State policy to build wealth and power through trade and industry.","Colbert.","Gold and exports meant power.","Industries, guilds, colonies like Quebec.","Colbert created guilds.","coin",True),
T("utrecht","Peace of Utrecht","Ended the War of the Spanish Succession (1713).","France, Spain, Austria, Britain, Prussia.","Fear of France uniting with Spain.","Balance of power; Spanish Netherlands to Austria.","Utrecht limited France; Westphalia raised it.","scroll",True),
T("elector","The Great Elector","Frederick William of Prussia (from 1640).","Junkers.","Scattered, weak lands.","Taxes without consent; a strong army.","Junkers traded consent for control of serfs.","castle",True),
T("peter","Peter the Great","Tsar (1682-1725) who westernized Russia.","Peter.","Catch up with the Dutch and English.","Army reform, Poltava, St. Petersburg.","Western-style capital on the Baltic.","crown",True),
T("restoration","Restoration (1660)","Return of the monarchy under Charles II.","Charles II.","Chaos under Cromwell.","Monarchy with checks.","Ended Cromwell's rule.","crown",True),
T("glorious","Glorious Revolution","1688-1689 replacement of James II.","William and Mary.","Fear of Catholic absolutism.","Bill of Rights; constitutional monarchy.","Almost bloodless.","scroll",True),
T("hobbes","Thomas Hobbes","Author of Leviathan (1651).","Hobbes.","Pessimistic view of human nature.","Argued for an absolute ruler.","Absolutism from an English thinker.","book",True),
T("locke","John Locke","Author of Two Treatises of Government (1690).","Locke.","Government by consent.","Justified the Glorious Revolution.","Natural rights.","book",True),
T("baroque","Baroque","Dramatic, emotional, grand style.","Catholic Church; Bach.","Catholic revival.","Spread across Europe.","Began in Rome.","star",True),
]

FINAL_TOPICS = [
FT("abs","Absolutism vs constitutionalism","absolutism"),
FT("west","Thirty Years' War and the Peace of Westphalia","westphalia"),
FT("rich","Richelieu and the Fronde","richelieu"),
FT("lou","Louis XIV, Versailles and Colbert","louis"),
FT("pr","Prussia and Austria","elector"),
FT("rus","Peter the Great","peter"),
FT("eng","The English Civil War, Restoration and Glorious Revolution","glorious"),
FT("hl","Hobbes and Locke","locke"),
]

QUESTIONS = [
# abs
Q("abs","What is the key difference between absolutism and constitutionalism?",
 "Whether sovereignty sits with the king or is shared with elites","Whether the ruler is Catholic or Protestant by faith","Whether all adult men can vote for the government","Whether the state has a standing army or not",
 "Constitutional states were not democracies."),
Q("abs","Which pair of states is usually called constitutionalist?",
 "England and the Dutch Republic","France and Spain","Prussia and Austria","Russia and the Ottoman Empire under the sultan",
 "The others are absolutist."),
Q("abs","Why did many 17th-century states build bigger armies and bureaucracies?",
 "Wars, money troubles and revolts demanded it","Enlightenment ideas required efficient, rational rule","Parliaments demanded stronger kings","Colonies paid for them automatically",
 "Crisis led to state-building."),
Q("abs","In constitutionalist states, who shared sovereignty?",
 "Privileged groups like Parliament or the estates","All adult male citizens through regular national elections","The church and the nobility only","Town guilds and merchants",
 "Not democracy."),
# westphalia
Q("west","How did the Thirty Years' War change over time?",
 "Religious war at first, then a power struggle","It began as a power struggle and became a religious war","It began as a peasant revolt and became a civil war","It began over Spain's throne and became a colonial war",
 "France backing Protestant Sweden shows the shift."),
Q("west","Why did Catholic France pay Protestant Sweden during the Thirty Years' War?",
 "To weaken the Habsburgs","To spread Protestantism","To win Swedish colonies","To protect the Huguenots",
 "Power beat religion."),
Q("west","What was the result of the Peace of Westphalia?",
 "France grew strongest, and the empire was left weak","Spain grew strongest, and France was weakened","The empire was unified under a strong hereditary emperor","Sweden lost all its German lands",
 "A turning point in European history."),
Q("west","How was the Holy Roman Empire organized?",
 "A loose confederation under an elected emperor","A centralized state under a hereditary Habsburg king","A republic run by the estates","A union of Spain and Austria",
 "Hundreds of states."),
M("west","Match each treaty or peace to what it did:",
 [("Peace of Westphalia","Ended the Thirty Years' War"),("Peace of Utrecht","Ended the War of the Spanish Succession"),("Restoration","Brought back Charles II"),("Bill of Rights","Limited William and Mary's power")],
 "Westphalia vs. Utrecht is a classic mix-up."),
# richelieu
Q("rich","Which policy belongs to Cardinal Richelieu?",
 "Royal intendants and crushing Protestant political power","Revoking the Edict of Nantes and building the palace of Versailles","Building guilds and supporting the colony of Quebec","Ruling for the child-king during the Fronde",
 "Revocation = Louis XIV; guilds = Colbert; regency = Mazarin."),
Q("rich","What was the Fronde?",
 "Noble rebellions and popular riots against royal power","A Protestant uprising crushed by Richelieu's royal army","A peasant revolt against Colbert's guilds","A court ceremony at Versailles",
 "1648-1653."),
Q("rich","What was the main effect of the Fronde?",
 "The French longed for peace and a strong king","The nobles won the permanent right to approve new taxes","France became a constitutional monarchy","Mazarin was overthrown and executed",
 "It helped Louis XIV."),
Q("rich","Who governed France for the child-king Louis XIV?",
 "Cardinal Mazarin","Cardinal Richelieu","Jean-Baptiste Colbert","Louis XIII",
 "Richelieu died before Louis XIV's reign."),
# louis
Q("lou","Why did Louis XIV make nobles live at Versailles?",
 "To keep them under his eye","To give them seats in a new parliament","To train them as royal intendants","To protect them from Protestant revolts",
 "Court life controlled the nobility."),
Q("lou","Which policy belongs to Colbert?",
 "Creating guilds and building industries","Crushing Protestant political power","Paying Protestant Sweden to fight the Habsburgs","Revoking the Edict of Nantes",
 "Colbert was Louis XIV's controller general."),
Q("lou","What did revoking the Edict of Nantes (1685) do?",
 "Ended toleration of Huguenots","Gave Huguenots their own fortified towns","Made Catholics a minority","Ended the Fronde",
 "Louis XIV wanted religious unity."),
Q("lou","What started the War of the Spanish Succession?",
 "Louis accepting the Spanish crown for his grandson","Spain invading the Dutch Republic","Prussia seizing the rich province of Silesia from Austria","England's Glorious Revolution",
 "Europe feared France and Spain united."),
Q("lou","What did the Peace of Utrecht do?",
 "Set a balance of power that limited France","Made France the strongest power in all of Europe","United the French and Spanish crowns","Ended the Thirty Years' War",
 "France gave up the Spanish Netherlands."),
M("lou","Match each French figure to his role:",
 [("Richelieu","Intendants and anti-Habsburg wars"),("Mazarin","Regent for the child-king"),("Colbert","Mercantilism and guilds"),("Louis XIV","Versailles and the Sun King image")],
 "Four French figures."),
# prussia/austria
Q("pr","What deal did the Great Elector make with the Junkers?",
 "They accepted taxes without consent to fund an army","They received seats in a new elected Prussian parliament","They gave up control of their serfs","They were freed from all military service",
 "The army grew stronger."),
Q("pr","How did the Austrian Habsburgs rebuild after 1648?",
 "By relying on the nobility","By abolishing serfdom","By creating a parliament","By allying with Hungarian rebels",
 "Hungarian nobles still rebelled."),
Q("pr","Why was Frederick William I called the 'Soldiers' King'?",
 "He made all Prussian men army reservists","He personally led Prussia's army to conquer Silesia","He fought at Poltava against Sweden","He built Versailles for his officers",
 "A militarized state."),
Q("pr","Which group rebelled repeatedly against the Austrian Habsburgs?",
 "Hungarian nobles","Prussian Junkers in Brandenburg","Czech peasants","Polish merchants",
 "The last under Rakoczy in 1703."),
Q("pr","What was the social base of eastern European absolutism?",
 "Serfdom and a strong nobility","Free peasants and a strong middle class","Wage labor and powerful guilds","Elected assemblies and towns",
 "Rulers and nobles bargained."),
# russia
Q("rus","What was Peter the Great's main goal?",
 "To catch up with the West","To restore the Byzantine Empire","To end serfdom in Russia","To convert Russia to Catholicism",
 "He admired the Dutch and English."),
Q("rus","Which victory over Sweden made Russia a Baltic power?",
 "Poltava","Narva","Jena","Westphalia",
 "The Great Northern War."),
Q("rus","Why did Peter build St. Petersburg?",
 "As a Western-style capital on the Baltic","As a fortress against the Ottomans","As a copy of old Moscow on the Black Sea coast","As a trading post on the Pacific",
 "A window to the West."),
Q("rus","What did Ivan the Terrible create?",
 "A service nobility loyal to the state","A parliament of nobles","The Western-style city of St. Petersburg","The Romanov dynasty",
 "Michael Romanov took the throne in 1613."),
# england
Q("eng","Over what did Charles I clash with Parliament?",
 "Taxes and religion","Colonies and trade","The Thirty Years' War","The succession to the Spanish throne",
 "Civil war followed."),
Q("eng","How did Cromwell rule England?",
 "As lord protector, with military rule and Puritan morals","As king, crowned by Parliament in 1653","As prime minister under William and Mary after 1689","As head of a democratic republic",
 "Theaters were closed."),
Q("eng","What did the Restoration of 1660 show?",
 "The English wanted monarchy, but with checks","The English wanted absolute monarchy","The English wanted a permanent republic without kings","The English wanted Catholic rule",
 "Chaos under Cromwell."),
Q("eng","What made the Glorious Revolution 'glorious'?",
 "James II was replaced almost without bloodshed","Charles I was executed after a fair trial by Parliament","Cromwell's army won every battle","William and Mary conquered Ireland",
 "William and Mary accepted the Bill of Rights."),
Q("eng","What was the result of the Glorious Revolution?",
 "A constitutional monarchy under the Bill of Rights","An absolute monarchy under William and Mary of Orange","A republic led by Parliament's army","Rule by a lord protector",
 "Royal power was limited."),
M("eng","Match each English event to its result:",
 [("Civil War","Charles I executed"),("Protectorate","Cromwell's military rule"),("Restoration","Charles II returns"),("Glorious Revolution","William and Mary accept the Bill of Rights")],
 "Steps toward constitutional monarchy."),
Q("eng","How was the Dutch Republic governed?",
 "The Estates held power, with provincial stadholders","A king ruled with a parliament","A lord protector ruled the provinces through the army","The Habsburgs appointed a governor",
 "No king."),
# hobbes/locke
Q("hl","What did Hobbes argue in Leviathan?",
 "People should give power to an absolute ruler","Government rests on consent and natural rights","The Estates should hold supreme power","Kings rule by divine right alone",
 "Locke = consent and rights."),
Q("hl","What did Locke's Two Treatises argue?",
 "Government rests on consent and natural rights","People must surrender power to an absolute ruler","Monarchs answer only to God","Nobles should share power with the king",
 "It justified the Glorious Revolution."),
Q("hl","Why did Hobbes favor absolute rule?",
 "He thought people were violent by nature","He thought kings were chosen directly by God to rule","He admired Louis XIV's Versailles","He feared the Dutch Republic",
 "Few English agreed."),
M("hl","Match each thinker or style to its idea:",
 [("Hobbes","Absolute ruler to prevent violence"),("Locke","Consent and natural rights"),("Baroque","Dramatic Catholic art from Rome"),("Colbert","Mercantilism")],
 "Ideas of the age."),
Q("hl","Where did the baroque style begin?",
 "In Rome, with the revived Catholic Church","In Amsterdam, with wealthy Dutch merchant patrons","In London, with the Puritans","In Versailles, with Louis XIV",
 "J. S. Bach is a baroque example."),
]

CH = dict(id=15, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
