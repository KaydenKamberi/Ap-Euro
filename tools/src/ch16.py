from lib import *

TITLE = "Toward a New Worldview (1540-1789)"
INTRO = "The Scientific Revolution replaced Aristotle's earth-centered universe with Newton's universe of laws. Then the Enlightenment asked: if reason can explain nature, can it fix society too?"

SECTIONS = [
S("The old view and natural philosophy", "book", """
- Before about 1540: **Aristotle** (adapted to Christianity) and **Ptolemy**: a **motionless earth at the center**, heavenly bodies moving in perfect circles.
- Scholars of nature called themselves [[natphil|natural philosophers]]; they leaned on ancient authority more than on testing.
- The Renaissance helped: revived ancient texts, funded research, encouraged realism in art.
"""),
S("Copernicus and Kepler", "globe", """
- **Copernicus** (Polish) worked on his idea for decades: On the Revolutions of the Heavenly Spheres. The the [[copernican|Copernican hypothesis]] put the **sun at the center**, but he kept **circular** orbits; earth spins and orbits. Published in **1543**, the year he died. The Church declared it false only in **1616**.
- **Tycho Brahe** gathered precise observations but did not draw the big conclusion himself.
- His assistant [[kepler|Kepler]] used that data: planets move in **ellipses**, not circles; **three laws of planetary motion** (first two in 1609), dropping the old epicycles.
"""),
S("Galileo and the experimental method", "star", """
- [[galileo|Galileo]] pioneered the [[expmethod|experimental method]]: **controlled experiments** instead of guessing.
- Formulated the **law of inertia**: a body in motion stays in motion unless something acts on it.
- Built a **telescope** (about 30x): mountains on the moon, **moons of Jupiter**, evidence for Copernicus.
- His 1632 **Dialogue on the Two Chief Systems of the World** openly favored Copernicus and angered the Church; under the **Inquisition** he was forced to **recant**.
"""),
S("Newton ties it together", "bulb", """
- [[newton|Isaac Newton]] (English) united **experiment and mathematics** in the **Principia**.
- **Three laws of motion** plus the [[gravity|law of universal gravitation]]: every object attracts every other object.
- One set of laws for **earth and sky**; ruled science until **Einstein** in the twentieth century.
- A devout (unorthodox) Christian, also fascinated by alchemy.
"""),
S("Bacon vs. Descartes: how to find truth", "brain", """
- **Francis Bacon** (English): [[empiricism|empiricism]]: gather facts by experience and experiment; reason **from particular to general (induction)**.
- **Rene Descartes** (French mathematician, analytic geometry): begin with **doubt**; reason **deductively** from first principles.
- [[dualism|Cartesian dualism]]: **mind** and **matter** are separate; matter is a machine in motion.
- The modern scientific method **combines** both.
- Also: **Vesalius** (human anatomy, 1543); **Harvey** (the heart pumps blood in circulation); England's **Royal Society**, which published results in the Philosophical Transactions.
"""),
S("The philosophes and Locke", "hat", """
- The [[enlightenment|Enlightenment]] applied [[rationalism|reason]] to society. Its two great inspirations: Newton's Principia and **Locke's Essay** (1690): all ideas come from **experience** (sensory impressions), not inborn ideas. **David Hume** went further: the mind is just a bundle of impressions.
- [[philosophes|Philosophes]]: French thinkers writing for educated elites (the "Republic of Letters"); **reformers, not revolutionaries**.
- [[montesquieu|Montesquieu]]: The Persian Letters (1721), the first major French Enlightenment work; studied how history and geography shape governments, and what **protects liberty from tyranny**.
- [[voltaire|Voltaire]]: wit against **religious intolerance** and cruelty; Candide mocked Leibniz's "best of all possible worlds." Partner **Emilie du Chatelet** translated Newton.
- [[rousseau|Rousseau]]: prized freedom but **attacked reason and civilization** as corrupting; his **general will** influenced the **American and French Revolutions**; rigid gender roles; foreshadowed romanticism.
- The philosophes mostly **ignored peasants and laborers**; the Encyclopedia even held mixed views on slavery.
- **Beccaria** (Italy): humane criminal justice. **Kant**: Germany's greatest philosopher.
"""),
S("How ideas spread: salons and the Encyclopedia", "coin", """
- [[salon|Salons]] (e.g., Madame Geoffrin's): regular gatherings in a wealthy host's drawing room, **often hosted by women**, mixing writers, nobles and officials.
- The [[publicsphere|public sphere]]: an idealized space where individuals debated public issues; **coffeehouses** spread news, and a "reading revolution" brought more people more books and papers.
- Elite women also shaped the [[rococo|rococo]] style: soft pastels, ornate interiors.
- The [[encyclopedia|Encyclopedia]] (Diderot and d'Alembert, 1751-1772): 72,000 articles by scientists, writers and skilled workers; survived opposition from the **French government and the Church**.
"""),
S("Enlightened absolutism and Poland", "crown", """
- [[enlabs|Enlightened absolutism]]: absolute monarchs used Enlightenment ideas to **strengthen their states**, keeping full power. Reforms stopped where they **threatened the nobles**.
- **Frederick the Great** (Prussia): seized **Silesia** from Maria Theresa (1740); condemned serfdom **in theory** but kept it; the Seven Years' War pushed him toward more humane policies; used [[cameralism|cameralism]], rational management of state resources.
- **Catherine the Great** (Russia), a German-born princess: courted the philosophes and began moderate reforms; after **Pugachev's rebellion** gave nobles total control of serfs and **expanded serfdom**.
- **Partition of Poland** (1772, 1793, 1795): **Russia, Prussia and Austria** divided it until it vanished.
- **Joseph II** (Austria, sole ruler from 1780): pushed sweeping change from above.
"""),
S("The Jewish Enlightenment", "star", """
- The [[haskalah|Haskalah]], led by Prussian philosopher [[mendelssohn|Moses Mendelssohn]]: reason can **strengthen** religion; a bridge from the ghetto to wider culture.
- **Frederick the Great** opposed general Jewish emancipation, even in "enlightened" Prussia.
- **Catherine the Great** created the **Pale of Settlement** (1791), limiting where most Jews could live.
"""),
]

