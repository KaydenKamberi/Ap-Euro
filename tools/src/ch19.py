from lib import *

TITLE = "Revolutions in Politics (1775-1815)"
INTRO = "Enlightenment ideas plus huge war debts blew up into revolutions in North America, France and Haiti. France went from absolute monarchy to constitutional monarchy, to radical republic and Terror, to Napoleon's empire."

SECTIONS = [
S("Background and the American Revolution", "globe", """
- Shared causes: **Enlightenment** ideas of liberty and equality, **war debts** from the Seven Years' War, resentment of privilege.
- Britain taxed colonists to pay war costs; the **Stamp Act** set off riots and boycotts. Colonists saw their old self-government threatened.
- **Declaration of Independence** (1776). **France helped** the Americans to weaken Britain, deepening French debt.
- **Treaty of Paris (1783):** Britain recognized independence and gave up land to the **Mississippi**.
- Limits: no protection for Native Americans; women and enslaved people left unequal. The example **inspired France**.
"""),
S("The Estates General and National Assembly", "castle", """
- **Louis XVI** faced bankruptcy. A plan to **tax all landed property** was blocked by nobles and clergy, so he called the [[estatesgen|Estates General]] (1789), the first in **175 years**.
- The three [[estates|estates]]: **First** = clergy, **Second** = nobles, **Third** = everyone else (the vast majority).
- Voting **by estate** let the first two outvote the Third **two to one**.
- **Sieyes**, a priest, wrote "What Is the Third Estate?": the Third Estate **is** the nation.
- June 17: the Third Estate declared itself the [[natassembly|National Assembly]]. June 20: the **Tennis Court Oath**: no disbanding until France had a constitution.
"""),
S("1789: National Assembly, Bastille, Great Fear", "fire", """
- **July 14:** Parisians stormed the **Bastille**, symbol of royal tyranny.
- Summer: the [[greatfear|Great Fear]]: **peasants** attacked manor houses and burned records of feudal dues.
- **August 4:** the Assembly **abolished feudal privileges**, answering the Great Fear.
- **August 27:** the [[rights|Declaration of the Rights of Man and of the Citizen]]: liberty, equality before the law, popular sovereignty.
- **October 5:** poor Parisian **women marched to Versailles** and forced the royal family to Paris.
"""),
S("The constitutional monarchy, 1789-1791", "crown", """
- A **constitutional monarchy**: limited king, elected legislature; noble privileges gone; **church lands seized**.
- The [[civilconst|Civil Constitution of the Clergy]] (1790) put priests **under state control** and **split French Catholics**.
- [[gouges|Olympe de Gouges]] argued the rights of man must include **women**; women won no equal political rights.
- **Flight to Varennes** (June 1791): the king and queen were caught fleeing, destroying trust in the monarchy.
"""),
S("The radical turn: war and the second revolution", "swords", """
- War with **Austria and Prussia** (1792); defeats and fear of traitors radicalized Paris.
- **August 1792:** a crowd attacked the palace; the monarchy fell: the [[secondrev|second revolution]].
- The **National Convention** declared a **republic**; **Louis XVI executed** (January 1793).
- Many deputies were [[jacobins|Jacobins]], a radical political club. The Convention split: the radical [[mountain|Mountain]] vs. the more moderate [[girondists|Girondists]].
- 1793: war also with Britain, the Dutch Republic and Spain.
"""),
S("The Reign of Terror", "skull", """
- The Mountain and the **Committee of Public Safety**, led by [[robespierre|Robespierre]], took power.
- The [[sans|sans-culottes]] (Paris laboring poor) pushed for **price controls** and harsh measures.
- **Planned economy** plus a mass army, the [[levee|levee en masse]]: the war turned in France's favor.
- The [[terror|Reign of Terror]] (1793-1794): about **40,000** executed or died in prison; the guillotine its symbol.
- **July 1794:** Robespierre guillotined. The [[thermidor|Thermidorian reaction]] ended radicalism; the **Directory**, a **five-man executive**, followed.
"""),
S("Napoleon takes power", "crown", """
- [[napoleon|Napoleon]] overthrew the Directory (**1799**, coup of Brumaire) and became **first consul**, confirmed by a national vote.
- [[concordat|Concordat]] (1801): Catholics could worship freely, but **the state nominated bishops and paid clergy**.
- Invited **emigres** home.
- [[code|Napoleonic Code]] (1804): **legal equality for men**, protected property, ended feudal privilege, but **restored husbands' and fathers' authority** over women and children.
- **Crowned himself emperor** (1804); new nobility based on talent.
"""),
S("The Grand Empire and its fall", "cannon", """
- The [[grandempire|Grand Empire]]: France, dependent states and allies. After crushing **Prussia** (Jena, 1806) he reorganized the German states.
- [[continental|Continental System]]: a ban on trade between **Britain** and the Continent, to ruin Britain's economy. It **backfired**.
- **Spain:** occupation sparked fierce **guerrilla** resistance (Goya's Third of May).
- **Russia (1812):** Russia broke with the System; Napoleon reached **Moscow**, then a disastrous retreat.
- Exiled to **Elba**; escaped for the **Hundred Days**; beaten at **Waterloo (1815)**; exiled to **St. Helena**.
- Legacy: spread **legal equality and nationalism**, including nationalism **against France**.
"""),
S("The Haitian Revolution", "heart", """
- **Saint-Domingue**: the richest Caribbean colony; white planters, **free people of color**, and about 500,000 enslaved people.
- The rights of man inspired first **free people of color**, then **enslaved people** (revolt from **1791**).
- [[louverture|Toussaint L'Ouverture]], a former slave, became its military and political leader.
- **Napoleon tried to restore slavery**; L'Ouverture was captured and died in a French prison; L'Ouverture's lieutenant **Dessalines** led the final victory.
- **Haiti independent (1804)**: the first Black republic and the **only successful slave revolt** in history.
"""),
]

