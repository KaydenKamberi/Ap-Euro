from lib import *

TITLE = "Ideologies and Upheavals (1815-1850)"
INTRO = "After Napoleon, Europe's kings tried to undo the French Revolution. New -isms ([[liberalism|liberalism]], [[nationalism|nationalism]], [[socialism|socialism]], [[romanticism|romanticism]]) kept spreading, and in 1848 revolutions broke out almost everywhere, then mostly failed."

SECTIONS = [
S("Congress of Vienna: balance of power", "scroll", """
- **Who:** the [[quad|Quadruple Alliance]] (Russia, Prussia, Austria, Great Britain) met at the [[vienna|Congress of Vienna]] (1814-1815); restored Bourbon France's Talleyrand joined them.
- **Goal:** a peace that would not plant the seeds of another war.
- **Method:** the [[balance|balance of power]], so no single state could dominate; each winner got compensation.
- **Land deals:** Britain kept colonies and outposts; Austria gave up Belgium but took **Lombardy and Venetia**; Russia got a small Polish kingdom; Prussia gained land in the west.
- **France treated moderately:** lost little land. After Napoleon's Hundred Days: an indemnity of **700 million francs** and an occupation army for **5 years**.
- **Result:** the [[congsys|Congress System]] of regular meetings; about 50 years without a general European war.
"""),
S("Metternich and repression", "castle", """
- [[metternich|Metternich]], Austria's foreign minister (1809-1848), led [[conservatism|conservatism]]: tradition, monarchy, nobility, church.
- **Personal motive:** Austria was a multi-ethnic empire; liberalism and nationalism could break it apart.
- [[holyall|Holy Alliance]] (1815): Austria, Prussia, Russia; proposed by **Alexander I** of Russia; symbol of repression.
- [[troppau|Troppau]] (1820): Great Powers may intervene against revolutions. Austria restored the king of **Naples** (1821); a **French** army restored Spain's king (1823).
- [[karlsbad|Karlsbad Decrees]] (1819, German Confederation): banned liberal groups, censored the press, policed universities, set up spies. Lasted until 1848.
- Russia: the **Decembrist** officers' revolt (1825) against Nicholas I was shot down; leaders hanged, others exiled.
"""),
S("Liberalism and laissez faire", "bulb", """
- [[liberalism|Liberalism]] = **liberty and equality**: equality before the law; freedom of press, speech, assembly, worship; representative government.
- Liberals wanted voting **limited by property**, not democracy. **Republicans** wanted all men to vote and were readier for violence.
- Economic side: [[laissez|laissez faire]] (Adam Smith, 1776): free trade, no government interference, against mercantilism.
- Became tied to the **middle class**. In Britain, used to justify **outlawing unions** as interference with free competition.
"""),
S("Nationalism", "flag", """
- [[nationalism|Nationalism]]: each people, marked by a shared **language, history and culture**, deserves its own state.
- Proven by patriotic French armies; spread by literacy, mass press, schools, conscripted armies.
- **Empires** (Austria, Russia, Ottoman): nationalism pulled them **apart**.
- **Italy and the German states:** nationalism meant **unification**.
- Before 1850 most nationalists were also **liberals or republicans**; later came a sense of national superiority.
"""),
S("Early socialism", "heart", """
- [[socialism|Socialism]]: industrialization and laissez faire created selfish individualism and inequality. Fixes: **economic planning, social equality, state regulation of property.**
- Took root first among **French** workers (1830s-1840s).
- [[utopian|Utopian socialists]]: **Saint-Simon** (France) and factory owner **Robert Owen** (Britain, model communities, unions). Schemes collapsed by the 1850s.
- [[proudhon|Proudhon]]: What Is Property? (1840), "property is theft"; **abolish the state**, loose workers' associations.
- [[blanc|Louis Blanc]]: The Organization of Work (1839); win the vote, take over the state **peacefully**, **government-funded workshops** and a "right to work."
"""),
S("Karl Marx and Marxism", "scroll", """
- [[marx|Karl Marx]] (with Friedrich **Engels**) built [[marxism|Marxism]], which he called **"scientific"** socialism: based on laws of history, not utopian plans.
- **Class struggle drives history.** The [[bourgeoisie|bourgeoisie]] owns the means of production; the [[proletariat|proletariat]] works and is exploited.
- Profit = **surplus value** taken from workers' labor.
- Prediction: workers grow poorer and class-conscious, then overthrow the bourgeoisie in a **violent revolution**, as the bourgeoisie had overthrown the feudal aristocracy.
- [[manifesto|The Communist Manifesto]] (1848). Communism was tiny then; Marx later settled in London and wrote Capital (1867).
"""),
S("Romanticism", "quill", """
- [[romanticism|Romanticism]] (about 1790-1840s): a revolt against Enlightenment **reason** and classical **rules**. Valued **emotion, imagination, nature, the past, the supernatural**; disliked industry.
- Fed **nationalism** by celebrating folk culture: the [[grimm|Brothers Grimm]] collected German folktales.
- Writers: [[wordsworth|Wordsworth]] (nature poetry, Lyrical Ballads with Coleridge); [[stael|Germaine de Stael]] (On Germany); [[hugo|Victor Hugo]] (Hunchback of Notre Dame).
- Art: [[delacroix|Delacroix]] (dramatic color, Greek cause). Music: [[beethoven|Beethoven]] (kept composing while deaf).
"""),
S("Cracks in the system: South America, Greece, France 1830", "cannon", """
- **South America (1820s):** [[creoles|Creoles]] (Spanish descent, born in the Americas, about 5%) resented **peninsulares**. Spark: Napoleon's occupation of Spain (1808). Liberal republics gave way to [[caudillos|caudillos]].
- [[greece|Greek independence]] (1821-1830): revolt led by [[ypsilanti|Ypsilanti]]. Conservative powers first refused to help, but romantic sympathy grew; **Britain, France and Russia** won at Navarino (1827). The only successful 1820s national revolt.
- **France 1830:** reactionary [[charles10|Charles X]] invaded [[algeria|Algeria]], then tore up the Charter and limited voting. Three days of fighting brought in [[louisph|Louis Philippe]]: little real change.
- Echoes: **Belgium** won independence from the Dutch king; a **Polish** revolt was crushed by Russia.
"""),
S("Britain and Ireland: reform without revolution", "crown", """
- [[corn|Corn Laws]] (1815): banned foreign grain unless prices rose high; helped landlords, made bread dear.
- [[peterloo|Peterloo]] (Manchester): troops attacked a protest; repression followed.
- [[reform32|Reform Bill of 1832]]: male voters up about 50%; seats to industrial towns; rotten boroughs cut; Commons over Lords.
- [[anticorn|Anti-Corn Law League]] (1839) pushed free trade; Tory **Robert Peel** repealed the Corn Laws in **1846**.
- [[tenhours|Ten Hours Act]] (1847, Tories): ten-hour day for women and young factory workers.
- Ireland: Catholic tenants, Protestant absentee landlords, potato diet. The [[famine|Great Famine]] (from 1845) plus British inaction bred lasting anti-British feeling.
"""),
S("The Revolutions of 1848", "fire", """
- [[rev48|Causes]]: bad harvests, depression, unemployment, governments refusing reform.
- **France:** Louis Philippe abdicates (Feb.). Second Republic: vote for all men, colonial slavery ended. [[workshops|National workshops]] swell to 120,000; a conservative assembly closes them, sparking the [[junedays|June Days]], crushed by General **Cavaignac**. [[louisnap|Louis Napoleon]] elected president (Dec.).
- **Austria:** Metternich flees; serfdom abolished, so peasants drop out. [[hungary|Hungarians]] clash with Croats, Serbs, Romanians; Czechs and Germans clash in Bohemia. Army retakes Prague and Vienna; [[francisj|Francis Joseph]] becomes emperor; **Russian troops** crush Hungary (1849).
- **Prussia:** the Frankfurt Parliament chooses Lesser over [[greater|Greater Germany]], offers the crown to **Frederick William IV**; he refuses.
- **Why it failed:** coalitions split along **class** and **national** lines; armies and monarchs recovered.
"""),
]