TERMS = [
T("natphil","Natural philosophy","The old name for the study of nature.","Copernicus, Galileo, Newton called themselves natural philosophers.","Based on Aristotle's earth-centered universe.","Became modern science.","Earth at the center, perfect circles.","book",True),
T("copernican","Copernican hypothesis","Sun, not earth, at the center.","Nicolaus Copernicus (Polish).","Ptolemy's model was messy.","Published 1543; Church condemned it in 1616.","Sun-centered but still circular orbits.","globe",True),
T("kepler","Johannes Kepler","Astronomer who proved elliptical orbits.","Used Tycho Brahe's data.","Data didn't fit circles.","Three laws of planetary motion.","Ellipses: Kepler, not Copernicus or Galileo.","star",True),
T("galileo","Galileo Galilei","Italian scientist of experiments and the telescope.","Opposed by the Church.","Wanted to test ideas by experiment.","Law of inertia; forced to recant after the 1632 Dialogue.","Telescope plus Inquisition.","bulb",True),
T("expmethod","Experimental method","Testing ideas by controlled experiments.","Galileo.","Find what actually happens.","Foundation of modern science.","Galileo's method.","bulb",True),
T("newton","Isaac Newton","English scientist; author of the Principia.","Newton.","Wanted one set of laws for earth and sky.","Laws of motion and gravitation; ruled until Einstein.","The great synthesis.","star",True),
T("gravity","Law of universal gravitation","Every object attracts every other object.","Newton.","Explained orbits and falling objects.","Math basis for the universe.","Newton, not Kepler.","globe",True),
T("empiricism","Empiricism","Knowledge from experience; induction from particular to general.","Francis Bacon.","Against reliance on authority.","Half of the modern scientific method.","Bacon = induction; Descartes = deduction.","book",True),
T("dualism","Cartesian dualism","Mind and matter are separate.","Rene Descartes.","Doubt, then deduction from first principles.","Mechanistic view of nature.","Descartes also invented analytic geometry.","brain",True),
T("enlightenment","Enlightenment","18th-century use of reason to reform society.","The philosophes.","Inspired by Newton and Locke.","Spread reason, progress, tolerance.","Reform, not revolution, for most.","bulb",True),
T("rationalism","Rationalism","Reason as the main source of knowledge.","Enlightenment thinkers.","Faith in human reason.","Shaped the Enlightenment.","Rousseau rejected it.","brain",True),
T("philosophes","Philosophes","Leading French Enlightenment thinkers.","Voltaire, Montesquieu, Diderot, Rousseau.","Apply reason to improve society.","Wrote for educated elites; reformers.","Not aimed at peasants.","quill",True),
T("montesquieu","Montesquieu","French philosophe.","The Persian Letters (1721).","Wanted to know what protects liberty.","Governments shaped by history and geography.","Liberty vs tyranny.","scroll",True),
T("voltaire","Voltaire","Most famous philosophe (1694-1778).","Partner Emilie du Chatelet.","Hated religious intolerance and cruelty.","Candide mocked Leibniz.","Wit and tolerance; a reformer.","quill",True),
T("rousseau","Jean-Jacques Rousseau","Philosophe who attacked reason and civilization.","Rousseau.","Feared society corrupts people.","General will; influenced revolutions.","Foreshadowed romanticism; wanted rigid gender roles.","heart",True),
T("salon","Salon","Gatherings in a wealthy host's drawing room.","Often hosted by elite women.","Grew from earlier elite gatherings.","Spread Enlightenment ideas.","Women's key role.","castle",True),
T("publicsphere","Public sphere","Idealized space for public debate by individuals.","Readers, coffeehouse patrons.","Reading revolution, newspapers.","Shaped public opinion.","A concept, not a building.","coin",True),
T("rococo","Rococo","Style of pastels and ornate interiors.","Elite women patrons.","Salon society's taste.","Dominated 18th-century taste.","Soft and ornate, unlike baroque drama.","star",True),
T("encyclopedia","The Encyclopedia","Enlightenment reference work (1751-1772).","Diderot and d'Alembert.","Spread knowledge and reason.","72,000 articles; survived government and Church opposition.","Symbol of the Enlightenment.","book",True),
T("enlabs","Enlightened absolutism","Absolute rulers using Enlightenment ideas.","Frederick the Great, Catherine the Great, Joseph II.","Efficient, rational states.","Reforms stopped where nobles' power was threatened.","Stronger state, not limited power.","crown",True),
T("cameralism","Cameralism","German rational management of state resources.","Frederick the Great.","Rational, useful government.","Shaped Prussia.","German, not French.","scroll",True),
T("haskalah","Haskalah","The Jewish Enlightenment.","Moses Mendelssohn.","Blend Jewish life with reason.","More contact with Christian society.","Jewish, not Protestant, reform.","book",True),
T("mendelssohn","Moses Mendelssohn","Prussian Jewish philosopher (1729-1786).","Leader of the Haskalah.","Reason complements religion.","Bridge from the ghetto.","Reason strengthens faith.","quill",True),
]