TERMS = [
T("estatesgen","Estates General","France's assembly of the three estates.","Called by Louis XVI in 1789.","Bankruptcy; nobles and clergy blocked new taxes.","First meeting in 175 years; became the National Assembly.","Called to solve a money crisis.","castle",True),
T("estates","Estates","France's three legal orders.","First = clergy; Second = nobles; Third = everyone else.","Old social structure.","Third Estate outvoted 2-1 when voting by estate.","Know which estate is which.","crown",True),
T("natassembly","National Assembly","Body formed by the Third Estate (June 17, 1789).","Third Estate deputies, joined by some clergy and nobles.","Dispute over voting by estate.","Tennis Court Oath; wrote a constitution.","Third Estate claimed to be the nation (Sieyes).","scroll",True),
T("greatfear","Great Fear","Peasant uprisings in summer 1789.","French peasants.","Rumors and hatred of feudal dues.","Manors attacked; led to the August 4 abolition of feudal privileges.","Rural, peasant revolt, not Parisian.","fire",True),
T("rights","Declaration of the Rights of Man","August 27, 1789 statement of principles.","National Assembly.","Enlightenment ideas and the American example.","Liberty, equality before the law, popular sovereignty.","Excluded women; de Gouges answered it.","scroll",True),
T("civilconst","Civil Constitution of the Clergy","1790 law putting the church under state control.","National Assembly; French clergy.","State had seized church lands.","Divided Catholics; many turned against the Revolution.","Not the Concordat (Napoleon, 1801).","cross",True),
T("gouges","Olympe de Gouges","Writer who demanded rights for women.","De Gouges.","The Declaration ignored women.","Women still won no political equality.","Rights of man should include women.","quill",True),
T("secondrev","Second revolution","Fall of the monarchy, August 1792.","Paris crowds and radicals.","War defeats, fear of traitors, Varennes.","Convention, republic, king executed.","The radical turn.","fire",True),
T("jacobins","Jacobin Club","Radical political club.","Robespierre and many deputies.","Wanted a republic.","Both Mountain and Girondists were Jacobins.","The club, not a faction of the Convention.","hat",True),
T("girondists","Girondists","More moderate republican faction.","Convention deputies.","Clashed with the Mountain over radical policy.","Purged in 1793.","Moderate vs the Mountain.","scroll",True),
T("mountain","The Mountain","Radical Convention faction.","Robespierre.","Sat in the highest seats.","Led the Terror.","Radical vs the Girondists.","castle",True),
T("sans","Sans-culottes","Paris laboring poor.","Artisans, shopkeepers, workers.","Food prices and fear of counter-revolution.","Pushed for price controls and the Terror.","Urban, not peasant.","hat",True),
T("robespierre","Maximilien Robespierre","Leader of the Committee of Public Safety.","The Mountain.","Wanted to save the republic and create virtue.","Guillotined July 1794.","The face of the Terror.","skull",True),
T("levee","Levee en masse","Mass draft of the whole nation for war.","Committee of Public Safety.","Foreign war and invasion.","Huge army turned the war around.","Total war, nationalism.","swords",True),
T("terror","Reign of Terror","1793-1794 mass executions.","Committee of Public Safety, tribunals.","War and internal revolt.","About 40,000 dead; ended with Robespierre.","The radical peak.","skull",True),
T("thermidor","Thermidorian reaction","Retreat from radicalism after July 1794.","Moderates; the propertied.","Fear of Robespierre.","The Directory: a five-man executive.","Moderation, not restored monarchy.","scroll",True),
T("napoleon","Napoleon Bonaparte","General who took power in 1799.","Napoleon.","People wanted order after years of strife.","First consul, then emperor (1804).","Kept equality, ended liberty.","crown",True),
T("concordat","Concordat (1801)","Napoleon's deal with the pope.","Napoleon and Pope Pius VII.","Heal the religious split.","Free worship; state named bishops and paid clergy.","Made peace with the church but kept state control.","cross",True),
T("code","Napoleonic Code","Legal code of 1804.","Napoleon.","Uniform law.","Equality for men, property rights; women and children under male authority.","Equality for men, not women.","scroll",True),
T("grandempire","Grand Empire","French-ruled Europe under Napoleon.","France, dependents, allies.","Conquest.","Spread legal equality and nationalism.","Nationalism turned against France.","cannon",True),
T("continental","Continental System","Ban on trade between Britain and the Continent.","Napoleon vs Britain.","Ruin Britain's economy.","Backfired; Russia's break led to the 1812 invasion.","Economic war, not a military alliance.","ship",True),
T("louverture","Toussaint L'Ouverture","Former slave who led the Haitian Revolution.","With Dessalines.","Slaves claimed the rights of man.","Haiti independent 1804 (after his death).","Only successful slave revolt.","heart",True),
]