TERMS = [
T("vienna","Congress of Vienna","1814-1815 peace conference of the powers that beat Napoleon.","Russia, Prussia, Austria, Britain; France's Talleyrand.","Build a peace that would not cause another war.","Balance of power; France lost little, paid 700 million francs, 5-year occupation.","Moderate toward France, unlike the harsh punishment many expect.","scroll",True),
T("quad","Quadruple Alliance","The four powers that defeated Napoleon.","Russia, Prussia, Austria, Great Britain (not France).","To hold France in line.","Agreed to meet regularly: the Congress System.","Know the four members.","swords",False),
T("balance","Balance of power","Equilibrium so no state or group can dominate Europe.","Metternich, Castlereagh, Talleyrand.","Fear of another Napoleon.","Winners got compensation; France handled moderately.","The core principle of Vienna.","globe",True),
T("congsys","Congress System","Great Powers meeting regularly to settle crises.","Austria, Britain, Prussia, Russia, later France.","Keep the peace after 1815.","Helped give about 50 years without a general war.","Diplomacy, not intervention, is its defining trait.","scroll",False),
T("metternich","Klemens von Metternich","Austrian foreign minister (1809-1848), leading conservative.","Austria, with Russia and Prussia.","Feared liberalism and nationalism would break up multi-ethnic Austria.","Holy Alliance, Troppau, Karlsbad; fled to London in 1848.","Called himself Europe's 'chief Minister of Police'.","castle",True),
T("conservatism","Conservatism","Defense of tradition, monarchy, aristocracy and church.","Metternich and the Great Powers' elites.","Blamed the Enlightenment and Revolution for chaos.","Dominated politics 1815-1848.","The ideology all the new -isms challenged.","crown",False),
T("holyall","Holy Alliance","1815 league of Austria, Prussia and Russia.","Proposed by Russia's Alexander I.","To repress revolution and national independence movements.","Symbol of repression across Europe.","Britain was NOT a member.","cross",True),
T("troppau","Principle of intervention (Troppau)","1820 claim that powers may intervene to save threatened monarchies.","Metternich and Alexander I.","Revolts in Spain and the Two Sicilies forced constitutions on kings.","Austria restored the king of Naples (1821); France restored Spain's king (1823).","Austria went to Naples, France went to Spain.","swords",True),
T("karlsbad","Karlsbad Decrees","1819 laws in the German Confederation against liberals and nationalists.","Metternich and the German states.","Student and liberal protests.","Banned liberal groups, censored the press, policed universities, used spies; lasted to 1848.","German, not Russian or Italian, repression.","scroll",True),
T("creoles","Creoles","People of Spanish descent born in the Americas.","About 5% of the population.","Resented peninsulares (born in Spain); Napoleon's 1808 occupation of Spain weakened the crown.","Won independence in the 1820s; power passed to caudillos.","Feared a Haiti-style slave revolt at first.","globe",False),
T("caudillos","Caudillos","Military strongmen who ruled many new Latin American states.","Often former Creole leaders.","Most people lacked experience with constitutional rule.","Ruled through armies, family patronage and populism.","Why liberal republics failed there.","hat",False),
T("liberalism","Liberalism","Ideology of liberty and equality.","Middle class, business, intellectuals.","From the Enlightenment and the American and French Revolutions.","Wanted representative government with property limits on voting.","Not democracy: that was the republicans' goal.","bulb",True),
T("laissez","Laissez faire","Economic liberalism: free trade, no state interference.","Adam Smith (1776); British factory owners.","Reaction against mercantilism.","Used in Britain to justify outlawing unions.","Opposite of socialist economic planning.","coin",True),
T("nationalism","Nationalism","Each people with a shared language, history and culture deserves its own state.","Middle-class liberals, intellectuals, romantics.","Patriotic French armies; literacy, press, schools, conscription.","Split empires apart; pushed Italian and German unification.","Before 1850, usually allied with liberalism.","flag",True),
T("socialism","Socialism","Response to industrial inequality stressing cooperation and equality.","Early thinkers; French workers first.","Saw laissez faire creating selfish individualism.","Economic planning, social equality, state regulation of property.","Most radical of the new ideologies.","heart",True),
T("utopian","Utopian socialists","Early socialists who designed ideal communities.","Saint-Simon (France), Robert Owen (British factory owner).","Wanted cooperation and equality.","Communities mostly collapsed by the 1850s.","Marx called his version 'scientific' in contrast.","castle",True),
T("proudhon","Pierre-Joseph Proudhon","French socialist, What Is Property? (1840).","Proudhon.","Thought profit was stolen from workers.","'Property is theft'; wanted states abolished.","Anarchist: abolish the state, not capture it.","scroll",True),
T("blanc","Louis Blanc","French socialist, The Organization of Work (1839).","Blanc; in the 1848 provisional government.","Wanted workers to win the vote and take the state peacefully.","Government-funded workshops; the 'right to work'.","Peaceful takeover of the state, unlike Marx's violent revolution.","hat",True),
T("marx","Karl Marx","German thinker (1818-1883) behind 'scientific' socialism.","Marx and Friedrich Engels.","Combined philosophy, economics and history.","Communist Manifesto (1848); Capital (1867); lived in London.","Class struggle drives history.","brain",True),
T("marxism","Marxism","Program for a working-class revolution against capitalism.","Marx, Engels, later revolutionaries.","Capitalism exploits workers and will collapse.","Inspired revolutionaries for about a century.","Violent revolution, not reform or model communities.","fire",True),
T("bourgeoisie","Bourgeoisie","Marx's term for the owners of the means of production.","The middle-class minority.","Profit from 'surplus value' of workers' labor.","Will be overthrown by the proletariat.","Had itself overthrown the feudal aristocracy.","money",True),
T("proletariat","Proletariat","Marx's term for the industrial working class.","Factory workers.","Exploited, growing poorer and class-conscious.","Will overthrow the bourgeoisie violently.","Paired opposite the bourgeoisie.","factory",True),
T("manifesto","The Communist Manifesto","1848 pamphlet: 'a spectre is haunting Europe'.","Marx and Engels.","Call for working-class revolution.","Movement tiny then; later hugely influential.","Same year as the 1848 revolutions.","book",True),
T("romanticism","Romanticism","Movement (about 1790-1840s) valuing emotion, imagination and nature.","Wordsworth, Hugo, Delacroix, Beethoven.","Revolt against Enlightenment reason and classical rules; disliked industry.","Fed nationalism and liberal politics.","Opposite of Enlightenment rationalism.","quill",True),
T("grimm","Brothers Grimm","Collectors of German folktales (from 1812).","Jacob and Wilhelm Grimm.","Romantic love of peasant culture; German national feeling.","Boosted German national identity.","Romanticism feeding nationalism.","book",True),
T("wordsworth","William Wordsworth","English romantic poet of nature.","With Coleridge: Lyrical Ballads.","Influenced by Rousseau.","Found the sacred in nature.","English nature poet, not a novelist or painter.","quill",True),
T("stael","Germaine de Stael","French writer (1766-1817).","Banished from Paris by Napoleon.","Loved German enthusiasm over classical rules.","On Germany (1810); argued for women's equal rights.","Brought German romanticism to France.","book",True),
T("hugo","Victor Hugo","French romantic novelist.","Hunchback of Notre Dame (1831).","Loved exotic historical settings.","Went from conservative to liberal.","Tied literary freedom to political liberty.","book",True),
T("delacroix","Eugene Delacroix","French romantic painter.","Delacroix.","Drawn to exotic, dramatic subjects.","Painted the Greek struggle (Massacre at Chios).","Romantic art supporting national causes.","star",True),
T("beethoven","Ludwig van Beethoven","First great romantic composer.","Beethoven (1770-1827).","Used dramatic contrasts of theme and tone.","Kept composing after going deaf.","Music example of romanticism.","star",True),
T("ypsilanti","Alexander Ypsilanti","Leader of the 1821 Greek revolt.","Greek patriot, general in the Russian army.","Greek national feeling.","Revolt grew into a war for independence.","Greek leader, not Belgian or Polish.","flag",True),
T("greece","Greek independence","National revolt against the Ottomans (1821-1830).","Greeks; then Britain, France, Russia.","Language, Orthodox faith, romantic love of ancient Greece.","Navarino (1827); independent 1830; German prince as king.","A national revolt the conservative powers ended up backing.","flag",True),
T("charles10","Charles X","Reactionary French king (1824-1830).","Opposed by the deputies.","Wanted the old order back.","July 1830: scrapped the Charter, limited voting; overthrown.","Cause of the 1830 revolution.","crown",True),
T("algeria","Conquest of Algeria","1830 French invasion of Algeria.","France vs Algerians.","Charles X sought popularity.","Algiers fell fast; fighting lasted to 1847.","Rebirth of French colonial expansion.","cannon",True),
T("louisph","Louis Philippe","King of France 1830-1848.","Put in by the upper middle class.","Replaced Charles X.","Accepted the Charter; refused reform; abdicated Feb. 1848.","Narrow middle-class rule: little changed.","crown",True),
T("corn","Corn Laws","1815 British ban on foreign grain unless prices rose high.","Landed aristocracy vs workers and middle class.","Landlords protected their profits.","Repealed in 1846 by Tory Robert Peel.","Symbol of class conflict.","money",True),
T("peterloo","Peterloo","Troops attacked a reform protest in Manchester.","Army vs protesters.","Anger at the Corn Laws.","Showed the government's hostility to reform.","British repression, not a revolution.","swords",True),
T("reform32","Reform Bill of 1832","British law widening the vote.","Whigs; the middle class.","Middle class wanted power matching its wealth.","Voters up about 50%; seats to industrial towns; rotten boroughs cut; Commons over Lords.","Reform without revolution.","scroll",True),
T("anticorn","Anti-Corn Law League","Mass free-trade campaign (Manchester, 1839).","Manufacturers and urban allies.","Wanted cheaper food.","Corn Laws repealed 1846.","Mass politics in action.","coin",True),
T("tenhours","Ten Hours Act (1847)","Ten-hour workday for women and young factory workers.","Passed by the Tories.","Tories competed with the middle class for workers' support.","Aristocrat-middle class rivalry helped workers.","Tory, not Whig, reform.","factory",True),
T("famine","Great Famine","Irish potato blight and starvation (from 1845).","Catholic tenants, Protestant absentee landlords, British government.","Potato dependence, harsh tenancy, British inaction.","Mass death and emigration; lasting anti-British feeling.","Ireland did not share in British reform.","skull",True),
T("rev48","Revolutions of 1848","Wave of revolutions across Europe.","Workers, students, liberals, peasants vs monarchs.","Bad harvests, depression, refusal to reform.","Quick wins, then coalitions split; armies restored order.","Failed mainly from class and national splits.","fire",True),
T("workshops","National workshops","1848 Paris relief program.","Provisional government; unemployed workers.","Compromise on Blanc's idea of a right to work.","Grew to 120,000; closure set off the June Days.","Trigger of the June Days.","factory",True),
T("junedays","June Days","Paris workers' uprising, June 1848.","Workers vs army under General Cavaignac.","The workshops were closed.","Over 10,000 killed or injured; class hatred.","The class split in 1848 France.","swords",True),
T("louisnap","Louis Napoleon","Napoleon's nephew, elected president Dec. 1848.","Backed by voters wanting order.","Famous name; fear after the June Days.","Semi-authoritarian rule.","Elected, not crowned.","hat",True),
T("hungary","Hungarian revolution","1848 Magyar push for autonomy.","Magyars vs Habsburgs; Croats, Serbs, Romanians opposed Magyars.","Nationalism in a multi-ethnic empire.","Crushed by Russian troops in 1849.","Nationalisms clashing with each other.","flag",True),
T("francisj","Francis Joseph","Austrian emperor from Dec. 1848, age 18.","Backed by archduchess Sophia.","Conservatives replaced Ferdinand I.","Reaction triumphed in Austria.","Symbol of Habsburg recovery.","crown",True),
T("greater","Greater vs Lesser Germany","Rival unification plans at Frankfurt.","Frankfurt deputies, Austria, Prussia.","Greater = with Austria's German lands; Lesser = without Austria.","Austria refused, so Lesser chosen; Frederick William IV refused the crown.","Prussia refused, so unification failed in 1848.","flag",True),
]