FINAL_TOPICS = [
FT("sci","Old worldview and the Scientific Revolution","natphil"),
FT("coper","Copernicus and Kepler","copernican"),
FT("gal","Galileo and the experimental method","galileo"),
FT("new","Newton and universal gravitation","newton"),
FT("meth","Bacon, Descartes and the scientific method","empiricism"),
FT("phil","The philosophes: Locke, Montesquieu, Voltaire, Rousseau","philosophes"),
FT("inst","Salons, the public sphere and the Encyclopedia","salon"),
FT("abs","Enlightened absolutism and the partition of Poland","enlabs"),
FT("jew","The Haskalah and Moses Mendelssohn","haskalah"),
]

QUESTIONS = [
# sci
Q("sci","Before about 1540, most Europeans pictured the universe as",
 "a motionless earth at the center, with bodies moving in circles","a motionless sun at the center, with planets moving in circles","a motionless earth at the center, with planets moving in ellipses","a moving earth circling a sun fixed at the center of the stars",
 "The Aristotle-Ptolemy model: earth fixed at the center, perfect circles."),
Q("sci","Before the Scientific Revolution, people who studied nature called themselves",
 "natural philosophers","philosophes","empiricists and rationalists","cameralists",
 "Philosophes came later, in the Enlightenment."),
Q("sci","How did the Renaissance help bring about the Scientific Revolution?",
 "It revived ancient texts and funded research","It banned Aristotle from the universities","It replaced the Church with scientific academies","It proved the earth orbited the sun",
 "It also encouraged realism in art."),
Q("sci","Whose ideas, adapted to Christian theology, dominated thinking about nature before 1540?",
 "Aristotle and Ptolemy","Copernicus and his student Kepler","Bacon and Descartes","Plato and Galileo",
 "Aristotle's physics plus Ptolemy's astronomy."),
# coper
Q("coper","What did Copernicus propose?",
 "The sun is at the center, and the earth orbits it","The earth is at the center, and the sun orbits it yearly","Planets orbit the sun in ellipses, not circles","All objects in the universe attract one another",
 "Ellipses = Kepler; gravitation = Newton."),
Q("coper","Kepler's key discovery was that",
 "planets move in ellipses","planets move in perfect circles","the earth is at the center","Jupiter has moons",
 "Jupiter's moons = Galileo."),
Q("coper","Whose observations did Kepler use to prove his laws?",
 "Tycho Brahe's","Copernicus's own sky charts","Galileo's","Ptolemy's",
 "Brahe collected precise data; Kepler, his assistant, drew the conclusions."),
Q("coper","When did the Catholic Church officially declare Copernicus's theory false?",
 "1616, long after it was published","1543, the year it was published","1632, the year of Galileo's Dialogue","1687, when Newton's Principia appeared",
 "Copernicus published in 1543; the Church acted in 1616."),
M("coper","Match each scientist to his contribution:",
 [("Copernicus","Sun-centered universe"),("Kepler","Elliptical orbits"),("Galileo","Law of inertia and the telescope"),("Newton","Universal gravitation")],
 "The four giants are easy to mix up."),
Q("coper","Which statement about Tycho Brahe is accurate?",
 "He gathered precise data but drew no big conclusion","He proved that planets move in ellipses","He was forced by the Inquisition to recant","He published the sun-centered theory in 1543",
 "Kepler used Brahe's data."),
Q("coper","What was the main difference between Copernicus's and Kepler's models?",
 "Kepler replaced Copernicus's circular orbits with ellipses","Kepler put the earth back at the motionless center of the universe","Kepler added gravity to explain why planets move","Kepler proved Copernicus wrong about the sun",
 "Both were sun-centered; Kepler dropped perfect circles."),
# galileo
Q("gal","Galileo's experimental method meant",
 "running controlled experiments to see what happens","gathering many facts and reasoning to general rules","doubting everything and reasoning from first principles","relying on ancient authorities like Aristotle",
 "Fact-gathering = Bacon; doubt and deduction = Descartes."),
Q("gal","Which law did Galileo formulate?",
 "The law of inertia","The law of universal gravitation","The three laws of planetary motion","The law of supply and demand",
 "Gravitation = Newton; planetary motion = Kepler."),
Q("gal","Which observation through Galileo's telescope supported Copernicus?",
 "Moons orbiting Jupiter","Planets moving in ellipses","The earth's spin on its axis","Comets orbiting the sun",
 "He also saw mountains on the moon."),
Q("gal","Why did the Church act against Galileo?",
 "His 1632 Dialogue openly supported the sun-centered system","He denied that God created the universe","He published Copernicus's book after its ban","He sided publicly with the Protestant reformers in the German states",
 "Under threat from the Inquisition, he recanted."),
Q("gal","What happened to Galileo after the Inquisition's trial?",
 "He was forced to recant his Copernican views","He was burned at the stake as a heretic in Rome","He fled to Protestant England","He was named to the Royal Society",
 "He renounced and cursed his 'errors'."),
Q("gal","Galileo is linked most closely to which method?",
 "Experiment","Induction from collected facts","Deduction from first principles","Ancient authority",
 "Bacon = induction; Descartes = deduction."),
# newton
Q("new","What was Newton's great achievement?",
 "One set of mathematical laws for both earth and heavens","Proof that planets move in ellipses using Brahe's data","A telescope showing mountains on the moon","A method of doubting everything and reasoning deductively",
 "The Principia: laws of motion plus universal gravitation."),
Q("new","Newton's law of universal gravitation states that",
 "every object attracts every other object","only the sun attracts the planets","heavy objects fall faster than light ones","planets move in ellipses around the sun",
 "Ellipses were Kepler's discovery."),
Q("new","How long did Newton's system dominate science?",
 "Until Einstein in the twentieth century","Until Darwin and evolution in the nineteenth century","Until Kepler revised it in 1609","Until the Encyclopedia in 1751",
 "Kepler came before Newton."),
Q("new","Newton combined which two approaches?",
 "Experiment and mathematics","Faith and alchemy only","Induction and ancient authority","Observation and astrology",
 "He was also religious and interested in alchemy, but his science united experiment with math."),
Q("new","What is the name of Newton's great work?",
 "Principia Mathematica","Dialogue on the Two Chief Systems","On the Revolutions of the Heavenly Spheres","Essay Concerning Human Understanding",
 "The others are Galileo's, Copernicus's and Locke's."),
# meth
Q("meth","Francis Bacon argued that knowledge should be built by",
 "collecting facts and reasoning from particular to general","doubting everything and then reasoning from first principles","running controlled experiments on falling objects","studying ancient authorities like Aristotle",
 "Bacon = empiricism and induction."),
Q("meth","Descartes's method began with",
 "doubt, then deduction from basic principles","doubt, then induction from many observations","faith, then deduction from scripture","observation, then experiments with a telescope",
 "Descartes reasoned deductively."),
Q("meth","Cartesian dualism divides reality into",
 "mind and matter","faith and reason","earth and heavens","nobles and commoners",
 "Matter is a machine in motion; mind is separate."),
Q("meth","How does the modern scientific method relate to Bacon and Descartes?",
 "It combines Bacon's induction with Descartes's deduction","It follows Bacon and rejects all of Descartes's mathematics","It follows Descartes and rejects experiments","It replaces both with Aristotle's logic",
 "Each alone had flaws."),
M("meth","Match each thinker to his approach or idea:",
 [("Francis Bacon","Induction from collected facts"),("Rene Descartes","Deduction starting from doubt"),("Galileo","Controlled experiments"),("John Locke","All ideas come from experience")],
 "Four approaches to knowledge."),
Q("meth","Which discovery belongs to William Harvey?",
 "The heart pumps blood in circulation","The structure of human anatomy in 1543","The law of inertia","Analytic geometry",
 "Anatomy = Vesalius; inertia = Galileo; analytic geometry = Descartes."),
Q("meth","Descartes is also credited with inventing",
 "analytic geometry","the telescope","the law of inertia","the Royal Society",
 "He was a mathematician."),
# phil
Q("phil","According to Locke's Essay Concerning Human Understanding, ideas come from",
 "experience and sensory impressions","inborn ideas placed by God","deduction from first principles about God","the general will of the people",
 "Locke rejected inborn ideas."),
Q("phil","The Enlightenment's two great inspirations were",
 "Newton's Principia and Locke's Essay","Newton's Principia and Rousseau's general will","Descartes's dualism and Voltaire's Candide","Copernicus's book and the Encyclopedia",
 "Both showed reason and experience could explain the world."),
Q("phil","Which best describes most philosophes?",
 "Reformers writing for educated elites","Revolutionaries writing for peasants","Reformers writing for peasants and laborers","Revolutionaries writing for kings",
 "Reformers, not revolutionaries; aimed at the Republic of Letters."),
Q("phil","Montesquieu is best known for studying",
 "what conditions protect liberty and prevent tyranny","how the general will of the people should guide government","how wit could defeat religious intolerance","how reason can strengthen Jewish faith",
 "General will = Rousseau; wit = Voltaire; reason and faith = Mendelssohn."),
Q("phil","What was Voltaire's chief target?",
 "Religious intolerance and cruelty","Reason and civilization","Absolute monarchy in all of its forms","The Copernican hypothesis",
 "Rousseau attacked reason and civilization."),
Q("phil","Which philosophe attacked rationalism and civilization as corrupting?",
 "Rousseau","Voltaire","Montesquieu","Diderot",
 "Rousseau foreshadowed romanticism."),
Q("phil","Rousseau's idea of the general will most influenced",
 "the American and French Revolutions","the partition of Poland","the Scientific Revolution and Newton","the Haskalah",
 "It became a revolutionary idea."),
Q("phil","Voltaire's Candide mocked which idea?",
 "Leibniz's 'best of all possible worlds'","Rousseau's general will","Locke's idea of experience","Newton's law of universal gravitation",
 "Candide satirized optimism."),
M("phil","Match each philosophe to the right work or idea:",
 [("Montesquieu","The Persian Letters"),("Voltaire","Candide"),("Rousseau","The general will"),("Diderot","The Encyclopedia")],
 "Classic matching set."),
Q("phil","Who translated Newton's Principia into French?",
 "Emilie du Chatelet","Madame Geoffrin","Catherine the Great","Maria Theresa",
 "Voltaire's companion."),
Q("phil","What were Rousseau's views on women?",
 "He wanted rigid separate gender roles","He demanded equal education for women","He wanted women to host salons","He ignored women entirely in his writing",
 "His ideas on gender were conservative."),
# inst
Q("inst","What was a salon?",
 "A regular gathering in a wealthy host's drawing room","A coffeehouse open to any paying customer","A royal academy of sciences","A Paris printing shop that secretly published the Encyclopedia",
 "Salons were often hosted by women."),
Q("inst","Who edited the Encyclopedia?",
 "Diderot and d'Alembert","Voltaire and Rousseau","Montesquieu and Diderot","Locke and Newton",
 "Published 1751-1772."),
Q("inst","Who opposed the Encyclopedia?",
 "The French government and the Catholic Church","The philosophes and the salons","Frederick the Great and Catherine the Great of Russia","The Royal Society",
 "It survived their resistance."),
Q("inst","The public sphere was",
 "an idealized space where individuals debated public issues","a royal council of philosophes that set Enlightenment policy","a salon open only to noblewomen","a German system of state management",
 "Cameralism was the German system."),
Q("inst","What role did elite women play in the Enlightenment?",
 "They hosted salons and shaped rococo taste","They wrote most of the Encyclopedia's articles themselves","They led the Inquisition's trials","They ran the Royal Society",
 "Salons and rococo reflected women's influence."),
Q("inst","The rococo style is best described as",
 "soft pastels and ornate interiors","grand drama and bold contrasts","plain, simple classical forms","dark, realistic scenes of peasants at work",
 "Rococo was soft and elegant."),
M("inst","Match each institution to its description:",
 [("Salon","Drawing-room gathering, often hosted by women"),("Coffeehouse","Public place to share news"),("Encyclopedia","72,000-article reference work"),("Royal Society","English scientific society")],
 "How ideas spread."),
# abs
Q("abs","Enlightened absolutism meant that rulers",
 "used Enlightenment ideas to strengthen their own states","shared real power with elected national assemblies","gave up power to the philosophes","freed all serfs to follow reason",
 "They kept absolute power."),
Q("abs","What was Frederick the Great's position on serfdom?",
 "He condemned it in theory but did not end it","He abolished it across Prussia","He extended it after a frightening peasant revolt","He ignored the issue completely",
 "Catherine extended serfdom after Pugachev."),
Q("abs","Why did Catherine the Great tighten serfdom after 1775?",
 "Pugachev's peasant rebellion frightened her","The philosophes urged her to","Prussia demanded it as part of the partition of Poland","Her nobles had rebelled in Moscow",
 "She gave nobles total control of serfs."),
Q("abs","Which states partitioned Poland?",
 "Russia, Prussia and Austria","Russia, Prussia and Sweden","Prussia, Austria and France","Russia, Austria and the Ottomans",
 "Three partitions: 1772, 1793, 1795."),
Q("abs","Cameralism was",
 "a German approach to managing state resources rationally","a French style of salon conversation","Descartes's method of deduction","a Russian law that bound serfs to the nobles for life",
 "Frederick drew on cameralism."),
Q("abs","Which territory did Frederick the Great seize from Maria Theresa?",
 "Silesia","Bohemia","Poland","Hungary and Croatia",
 "He invaded in 1740."),
M("abs","Match each ruler to a key action:",
 [("Frederick the Great","Seized Silesia"),("Catherine the Great","Created the Pale of Settlement"),("Joseph II","Radical reforms from above"),("Maria Theresa","Lost Silesia to Prussia")],
 "Enlightened absolutists and their rivals."),
Q("abs","What limited the reforms of enlightened absolutists?",
 "They stopped where reforms threatened nobles' power","The philosophes refused to advise or correspond with them","They were overthrown by revolutions","The Church controlled their armies",
 "Catherine's turn after Pugachev shows this."),
# jew
Q("jew","Which pair correctly links an Enlightenment ruler to policy toward Jews?",
 "Catherine the Great: Pale of Settlement","Frederick the Great: Pale of Settlement","Catherine the Great: full emancipation","Joseph II: Pale of Settlement",
 "Catherine created the Pale (1791); Frederick opposed general emancipation."),
Q("jew","Moses Mendelssohn argued that",
 "reason could strengthen religious faith","reason should replace religious faith","Jews should stay separate from Christian society","the state should abolish religion",
 "He built a bridge from the ghetto to wider culture."),
Q("jew","What was the Haskalah?",
 "The Jewish Enlightenment","A Russian law limiting Jewish settlement","A German method of state management","A Prussian law freeing the Jews",
 "The Pale of Settlement was the Russian law."),
Q("jew","What was the Pale of Settlement?",
 "Catherine the Great's limit on where most Jews could live","Frederick the Great's grant of full Jewish emancipation in Prussia","Mendelssohn's school for Jewish youth","The area of Poland given to Austria",
 "Created in 1791."),
Q("jew","How did Frederick the Great treat Jewish emancipation?",
 "He opposed general emancipation","He granted full emancipation","He created the Pale of Settlement","He made Mendelssohn a minister",
 "Catherine created the Pale."),
]

CH = dict(id=16, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FINAL_TOPICS, questions=QUESTIONS)