FINAL_TOPICS = [
FT("bg","Background and the American Revolution","estates"),
FT("ests","The Estates General and National Assembly","natassembly"),
FT("fr89","The events of 1789","greatfear"),
FT("const","The constitutional monarchy","civilconst"),
FT("conv","The radical turn and the second revolution","secondrev"),
FT("ter","The Reign of Terror and Thermidor","terror"),
FT("nap","Napoleon's rise and rule","napoleon"),
FT("emp","The Grand Empire and Napoleon's fall","grandempire"),
FT("hai","The Haitian Revolution","louverture"),
]

QUESTIONS = [
# bg
Q("bg","Which cause was shared by the American, French and Haitian revolutions?",
 "Enlightenment ideas of liberty and equality","A shared alliance against the Ottoman Empire","Protests against new taxes on stamped paper","Peasant revolts against feudal dues",
 "Enlightenment ideas plus war debts; the Stamp Act was only American."),
Q("bg","Why did Britain tax its American colonies after 1763?",
 "To help pay debts from the Seven Years' War","To punish them for helping France in the war","To fund the conquest of India","To pay for the Navigation Acts",
 "War debts drove the new taxes."),
Q("bg","Why did France help the Americans?",
 "To weaken Britain","To spread Catholicism","To win back Canada by treaty","To end slavery in the colonies",
 "Helping them also deepened France's debts."),
Q("bg","What did Britain give up in the 1783 Treaty of Paris?",
 "Its land between the Alleghenies and the Mississippi","Canada and its valuable Caribbean sugar islands","India and its trading posts","Louisiana and Florida",
 "It recognized independence and gave up that land."),
Q("bg","What did colonists protest most strongly with riots and boycotts?",
 "The Stamp Act","The Navigation Acts","The Tennis Court Oath","The Continental System",
 "They felt self-government was threatened."),
Q("bg","Which limit of the American Revolution does the textbook stress?",
 "It left women and enslaved people unequal","It kept the British king as the new nation's head of state","It gave voting rights only to Catholics","It restored noble privileges",
 "It also failed to protect Native Americans."),
# ests
Q("ests","Why did Louis XVI call the Estates General in 1789?",
 "Nobles and clergy blocked a tax on all landed property","Peasants demanded an end to feudal dues","Paris crowds stormed the Bastille","Austria and Prussia declared war on France and invaded it",
 "A financial crisis led him to call it."),
Q("ests","Who made up the Second Estate?",
 "The nobles","The clergy","The middle class","The peasants",
 "First = clergy; Second = nobles; Third = everyone else."),
Q("ests","Why did voting by estate anger the Third Estate?",
 "The first two estates could outvote it two to one","The Third Estate had no deputies at all in the assembly","The king cast the deciding vote","The clergy voted with the Third Estate",
 "So the Third Estate demanded joint voting."),
Q("ests","What did Sieyes argue in 'What Is the Third Estate?'",
 "The Third Estate was the nation","The clergy should lead the nation","The king should rule without the estates","The nobles deserved more votes",
 "It was the most influential pamphlet of 1789."),
Q("ests","What was the Tennis Court Oath?",
 "A pledge not to disband until France had a constitution","A pledge to defend the king against Paris","A pledge to abolish all feudal privileges at once in France","A pledge by the clergy to obey the state",
 "Sworn June 20, 1789."),
Q("ests","When the Third Estate declared itself the National Assembly, it claimed to",
 "represent the whole nation","represent only the middle class","replace the king as head of state","speak for the clergy and nobles",
 "Sieyes's idea put into action."),
M("ests","Match each estate or body to its members:",
 [("First Estate","Clergy"),("Second Estate","Nobles"),("Third Estate","Everyone else"),("National Assembly","Third Estate deputies claiming the nation")],
 "Easy to flip the first two."),
# fr89
Q("fr89","What was the Great Fear?",
 "Peasant attacks on manor houses and feudal records","The Paris crowd storming the Bastille prison in July","Mass executions under Robespierre","The women's march to Versailles",
 "It led to the August 4 abolition of feudal privileges."),
Q("fr89","What did the Assembly do on August 4, 1789?",
 "Abolished feudal privileges","Issued the Declaration of the Rights of Man","Declared France a republic","Seized church lands",
 "The Declaration came August 27; the republic in 1792."),
Q("fr89","Which principles did the Declaration of the Rights of Man proclaim?",
 "Liberty, equality before the law, popular sovereignty","Liberty, equality for women, and abolition of all slavery","Order, legal equality for men, protected property","Liberty, a right to work, price controls",
 "The third option sounds like the Napoleonic Code; the last like the sans-culottes."),
Q("fr89","What did the October 1789 march to Versailles achieve?",
 "Women forced the royal family to move to Paris","Women won the right to vote","Peasants burned the king's palace","Soldiers freed the political prisoners held in the Bastille",
 "Poor Parisian women led it."),
Q("fr89","Why did Parisians storm the Bastille?",
 "It was a royal prison and symbol of tyranny","It held the king and queen after Varennes","It was the meeting hall of the Estates General","It stored grain hoarded by nobles",
 "July 14, 1789."),
M("fr89","Match each 1789 event to who carried it out:",
 [("Storming of the Bastille","Paris crowds"),("Great Fear","Peasants"),("March to Versailles","Poor Parisian women"),("Tennis Court Oath","Third Estate deputies")],
 "Different groups drove different events."),
# const
Q("const","What did the Civil Constitution of the Clergy do?",
 "Put priests under state control, splitting Catholics","Let Catholics worship freely under the pope's full authority","Restored church lands seized in 1789","Made Protestantism the state religion",
 "Free worship plus state-named bishops = Napoleon's Concordat."),
Q("const","What did Olympe de Gouges argue?",
 "The rights of man should include women","Women should stay in the home","The king should rule without limits from any assembly","The clergy should keep its lands",
 "Women gained no equal political rights."),
Q("const","Why was the flight to Varennes so damaging?",
 "It destroyed trust in the king","It started a war with Britain and Spain","It caused the Great Fear","It ended the Terror",
 "The king and queen were caught fleeing."),
Q("const","What kind of government did the Assembly create by 1791?",
 "A constitutional monarchy with an elected legislature","A republic led by a five-man Directory","An absolute monarchy with new tax powers","A republic run by the Committee of Public Safety and Robespierre",
 "The republic came after 1792."),
Q("const","Which is the key difference between the Civil Constitution (1790) and the Concordat (1801)?",
 "The Concordat restored free worship while keeping state control","The Concordat abolished the church's official role in French life","The Civil Constitution was made with the pope","The Civil Constitution returned church lands",
 "Both kept state control; the Concordat made peace with the pope."),
# conv
Q("conv","What was the 'second revolution' of August 1792?",
 "The fall of the monarchy after a crowd attacked the palace","The Third Estate's break from the Estates General at Versailles","The overthrow of Robespierre","Napoleon's coup against the Directory",
 "It led to the Convention and the republic."),
Q("conv","What pushed the Revolution toward radicalism in 1792?",
 "War with Austria and Prussia and fear of traitors","Napoleon's early victories over Austria in northern Italy","The Concordat with the pope","Britain's Continental System",
 "Defeats and suspicion radicalized Paris."),
Q("conv","How did the Mountain differ from the Girondists?",
 "The Mountain was more radical","The Mountain was royalist","The Girondists ran the Terror","The Girondists opposed any republic",
 "Both were Jacobin republicans; the Mountain led the Terror."),
Q("conv","What happened to Louis XVI in January 1793?",
 "He was executed","He was exiled to Elba","He fled to Varennes","He was restored to power",
 "The Convention tried and executed him."),
Q("conv","The Jacobin Club was",
 "a radical political club many deputies joined","the moderate republican faction of the National Convention","the Paris laboring poor","the king's council of nobles",
 "Both Mountain and Girondists came from it."),
M("conv","Match each group to its description:",
 [("Jacobins","Radical political club"),("The Mountain","Radical Convention faction"),("Girondists","More moderate Convention faction"),("Sans-culottes","Paris laboring poor")],
 "The classic group mix-up."),
Q("conv","Which body declared France a republic?",
 "The National Convention","The National Assembly","The Estates General","The Directory",
 "Elected after August 1792."),
# terror
Q("ter","Which best describes the Thermidorian reaction?",
 "A retreat from radicalism after Robespierre's fall","A return of the Bourbon monarchy after the Terror","A peasant revolt against the Directory","A radical push for price controls",
 "Moderates created the Directory."),
Q("ter","Who led the Committee of Public Safety?",
 "Robespierre","Sieyes","Napoleon","the Marquis de Lafayette",
 "Robespierre led the Terror."),
Q("ter","What did the sans-culottes demand?",
 "Price controls and harsh measures against enemies","An end to the remaining feudal dues owed in the countryside","A constitutional monarchy","A return of church lands",
 "Feudal dues were a peasant demand."),
Q("ter","What was the levee en masse?",
 "A mass draft of the whole nation for war","A tax on all landed property","A peasant attack on manor houses and feudal records","A ban on trade with Britain",
 "It helped turn the war around."),
Q("ter","Roughly how many people were executed or died in prison during the Terror?",
 "About 40,000","About 4,000","About 400,000","About 4 million",
 "About 40,000."),
Q("ter","What ended the Reign of Terror?",
 "Robespierre's own execution in July 1794","Napoleon's coup in 1799","The king's return from Varennes","Britain's defeat of the French navy at sea",
 "The Thermidorian reaction followed."),
Q("ter","The Directory was",
 "a five-man executive set up after the Terror","the committee that ran the Terror","Napoleon's council of advisers as first consul","the king's ministry in 1791",
 "Designed to prevent another dictator."),
Q("ter","How did the radical government turn the war in France's favor?",
 "A planned economy and a mass army","An alliance with Britain","The Concordat with the pope","A truce with Austria",
 "Planned economy plus levee en masse."),
M("ter","Match each phase to its government:",
 [("1789-1791","Constitutional monarchy"),("1793-1794","Committee of Public Safety"),("After Thermidor","The Directory"),("1799-1804","Napoleon as first consul")],
 "Four governments in fifteen years."),
# napoleon
Q("nap","How did Napoleon take power in 1799?",
 "A coup against the Directory","An election as king","A victory over the Committee of Public Safety","A treaty with Austria",
 "He became first consul."),
Q("nap","The Concordat of 1801 gave",
 "Catholics free worship but the state power to name bishops","the pope power to name bishops and keep church lands","the state ownership of all churches and no pay at all for clergy","Protestants the status of an official state religion",
 "Peace with the church, under state control."),
Q("nap","The Napoleonic Code is best described as",
 "legal equality for men, with male authority over families","legal equality for men and women alike","restored noble privileges along with equal property rights for all","equal political rights for all citizens",
 "It restored husbands' and fathers' authority."),
Q("nap","Which revolutionary gain did Napoleon keep?",
 "Legal equality for men","Freedom of the press","Elected legislature with real power","Equal rights for women",
 "He kept equality, not liberty."),
Q("nap","How did Napoleon become emperor?",
 "He crowned himself in 1804","The pope chose him in the Concordat of 1801","The Convention elected him","He inherited the title",
 "He also created a new nobility of talent."),
Q("nap","Why did many French people accept Napoleon's rule?",
 "He promised order after years of strife","He restored the Bourbon king as a figurehead","He ended all wars at once","He gave women the vote",
 "A national vote approved his constitution."),
# empire
Q("emp","Which best explains why the Continental System backfired?",
 "The ban hurt Europe, and Russia's break led to 1812","Britain joined it and grew richer from French trade","Spain enforced it so well that Spanish trade collapsed","It forced Napoleon to restore slavery to raise money",
 "Russia's refusal to follow it led to the invasion."),
Q("emp","What was the Continental System?",
 "A ban on trade between Britain and the Continent","An alliance of Britain, Russia and Austria","Napoleon's reorganization of the German states after Jena","A plan to restore slavery in the colonies",
 "Meant to ruin Britain; it backfired."),
Q("emp","What led Napoleon to invade Russia in 1812?",
 "Russia refused to follow the Continental System","Russia invaded Prussia","Russia openly backed the Haitian Revolution against France","Russia restored the Bourbon king",
 "The invasion ended in disaster."),
Q("emp","Where did Napoleon face fierce guerrilla resistance?",
 "Spain","Prussia","Italy","Holland",
 "Goya painted it in The Third of May 1808."),
Q("emp","Where was Napoleon exiled after Waterloo?",
 "St. Helena","Elba","Corsica, his birthplace","Moscow",
 "Elba was the first exile, before the Hundred Days."),
Q("emp","What unintended effect did Napoleon's conquests have?",
 "They spread nationalism that turned against France","They restored old feudal privileges","They united Europe under French law and kept it united for good","They ended the slave trade",
 "Legal equality and nationalism spread."),
M("emp","Match each place to its role in Napoleon's fall:",
 [("Spain","Guerrilla war"),("Russia","Disastrous 1812 invasion"),("Elba","First exile"),("Waterloo","Final defeat in 1815")],
 "Steps to his downfall."),
Q("emp","Which battle crushed Prussia in 1806?",
 "Jena","Waterloo","Austerlitz","Moscow",
 "After Jena he reorganized the German states."),
# haiti
Q("hai","Which statement about Saint-Domingue before 1791 is accurate?",
 "It was the richest Caribbean colony, with 500,000 slaves","It was a poor colony that France planned to sell to Spain","It had already abolished slavery under Louis XVI","It was ruled by free people of color",
 "Its wealth and tensions made it explosive."),
Q("hai","Who led the Haitian Revolution?",
 "Toussaint L'Ouverture","Jean-Jacques Rousseau","Olympe de Gouges","Simon Bolivar of Venezuela",
 "His lieutenant Dessalines finished the fight."),
Q("hai","Which group in Saint-Domingue claimed the rights of man first?",
 "Free people of color","White planters","Enslaved people on sugar plantations","French soldiers",
 "Then enslaved people rose in 1791."),
Q("hai","Why did Haitians fight Napoleon's forces?",
 "Napoleon tried to restore slavery","Napoleon tried to free all slaves","Napoleon sold the colony to Britain","Napoleon wanted to make Haiti a kingdom",
 "Dessalines led them to victory."),
Q("hai","Why is the Haitian Revolution unique?",
 "It was the only successful slave revolt in history","It was the first revolution against Britain","It created the first constitutional monarchy in the Americas","It was led by white planters",
 "Haiti became the first Black republic (1804)."),
Q("hai","Who led Haiti's final victory over the French?",
 "Jean-Jacques Dessalines","Toussaint L'Ouverture","Napoleon Bonaparte","Maximilien Robespierre of the Mountain",
 "L'Ouverture died before independence."),
]

CH = dict(id=19, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