FINAL_TOPICS = [
FT("vienna","Congress of Vienna and the balance of power","vienna"),
FT("metternich","Metternich, the Holy Alliance and repression","metternich"),
FT("liberalism","Liberalism and laissez faire","liberalism"),
FT("nationalism","Nationalism","nationalism"),
FT("socialism","Early socialism","socialism"),
FT("marx","Marx and Marxism","marx"),
FT("romanticism","The romantic movement","romanticism"),
FT("britain","Britain's reforms and the Irish Famine","reform32"),
FT("early","Challenges: South America, Greece, France 1830","greece"),
FT("rev48","The Revolutions of 1848","rev48"),
]

QUESTIONS = [
# --- Vienna ---
Q("vienna","Which states made up the Quadruple Alliance that defeated Napoleon?",
 "Russia, Prussia, Austria and Great Britain","Russia, Prussia, Austria and France","Austria, Prussia, Britain and Spain","Russia, Austria, Britain and the Netherlands",
 "The Quadruple Alliance was Russia, Prussia, Austria and Great Britain. France sent Talleyrand to Vienna but was the defeated power."),
Q("vienna","Which statement best describes how the Congress of Vienna treated defeated France?",
 "Little land lost, but an indemnity and occupation after the Hundred Days","It split France into smaller states so it could not threaten Europe","It took Alsace and the Rhineland and stripped France of all colonies","It restored France's 1812 borders in return for joining the Holy Alliance",
 "France lost little territory. After the Hundred Days it paid 700 million francs and hosted an occupation army for five years."),
Q("vienna","The guiding principle of the Vienna settlement was best described as",
 "a balance of power so no single state could dominate","collective intervention to crush every revolution in Europe","national self-determination for each people","free trade among the Great Powers",
 "The balance of power aimed to keep any one state or group of states from dominating. Intervention came later (Troppau)."),
Q("vienna","Which territorial change was part of the Vienna settlement?",
 "Austria took Lombardy and Venetia in northern Italy","Austria took Belgium and the southern German states as compensation","Prussia took a small Polish kingdom","Russia took Lombardy and Venetia",
 "Austria gave up Belgium and southern German lands but took Lombardy and Venetia. Russia got the Polish kingdom; Prussia got land in the west."),
Q("vienna","Why did the Vienna peacemakers treat France moderately?",
 "To avoid the resentment that could spark another war","Because France had supported Austria's war aims","Because Britain insisted France keep its colonial gains overseas","To reward Talleyrand for overthrowing Napoleon",
 "Their central aim was a peace that would not plant the seeds of another war, so they avoided a revenge-inducing punishment."),
Q("vienna","What did the Congress System do?",
 "Brought the Great Powers together regularly to settle crises","Sent joint armies to restore kings threatened by revolution","Created a customs union among the German states","Required the powers to grant written constitutions",
 "The Congress System was regular diplomacy among the powers. Sending troops against revolutions was the Troppau principle."),
M("vienna","Match each power to its gain or burden after 1815:",
 [("Great Britain","Kept colonies and strategic outposts"),("Austria","Took Lombardy and Venetia"),("Russia","Received a small Polish kingdom"),("France","Paid 700 million francs and hosted troops")],
 "Each winner got compensation; France paid an indemnity and housed an occupation army for five years."),
Q("vienna","Historians credit the Vienna settlement with which long-term result?",
 "About fifty years without a general European war","A permanent end to revolutions in Europe","The unification of Italy under Austria","Lasting democratic constitutions in most European states",
 "The balance of power and Congress System helped Europe avoid a general war for about fifty years, though revolts continued."),
Q("vienna","Who represented restored Bourbon France at the Congress of Vienna?",
 "Talleyrand","Metternich","Castlereagh","Louis Philippe",
 "Talleyrand represented France. Metternich was Austrian and Castlereagh British; Louis Philippe became king only in 1830."),
# --- Metternich ---
Q("metternich","Why did Metternich see liberalism and nationalism as a special threat to Austria?",
 "Austria was a multi-ethnic empire that nationalism could break apart","Austria's middle class was larger than any other in Europe","Austria depended on free trade with Britain","Austria had been occupied by Napoleon longer than any other state",
 "With many peoples and languages, Austria could be torn apart if each nationality demanded its own state."),
Q("metternich","Which states formed the Holy Alliance of 1815?",
 "Austria, Prussia and Russia","Austria, Prussia and Great Britain","Russia, Austria and France","Prussia, Russia and Great Britain",
 "The Holy Alliance was Austria, Prussia and Russia, proposed by Alexander I. Britain stayed out."),
Q("metternich","The principle of intervention announced at Troppau in 1820 held that",
 "Great Powers could intervene to save monarchies facing revolution","the Great Powers should meet regularly to resolve disputes","no single power should be allowed to dominate Europe","the German states should censor universities and the press",
 "Troppau allowed intervention against revolutions. Regular meetings = Congress System; no domination = balance of power; censorship = Karlsbad."),
Q("metternich","How was the Troppau principle carried out in the early 1820s?",
 "Austria restored the king of Naples, and France restored Spain's king","Austria restored Spain's king, and France restored the king of Naples and Sicily","Russia restored the king of Naples, and Austria restored Spain's king","Prussia restored Spain's king, and Russia crushed Naples",
 "Austrian troops restored Ferdinand I in Naples (1821); a French army restored the Spanish king (1823)."),
Q("metternich","The Karlsbad Decrees of 1819 applied to",
 "the German Confederation","the Austrian Empire's Italian lands","the Russian Empire","the restored French monarchy",
 "Metternich pushed the Karlsbad Decrees through the German Confederation to stop liberal and nationalist agitation."),
Q("metternich","Which measure was part of the Karlsbad Decrees?",
 "Police watch over universities and censorship of the press","Repeal of serfdom in the German states","A ban on cheap foreign grain imports into all the German states","An army sent to restore the king of Naples",
 "Karlsbad outlawed liberal groups, censored the press, policed universities and set up spies. Naples was Troppau."),
M("metternich","Match each act of repression to where it happened:",
 [("Karlsbad Decrees","German Confederation"),("Troppau intervention, 1821","Naples"),("French army, 1823","Spain"),("Decembrist revolt crushed","Russia")],
 "Karlsbad = German states; Austria went to Naples; France restored Spain's king; Nicholas I crushed the Decembrists."),
Q("metternich","Who first proposed the Holy Alliance?",
 "Alexander I of Russia","Metternich of Austria","Frederick William of Prussia","Castlereagh of Britain",
 "Russia's Alexander I proposed it; Metternich became its leading enforcer."),
Q("metternich","Which best describes Metternich's political philosophy?",
 "Conservatism: defend monarchy, nobility and church","Liberalism: constitutions with voting limited by property","Romanticism: free emotion and national folk culture","Republicanism: rule by elected officials without a king",
 "Metternich was the leading conservative, defending tradition against liberals and nationalists."),
# --- Liberalism ---
Q("liberalism","Early nineteenth-century liberals typically favored",
 "representative government with voting limited to property owners","universal male suffrage, won through armed revolution if necessary","absolute monarchy guided by enlightened ministers","government ownership of key industries",
 "Liberals wanted representative government but tied voting to property. Universal male suffrage was the republicans' demand."),
Q("liberalism","What most clearly separated republicans from liberals in this era?",
 "Republicans wanted all men to vote and were readier to use violence","Republicans wanted laissez faire while liberals wanted protective tariffs","Republicans defended the church while liberals opposed it","Republicans wanted a strong king while liberals wanted none",
 "Both wanted rights, but republicans pushed for universal male suffrage and accepted violence more readily."),
Q("liberalism","Laissez-faire liberalism drew on the ideas of",
 "Adam Smith, who argued against mercantilism","Louis Blanc, who wanted state workshops","Saint-Simon, who wanted planned cooperative communities","Metternich, who wanted a stable order",
 "Laissez faire came from Adam Smith (1776), who opposed mercantilist regulation."),
Q("liberalism","How did British factory owners use laissez-faire ideas in the 1820s?",
 "To justify outlawing unions as interference with competition","To demand tariffs protecting British textiles from foreign competition","To call for a ten-hour limit on the workday","To argue for government-funded workshops",
 "Unions were outlawed because they supposedly interfered with free competition. The Ten Hours Act and workshops were the opposite."),
Q("liberalism","Liberalism became most closely tied to which group?",
 "The middle class and business owners","The landed aristocracy","The industrial working class in the cities","The peasantry",
 "Over time liberalism became linked to middle-class and business interests, which is why socialists attacked it."),
Q("liberalism","Which set of demands best fits liberalism?",
 "Equality before the law, free press and speech, representative government","Equality before the law, free press, state ownership of property","Free press, an established church, and rule by the nobility","Free speech, universal male suffrage, and the abolition of the state itself",
 "Liberalism = liberty and equality under representative government. State ownership = socialism; abolishing the state = Proudhon."),
# --- Nationalism ---
Q("nationalism","Nationalists defined a 'people' mainly by",
 "a shared language, history and culture","a shared religion and loyalty to one ruling dynasty","a shared economic class","shared membership in a city-state",
 "Nationalism held that a people shared language, history and culture and so deserved its own state."),
Q("nationalism","In the Austrian, Russian and Ottoman Empires, nationalism mainly worked to",
 "pull the empires apart","unify small states into one nation","strengthen loyalty to the emperor","spread laissez-faire economics",
 "In multi-ethnic empires nationalism pulled minorities away. In Italy and Germany it pushed unification."),
Q("nationalism","How did nationalism differ in Italy and the German states from in the Austrian Empire?",
 "It aimed to unify small states, not break up a big one","It was led by peasants rather than the middle class","It aimed at restoring the Holy Roman Empire","It rejected liberal ideas entirely",
 "In Italy and Germany nationalism meant unification; in empires it meant breaking away."),
Q("nationalism","Before 1850, most nationalists were also",
 "liberals or radical republicans","conservatives loyal to Metternich","utopian socialists","supporters of absolute monarchy",
 "Early nationalism was seen as progressive and was usually linked with liberalism or republicanism."),
Q("nationalism","Which factor helped spread nationalism in the early 1800s?",
 "Rising literacy, a mass press, public schools and conscript armies","The Karlsbad Decrees' official support for student and liberal groups","The Congress System's support for new nations","Laissez-faire limits on state bureaucracy",
 "Literacy, the press, bureaucracies, schools and conscription built a shared national culture. Karlsbad suppressed students."),
Q("nationalism","Which example shows romanticism feeding nationalism?",
 "The Brothers Grimm collecting German folktales","Robert Owen founding model communities","Peel repealing the Corn Laws","Metternich pushing the Karlsbad Decrees through the Confederation",
 "The Grimms preserved German folk culture, boosting national identity."),
# --- Socialism ---
Q("socialism","Early socialists blamed which forces for social breakdown?",
 "Industrialization and laissez faire, which bred selfish individualism","Romanticism, which weakened respect for reason","The Congress System, which blocked national unity across the continent","The decline of the guilds after the Black Death",
 "Socialists said industrialization plus laissez faire created inequality and selfish individualism."),
Q("socialism","Which three ideas were central to early socialism?",
 "Economic planning, social equality, state regulation of property","Free trade, social equality, limits on state power","Economic planning, an established church, and rule by trained experts","Free markets, property voting rules, national unity",
 "Socialism stressed planning, equality and government regulation of property."),
Q("socialism","What did Louis Blanc propose in The Organization of Work?",
 "Win the vote, take over the state peacefully, and fund workshops","Abolish the state entirely and organize loose workers' associations","Overthrow the bourgeoisie in a violent class revolution","Build model factory communities run by kind owners",
 "Blanc wanted a peaceful takeover and government-funded workshops. Abolishing the state = Proudhon; violent revolution = Marx; model communities = Owen."),
Q("socialism","Which thinker declared 'property is theft' and wanted to abolish the state?",
 "Pierre-Joseph Proudhon","Louis Blanc","Karl Marx","Count Henri de Saint-Simon",
 "Proudhon wrote What Is Property? (1840). Blanc wanted to take over the state, not abolish it."),
Q("socialism","Robert Owen is best described as",
 "a British factory owner who built model communities","a French journalist who called for a guaranteed right to work","a German thinker who predicted class revolution","a French count who wrote What Is Property?",
 "Owen was a British utopian socialist and factory owner who also promoted unions."),
M("socialism","Match each socialist to his idea:",
 [("Louis Blanc","State-funded workshops and a right to work"),("Proudhon","Property is theft; abolish the state"),("Robert Owen","Model communities built by a factory owner"),("Karl Marx","Class struggle ending in violent revolution")],
 "These four are easy to blur. Blanc = workshops; Proudhon = abolish the state; Owen = model communities; Marx = class revolution."),
Q("socialism","Socialism first took root among workers in which country?",
 "France","Britain","Prussia","Austria",
 "The text says socialism first took hold among French workers in the 1830s and 1840s."),
Q("socialism","Why did Marx call the earlier socialists 'utopian'?",
 "Their plans were ideal schemes not based on laws of history","They wanted to restore the medieval guilds and their old privileges","They rejected the idea of equality","They supported laissez-faire capitalism",
 "Marx called his own version 'scientific' because he said it rested on laws of history."),
# --- Marx ---
Q("marx","According to Marx, what drives history?",
 "Class struggle","Competition among nations","The balance of power","Religious reform",
 "Marx argued that history is driven by struggle between classes."),
Q("marx","In Marx's theory, the bourgeoisie earns profit by",
 "keeping the surplus value produced by workers' labor","collecting rents from peasants who farm on large landed estates","charging high tariffs on imported grain","borrowing from the state at low interest",
 "Marx said the bourgeoisie kept 'surplus value' from the proletariat's labor."),
Q("marx","Marx predicted that the proletariat would",
 "grow poorer and violently overthrow the bourgeoisie","grow richer and join the middle class through reform","win the vote and take over the state peacefully","form loose associations after abolishing the state",
 "Marx predicted violent revolution. Peaceful takeover = Blanc; abolishing the state = Proudhon."),
Q("marx","Marx said the coming proletarian revolution would repeat an earlier pattern in which",
 "the bourgeoisie had overthrown the feudal aristocracy","the landed aristocracy had overthrown the absolute kings","the peasants had overthrown the church","the monarchs had overthrown the nobility",
 "He saw the bourgeoisie's earlier victory over the feudal aristocracy as the model for the next revolution."),
Q("marx","Which statement about The Communist Manifesto is accurate?",
 "It appeared in 1848, when communism was still tiny","It appeared in 1867 and set off the revolutions of 1848","It was written by Marx alone after he settled in Paris","It called for building model cooperative communities",
 "Marx and Engels published it in 1848. Capital came in 1867."),
Q("marx","Why did Marx call his ideas 'scientific socialism'?",
 "He claimed they were based on the laws of history","He drew directly on the experiments of Newton and Galileo","He tested them in model factory towns","He wanted scientists to run the economy",
 "He contrasted his historical laws with the utopians' dream schemes."),
M("marx","Match each Marxist term to its meaning:",
 [("Bourgeoisie","Owners of the means of production"),("Proletariat","Industrial working class"),("Surplus value","Value of labor kept as profit"),("Class struggle","Force that drives history")],
 "These are Marx's core terms."),
Q("marx","Who was Marx's collaborator on The Communist Manifesto?",
 "Friedrich Engels","Louis Blanc","Pierre-Joseph Proudhon","Robert Owen",
 "Engels was Marx's friend and co-author."),
# --- Romanticism ---
Q("romanticism","Romanticism was mainly a reaction against",
 "Enlightenment reason and classical rules","religious faith, mystery and the supernatural","nationalism and folk culture","emotion and individual expression",
 "Romantics rebelled against Enlightenment rationalism and classical order."),
Q("romanticism","Which set of values best fits romanticism?",
 "Emotion, imagination, nature and the past","Reason, order, restraint and progress","Emotion, order, industry and progress","Reason, nature, restraint and experimental science",
 "Romantics valued emotion, imagination, nature and history over reason and order."),
Q("romanticism","Which romantic is correctly matched to a work?",
 "Germaine de Stael: On Germany","Victor Hugo: Lyrical Ballads","William Wordsworth: Hunchback of Notre Dame","Eugene Delacroix: On Germany",
 "Stael wrote On Germany; Wordsworth wrote Lyrical Ballads; Hugo wrote The Hunchback of Notre Dame."),
M("romanticism","Match each romantic to the field or work he or she is known for:",
 [("Wordsworth","Nature poetry in Lyrical Ballads"),("Victor Hugo","The Hunchback of Notre Dame"),("Delacroix","Dramatic paintings of the Greek struggle"),("Germaine de Stael","On Germany, praising German enthusiasm")],
 "Wordsworth = poetry; Hugo = novel; Delacroix = painting; Stael = On Germany."),
Q("romanticism","How did romanticism connect to nationalism?",
 "It celebrated each people's history, folk songs and language","It argued that reason alone made nations strong and united","It praised multi-ethnic empires as natural","It rejected the study of history",
 "Romantics' love of the past and folk culture helped build national identities."),
Q("romanticism","Victor Hugo's political path is notable because he",
 "went from conservative to liberal","went from a young liberal to a cautious conservative","went from socialist to monarchist","stayed a loyal Bourbon royalist",
 "Hugo became liberal. Wordsworth took the opposite path, from young radical to cautious."),
Q("romanticism","Why was Beethoven a symbol of romantic music?",
 "He used dramatic contrasts and kept composing while deaf","He wrote strict, balanced music following classical rules closely","He set Enlightenment essays to music","He wrote the Revolutionary Etude for Poland",
 "Beethoven's emotional contrasts made him the first great romantic composer. Chopin wrote the Revolutionary Etude."),
Q("romanticism","Germaine de Stael's On Germany is best known for",
 "praising German enthusiasm over classical rules","praising French classicism over German culture","calling for German unification under Prussia","attacking romanticism as irrational",
 "Stael brought German romanticism to France; she also argued for women's equal rights."),
# --- Early challenges ---
Q("early","Who led the South American independence movements?",
 "Creoles, people of Spanish descent born in the Americas","Peninsulares, people born in Spain who ran the colonial government","Caudillos, military strongmen from the Spanish army","Enslaved Africans inspired by the Haitian revolt",
 "Creoles led them, resenting the Spain-born peninsulares. Caudillos took power afterward."),
Q("early","What weakened Spain's grip on its colonies and sparked the revolts?",
 "Napoleon's occupation of Spain in 1808","The Congress of Vienna's transfer of Spain's colonies","The French army that restored Spain's king in 1823","A British blockade of Spanish ports",
 "Napoleon's occupation of Spain weakened the crown and opened the way for revolts."),
Q("early","Why did the new South American liberal republics often fall to caudillos?",
 "Most people had no experience with constitutional rule","The Holy Alliance invaded to restore the Spanish king's authority","Creoles chose to restore the Spanish monarchy","Universal suffrage put radicals in power",
 "Constitutions were hard to apply, and strongmen took control."),
Q("early","Why is Greek independence an exception among the revolts of the 1820s?",
 "Conservative powers ended up backing a national revolt","It was crushed quickly by Austrian troops under the Troppau principle","It was the only revolt led by workers","It created a democratic republic",
 "Britain, France and Russia ended up fighting for the Greeks, so nationalism won."),
Q("early","Which powers defeated the Ottoman fleet at Navarino in 1827?",
 "Britain, France and Russia","Austria, Prussia and Russia","Britain, Austria and Prussia","France, Austria and Spain",
 "Britain, France and Russia won at Navarino. Austria, Prussia and Russia = the Holy Alliance."),
Q("early","Which factor helped win European support for the Greek revolt?",
 "Romantic sympathy for ancient Greek culture","The Greeks' acceptance of laissez faire","Metternich's open support for national revolts against empires","Greek support for the Holy Alliance",
 "Romantics loved ancient Greece; Byron even joined the cause."),
Q("early","What triggered the French revolution of July 1830?",
 "Charles X scrapped the Charter and limited voting","Louis Philippe refused to widen the vote","The government closed the national workshops","France lost the war in Algeria",
 "Charles X's July 1830 moves set off three days of fighting. Refusal of reform and the workshops belong to 1848."),
Q("early","What was the result of the 1830 revolution in France?",
 "Louis Philippe became king, but little really changed","France became a republic with universal male suffrage and no king","Charles X was restored by Austrian troops","Louis Napoleon became president",
 "The upper middle class put Louis Philippe on the throne; republicans and the poor felt cheated."),
Q("early","Why did Charles X invade Algeria in 1830?",
 "To win nationalist popularity at home","To restore Spain's king","To support Greek independence","To gain raw cotton for French textile factories",
 "Blocked by the deputies, he sought popularity; it began a new era of French colonial expansion."),
M("early","Match each 1820s-1830 challenge to its result:",
 [("Greek revolt","Independence backed by Britain, France and Russia"),("Belgian revolt","Independence from the Dutch king"),("Polish revolt","Crushed by the Russian army"),("South American revolts","New republics that fell to caudillos")],
 "Greece and Belgium won; Poland lost; South America won independence but not stable liberal rule."),
# --- Britain ---
Q("britain","The 1815 Corn Laws mainly benefited",
 "landowning aristocrats, by keeping grain prices high","factory owners, by lowering the bread costs of their workers","industrial workers, by protecting farm jobs","Irish tenants, by protecting their crops",
 "The Corn Laws banned cheap foreign grain, protecting landlords' profits and making bread expensive."),
Q("britain","Which statement about the Reform Bill of 1832 is accurate?",
 "It raised male voters about 50% and gave towns seats","It gave the vote to all adult men in Britain","It repealed the Corn Laws and set up free trade","It limited factory work to ten hours a day",
 "The Reform Bill widened the vote and cut rotten boroughs. Repeal came in 1846; the Ten Hours Act in 1847."),
Q("britain","Who repealed the Corn Laws in 1846?",
 "Tory prime minister Robert Peel","The Whig ministry that passed the Reform Bill","The Anti-Corn Law League by referendum","The House of Lords against the Commons",
 "Peel, a Tory, joined the Whigs to repeal them as the Irish famine loomed."),
Q("britain","The Ten Hours Act of 1847 is significant because it",
 "was a Tory bid for workers' support against the middle class","was passed by Whigs who believed in laissez faire","was forced on Britain by Chartist revolution","applied to adult men in all industries",
 "Tories passed it for women and young workers; rivalry between aristocrats and the middle class helped workers."),
Q("britain","What was Peterloo?",
 "Troops attacking a reform protest in Manchester","A British victory that ended the Napoleonic Wars","A riot that forced repeal of the Corn Laws","A Whig election victory that passed the Reform Bill",
 "At Peterloo soldiers attacked protesters, showing the government's hostility to reform."),
Q("britain","Which best explains why Britain avoided revolution in this era?",
 "Competing aristocratic and middle-class elites passed gradual reforms","Metternich's police agents suppressed British radicals and unions","Britain had no industrial working class yet","The monarchy ruled without Parliament",
 "Rivalry between Whigs, Tories and the middle class produced reform without revolution."),
M("britain","Match each British measure to what it did:",
 [("Corn Laws (1815)","Banned foreign grain unless prices rose high"),("Reform Bill (1832)","Widened the vote and cut rotten boroughs"),("Repeal (1846)","Opened Britain to free trade in grain"),("Ten Hours Act (1847)","Limited the workday for women and youths")],
 "Know the order of these reforms and what each changed."),
Q("britain","Why did the Great Famine deepen anti-British feeling in Ireland?",
 "British inaction during mass starvation","British troops seized the potato harvest","Britain banned Irish emigration","Britain gave Irish land to Catholic farmers",
 "British inaction burned into Irish memory and fed later campaigns for home rule."),
Q("britain","Which describes Irish rural society before the famine?",
 "Catholic tenants renting from Protestant absentee landlords","Protestant tenants renting short-term from Catholic absentee landlords","Independent Catholic farmers owning their land","Tenants protected by long leases and fixed rents",
 "Tenants had short leases, rents set at will, and easy eviction."),
# --- 1848 ---
Q("rev48","Which conditions set the stage for the revolutions of 1848?",
 "Bad harvests, depression, unemployment, and governments refusing reform","Napoleon's return from exile and a new French invasion of the German states","Victory in Algeria and a boom in factory jobs","The repeal of the Corn Laws across the continent",
 "Economic crisis plus stubborn governments led to revolt."),
Q("rev48","The national workshops of 1848 in Paris were",
 "a relief program that grew to 120,000 workers","cooperative factories owned and managed by their own workers","model communities designed by Robert Owen","state arms factories for the National Guard",
 "They began as a compromise with Blanc's idea and became a huge public-works relief program."),
Q("rev48","What set off the June Days in Paris?",
 "The government's closing of the national workshops","Louis Philippe's refusal to widen the vote","The election of Louis Napoleon as president of the republic","Austrian troops entering France",
 "The conservative assembly closed the workshops on June 22; workers rose up and were crushed."),
Q("rev48","Who crushed the June Days uprising?",
 "General Cavaignac and the republican army","Louis Napoleon and the Paris National Guard","Austrian troops sent by Metternich","Russian troops sent by Nicholas I",
 "Cavaignac led the army; over 10,000 were killed or injured."),
Q("rev48","Why did many French voters choose Louis Napoleon in December 1848?",
 "His famous name and their desire for order","His promise to restore the workshops","His support from Louis Blanc and the socialists","His leadership of the June Days uprising",
 "After the June Days, voters wanted order; he soon built a semi-authoritarian regime."),
Q("rev48","Why did peasants in the Austrian Empire lose interest in revolution in 1848?",
 "Serfdom was abolished early on","The army gave them land taken from nobles","The Frankfurt Parliament promised them seats","They feared Russian invasion",
 "Once serfdom ended, peasants got what they wanted and dropped out."),
Q("rev48","How did nationalism weaken the Hungarian revolution?",
 "Croats, Serbs and Romanians opposed Magyar rule","Hungarians split over whether to join a Greater Germany","Czechs demanded Hungary rejoin Austria","Magyars refused to abolish serfdom",
 "Minorities in Hungary resisted the Magyars; the monarchy played groups against each other."),
Q("rev48","What finally crushed the Hungarian revolution?",
 "Russian troops sent by Nicholas I","An army raised by the Frankfurt Parliament","French troops under Cavaignac","A British naval blockade",
 "About 130,000 Russian troops invaded in 1849."),
Q("rev48","At Frankfurt, 'Lesser Germany' meant a united Germany that",
 "left out Austria","included Austria's German-speaking lands","left out Prussia","included Bohemia and Hungary",
 "Austria refused to give up its empire, so the parliament chose Lesser Germany."),
Q("rev48","Why did German unification fail in 1848?",
 "Frederick William IV refused the crown offered by the parliament","Austria accepted the crown but then lost a war to Prussia","The Frankfurt Parliament refused to write a constitution","Workers seized Frankfurt and declared a republic",
 "He contemptuously refused a crown from the people's parliament."),
Q("rev48","Which best explains the overall failure of the 1848 revolutions?",
 "Coalitions split along class and national lines, and armies recovered","Liberals and socialists stayed united but lacked weapons and trained soldiers","Britain and France intervened to save the monarchs","The revolutionaries refused to write any constitutions",
 "Quick victories were undone when workers, liberals and peasants split and nationalities clashed."),
Q("rev48","Which change did France's Second Republic make in 1848?",
 "Gave all adult men the vote and ended slavery in the colonies","Limited the vote to wealthy property owners, as under Louis Philippe","Restored the Bourbons under a new Charter","Banned socialist newspapers and clubs",
 "The provisional republic introduced universal male suffrage and freed slaves in the colonies."),
M("rev48","Match each 1848 figure to the role he played:",
 [("Louis Philippe","King who abdicated in February"),("Cavaignac","General who crushed the June Days"),("Francis Joseph","Became Austrian emperor at 18"),("Frederick William IV","Refused the Frankfurt crown")],
 "Know who did what in each country."),
Q("rev48","Which happened in the Austrian Empire in March 1848?",
 "Metternich fled to London","Francis Joseph was crowned emperor","Russian troops entered Hungary","Prague was bombarded by the army",
 "Metternich fled in March; Prague, Vienna and Hungary were crushed later in 1848-1849."),
M("rev48","Match each 1848 revolt to how it ended:",
 [("Paris, June Days","Crushed by Cavaignac's army"),("Vienna","Retaken by the army with artillery"),("Hungary","Crushed by Russian troops"),("Frankfurt Parliament","Dissolved by Prussian troops")],
 "Different endings, same pattern: armies and monarchs recovered."),
# --- mixed ---
Q("liberalism","Which pair of ideologies most directly clashed over government's role in the economy?",
 "Laissez-faire liberalism and socialism","Nationalism and romanticism","Conservatism and romanticism in the arts","Liberalism and nationalism",
 "Laissez faire said no interference; socialists wanted planning and regulation of property."),
Q("nationalism","Which development shows nationalism splitting a revolutionary movement in 1848?",
 "Czechs and Germans clashing in Bohemia","Peasants leaving after serfdom ended","Moderates closing the Paris workshops","Liberals choosing property-based voting",
 "Clashing nationalities divided revolutionaries; the other choices are class splits."),
Q("metternich","What happened to the Decembrist officers who revolted in Russia in 1825?",
 "They were shot down; leaders hanged, others exiled","Nicholas I accepted their demand for a constitution","Austrian troops crushed them under Troppau","They fled to join the Greek revolt",
 "Russia crushed the revolt, showing repression was not limited to Austria."),
Q("vienna","Which is the key difference between the balance of power and the Troppau principle?",
 "One prevented domination; the other justified crushing revolts","One was British policy; the other was French policy","One divided Poland; the other unified Germany","One ended the Hundred Days; the other ended the Greek war",
 "Balance of power shaped the 1815 peace; Troppau (1820) licensed intervention against revolutions."),
Q("socialism","How did the 1848 national workshops connect to Louis Blanc's ideas?",
 "They were a watered-down version of his government-funded workshops","They followed Proudhon's plan to abolish the state","They put Marx's proletarian revolution into practice in Paris","They copied Owen's model communities in Britain",
 "Blanc wanted workshops and a right to work; the compromise was a relief program."),
Q("romanticism","Which painter is linked to romantic sympathy for the Greek revolt?",
 "Eugene Delacroix","William Wordsworth","Victor Hugo","Germaine de Stael",
 "Delacroix painted the Massacre at Chios."),
Q("britain","The Anti-Corn Law League is best described as",
 "a mass free-trade campaign founded in Manchester","a Tory group in Parliament defending landlords' grain profits","a workers' union outlawed under laissez faire","an Irish movement for home rule",
 "Manufacturers led a broad urban campaign for repeal and cheaper food."),
]

CH = dict(id=21, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
