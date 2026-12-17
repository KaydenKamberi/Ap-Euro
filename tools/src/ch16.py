from lib import *
TITLE = "Toward a New Worldview"
INTRO = "For centuries Europeans trusted Aristotle and the Bible to explain the universe. Between 1540 and 1789, scientists and philosophers flipped that script: first the [[natphil|Scientific Revolution]] explained nature with math and experiments, then the [[enlightenment|Enlightenment]] used reason to rethink society, government, and religion."
SECTIONS = [
S("Out with Aristotle: the old view","book","""
Before about 1540, Europeans relied on the Greek philosopher Aristotle (adapted to Christian theology) and on Ptolemy's astronomy. In this view the **earth sat motionless at the center** of the universe and the sun, moon and planets moved in circles around it. Those who studied nature called themselves **"natural philosophers"** ([[natphil|natural philosophy]]). The Renaissance helped by reviving ancient texts, funding investigations, and encouraging realism in art.
"""),
S("Copernicus and Kepler: the earth moves","globe","""
The Polish astronomer Nicolaus Copernicus proposed the [[copernican|Copernican hypothesis]]: the **sun** is at the center, and the earth is just another planet that spins and circles it. He worked on it from 1506 to 1530 but only published On the Revolutions of the Heavenly Spheres in **1543**, the year he died. The Catholic Church did not officially declare it false until 1616.

Tycho Brahe collected very precise observations of the heavens. His assistant Johannes [[kepler|Kepler]] (1571-1630) used them to prove that **planets move in ellipses**, not perfect circles, and he created three laws of planetary motion (first two published in 1609), abandoning the old epicycles.
"""),
S("Galileo: experiments and the telescope","star","""
[[galileo|Galileo Galilei]] pioneered the [[expmethod|experimental method]]: instead of guessing what should happen, do **controlled experiments** to see what actually happens. He formulated the **law of inertia** (a body in motion stays in motion unless acted on). With a telescope he built (magnifying about 30 times), he saw things that supported Copernicus, such as mountains on the moon and moons around Jupiter.

His 1632 Dialogue on the Two Chief Systems of the World went too far for the Church. Under threat from the Inquisition, the aging Galileo was forced to recant ("renouncing and cursing" his Copernican errors).
"""),
S("Newton ties it all together","bulb","""
The English scientist [[newton|Isaac Newton]] (1642-1727) united experiments and mathematics. In his Principia Mathematica (Mathematical Principles of Natural Philosophy) he set out **three laws of motion** and the [[gravity|law of universal gravitation]]: every object in the universe attracts every other object. His synthesis explained both earth and sky and ruled science until Einstein in the twentieth century. Newton was also a devout (but unorthodox) Christian and fascinated by alchemy.
"""),
S("Bacon vs. Descartes: how to find truth","brain","""
Two thinkers shaped the scientific method. Francis Bacon championed [[empiricism|empiricism]]: collect lots of facts through experience and experiments and reason **from the particular to the general (induction)**. Rene Descartes, a French mathematician who invented analytic geometry, started with doubt and used **deductive** reasoning from basic principles. His [[dualism|Cartesian dualism]] split reality into mind (thought) and matter (a machine of matter in motion). Each approach alone had flaws, but the modern scientific method combines them.

Other advances: Vesalius's anatomy (1543) and William Harvey's discovery that the heart pumps blood in circulation. Scientists formed societies like England's Royal Society, which published results in the Philosophical Transactions.
"""),
S("The Enlightenment begins: Locke and reason","scroll","""
The Scientific Revolution inspired the [[enlightenment|Enlightenment]]: if reason could explain nature, maybe it could improve society too. Enlightenment thinkers prized [[rationalism|rationalism]], progress, and individual rights.

John Locke's Essay Concerning Human Understanding (1690) argued that all ideas come from **experience** (sensory impressions), not from inborn ideas. Together with Newton's Principia, it was one of the Enlightenment's two great inspirations. David Hume later pushed this idea further, arguing the mind is just a bundle of impressions.
"""),
S("The philosophes: Voltaire, Montesquieu, Rousseau","hat","""
The [[philosophes|philosophes]] (French for "philosophers") were the leading Enlightenment thinkers, centered in France. They aimed their message at educated elites, the "Republic of Letters." Most were **reformers, not revolutionaries.**

- [[montesquieu|Montesquieu]] wrote The Persian Letters (1721), the first major French Enlightenment work, then studied how history and geography shape governments and which conditions protect liberty and prevent tyranny.
- [[voltaire|Voltaire]] (1694-1778) used wit against cruelty and superstition and hated religious intolerance. His companion Emilie du Chatelet translated Newton's Principia into French. His novel Candide (1759) mocked Leibniz's idea that this is "the best of all possible worlds."
- [[rousseau|Jean-Jacques Rousseau]] (1712-1778) loved individual freedom but **attacked rationalism and civilization** for corrupting people. His idea of the "general will" influenced the American and French Revolutions. He wanted rigid gender roles, and he foreshadowed the romantic reaction.
- Cesare Beccaria of Italy pushed for humane criminal justice. Immanuel Kant was Germany's greatest philosopher.
"""),
S("How ideas spread: salons, coffeehouses and the Encyclopedia","coin","""
New institutions spread Enlightenment ideas. The [[salon|salon]] was a regular gathering in the elegant drawing room of a wealthy host, often a woman, where writers, artists, nobles and officials talked ideas. The [[publicsphere|public sphere]] was an idealized space where people discussed political and economic issues as individuals. Coffeehouses spread news and ideas. A "reading revolution" brought more people more reading material. Elite women also shaped the [[rococo|rococo]] style (soft pastels and ornate interiors).

The biggest project was the [[encyclopedia|Encyclopedia]], edited by Denis Diderot and Jean d'Alembert and published from 1751 to 1772 with 72,000 articles by scientists, writers and skilled workers. It survived resistance from the French government and the Catholic Church.
"""),
S("Enlightened absolutism","crown","""
Some monarchs tried to use Enlightenment ideas to build stronger states: [[enlabs|enlightened absolutism]]. They kept absolute power but promoted reforms.

- **Frederick the Great** of Prussia (r. 1740-1786) invaded Maria Theresa's rich province of Silesia in 1740. The Seven Years' War made him think about humane policies. He condemned serfdom in theory but did not end it. His state-building drew on [[cameralism|cameralism]], a German approach stressing rational management of the state's resources.
- **Catherine the Great** of Russia, a German princess, cultivated the philosophes and began moderate reforms, but Pugachev's peasant rebellion scared her. After 1775 she gave nobles absolute control of their serfs and extended serfdom. Her greatest coup was the **partition of Poland**: Russia, Prussia and Austria divided it in 1772, 1793 and 1795, so Poland disappeared.
- **Joseph II** of Austria (sole ruler from 1780) pushed change from above.
They combined old-fashioned state-building with Enlightenment culture.
"""),
S("The Jewish Enlightenment","star","""
The [[haskalah|Haskalah]] was a Jewish Enlightenment movement led by Prussian philosopher [[mendelssohn|Moses Mendelssohn]] (1729-1786). He argued reason could complement and strengthen religion and built a bridge from the ghetto to the wider culture. Frederick the Great opposed general Jewish emancipation, and Catherine the Great established the Pale of Settlement in 1791, restricting where most Jews could live.
"""),
S("Race and the Enlightenment (extra)","globe","""
The philosophes did not direct their message at peasants and laborers. They also debated race: the Encyclopedia had mixed views on slavery, with one article calling it indispensable and others defending everyone's natural right to freedom.
""", extra=True),
]
TERMS = [
T("natphil","Natural philosophy","The old name for the study of nature, which became modern science.","Scientists such as Copernicus, Galileo, Newton.","Medieval scholars used authority; now people used experiments and mathematics.","Produced the Scientific Revolution.","Key term.","book",True),
T("copernican","Copernican hypothesis","The idea that the sun, not the earth, is the center of the universe.","Nicolaus Copernicus (published 1543).","Ptolemy's earth-centered model could not explain things well.","Church declared it false in 1616, but it started the Scientific Revolution.","The starting point.","globe",True),
T("kepler","Johannes Kepler","German astronomer who showed planets orbit in ellipses.","Kepler, using Tycho Brahe's data.","Observations didn't fit circles.","Created three laws of planetary motion (first two in 1609).","Builds on Copernicus.","star",True),
T("galileo","Galileo Galilei","Italian scientist who used the telescope and experiments.","Galileo; opposed by the Church.","He wanted to test ideas by controlled experiments.","His 1632 Dialogue led to him being forced to recant.","Famous conflict between science and the Church.","bulb",True),
T("expmethod","Experimental method","The approach of testing ideas through controlled experiments.","Galileo.","Pioneered to find out what actually happens.","Became the foundation of modern science.","Key term.","bulb",True),
T("newton","Isaac Newton","English scientist who united experiment and mathematics.","Newton; Principia Mathematica.","He answered how the heavens and earth follow the same laws.","His laws of motion and gravitation dominated science until Einstein.","Most important figure.","star",True),
T("gravity","Law of universal gravitation","Newton's law that all objects in the universe attract one another.","Newton.","Explained planets' orbits and falling objects.","Gave a mathematical basis for the universe.","Key term.","globe",True),
T("empiricism","Empiricism","Theory that knowledge comes from experience and observation, reasoning from facts to general principles.","Francis Bacon.","Reaction against reliance on authority and pure theory.","Helped shape the modern scientific method.","Contrast with Descartes.","book",True),
T("dualism","Cartesian dualism","Descartes's idea that mind and matter are separate things.","Rene Descartes.","He believed God gave humans reason and that nature is matter in motion.","Inspired a mechanistic view of the universe.","Key term.","brain",True),
T("enlightenment","Enlightenment","18th-century movement applying reason to society, politics and religion.","The philosophes and their audience.","Inspired by the Scientific Revolution.","Spread ideas of reason, progress and tolerance and influenced revolutions.","The big movement of the chapter.","bulb",True),
T("rationalism","Rationalism","The belief that reason is the primary source of knowledge.","Enlightenment thinkers.","Faith in human reason.","Shaped the Enlightenment worldview.","Key term.","brain",True),
T("philosophes","Philosophes","French word for philosophers; the leading Enlightenment thinkers.","Voltaire, Montesquieu, Diderot, Rousseau.","Wanted to apply reason to improve society.","Reformers, not revolutionaries; spread ideas through salons and the Encyclopedia.","Key term.","quill",True),
T("montesquieu","Montesquieu","French philosophe who wrote The Persian Letters (1721) and studied forms of government.","Montesquieu.","He wanted to understand what promotes liberty and prevents tyranny.","Showed governments are shaped by history and geography.","Political thinker.","scroll",False),
T("voltaire","Voltaire","The most famous philosophe (1694-1778).","Voltaire; Madame du Chatelet.","He used wit against cruelty and religious intolerance.","Reformer not revolutionary; wrote Candide.","Most representative philosophe.","quill",True),
T("rousseau","Jean-Jacques Rousseau","Swiss-born philosophe who attacked rationalism and civilization.","Rousseau.","He valued individual freedom and feared society corrupts.","Idea of the 'general will' influenced the American and French Revolutions.","Foreshadowed romanticism.","heart",True),
T("salon","Salon","A regular gathering in a wealthy person's drawing room to discuss ideas.","Hosts such as Madame Geoffrin; writers, artists, nobles.","Evolved from earlier gatherings of the precieuses.","Spread Enlightenment ideas; elite women played a role.","Institution spreading ideas.","castle",True),
T("publicsphere","Public sphere","An idealized space where individuals discuss society, economics and politics.","Educated readers, coffeehouse customers.","New reading culture and newspapers.","Shaped public opinion.","Concept.","coin",False),
T("rococo","Rococo","An art style of soft pastels, ornate interiors and sentimental scenes.","Elite women patrons.","Taste of salon society.","Dominated 18th-century taste.","Art style.","star",False),
T("encyclopedia","The Encyclopedia","A huge Enlightenment reference work (1751-1772) with 72,000 articles.","Diderot and d'Alembert.","To spread knowledge and reason.","Survived opposition from the French government and the Church.","Symbol of the Enlightenment.","book",True),
T("enlabs","Enlightened absolutism","Rule by absolute monarchs who adopted Enlightenment ideas to strengthen the state.","Frederick the Great, Catherine the Great, Joseph II.","Wanted efficient, rational states.","Combined state-building with reform; limits when nobles' power was threatened.","Key term.","crown",True),
T("cameralism","Cameralism","German approach to managing the state's resources rationally.","German rulers such as Frederick the Great.","Shared the Enlightenment's rationality and utilitarianism.","Shaped Prussian state-building.","Key term.","scroll",False),
T("haskalah","Haskalah","The Jewish Enlightenment movement.","Moses Mendelssohn and Jewish thinkers.","Wanted to blend Jewish life with modern reason.","Loosened rabbinic controls and increased contact with Christians.","Key term.","book",True),
T("mendelssohn","Moses Mendelssohn","Prussian Jewish philosopher (1729-1786), leader of the Haskalah.","Mendelssohn.","Believed reason complements religion.","Built a bridge from the ghetto to the wider culture.","Leader.","quill",False),
]
FT_ = [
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
Q("sci","Before the Scientific Revolution, what did most Europeans believe about the universe?","The earth was at the center, with the sun and planets moving around it","The sun was at the center","The earth was moving","The universe was infinite and empty","This view came from Aristotle and Ptolemy."),
Q("sci","What did people who studied nature call themselves?","Natural philosophers","Scientists","Alchemists","Theologians","The word 'scientist' came later."),
Q("sci","How did early modern natural philosophers differ from medieval scholars?","They performed experiments and used complex mathematics","They relied on the Bible only","They ignored nature","They relied on classical authors","Medieval scholars looked to authoritative texts."),
Q("sci","Which Renaissance trend helped scientific progress?","Patrons funding investigations and artists' turn toward realism","The Black Death","Religious wars","The decline of universities","The Renaissance supported inquiry and observation."),
Q("coper","What is the Copernican hypothesis?","The sun is the center of the universe and the earth moves around it","The earth is the center","The planets are fixed","The universe is a machine","Published in 1543 in On the Revolutions of the Heavenly Spheres."),
Q("coper","When did the Catholic Church officially declare the Copernican hypothesis false?","1616","1543","1700","1517","It had drawn little attention at first."),
Q("coper","What did Kepler discover about planetary orbits?","They are ellipses, not circles","They are squares","They are random","They are straight lines","He formulated three laws of planetary motion."),
Q("coper","Whose precise observations did Kepler use?","Tycho Brahe","Galileo","Copernicus","Newton","Brahe worked under Rudolph II in Prague."),
M("coper","Match each astronomer with his contribution:",[("Copernicus","Sun-centered hypothesis"),("Tycho Brahe","Precise observations of the heavens"),("Kepler","Planets move in ellipses"),("Galileo","Telescope observations supporting Copernicus")],"These scientists built on each other's work."),
Q("gal","What was Galileo's experimental method?","Conducting controlled experiments to see what actually happens","Reading Aristotle","Using only mathematics","Praying","He did not just speculate."),
Q("gal","What did Galileo's telescope reveal?","Evidence supporting the Copernican theory","Evidence for Ptolemy","New oceans","The earth's shape","He observed features like mountains on the moon."),
Q("gal","What happened to Galileo after his 1632 Dialogue?","He was forced to recant his Copernican views","He was made a cardinal","He was executed","He moved to England","Threatened by the Inquisition, he recanted."),
Q("gal","What is the law of inertia?","A body in motion stays in motion unless acted on","Objects fall equally","Heat rises","The earth stands still","Galileo formulated it."),
Q("new","What is the law of universal gravitation?","All objects in the universe attract one another","Only the earth attracts objects","Planets repel each other","Gravity is magic","Newton explained both earth and sky with the same law."),
Q("new","What was the title of Newton's great work?","Principia Mathematica","Novum Organum","Leviathan","Candide","It laid down three laws of motion."),
Q("new","How long did Newton's synthesis dominate science?","Until Einstein in the twentieth century","Until 1700","Until Darwin","Until Galileo","It was considered the last word for centuries."),
Q("new","What was Newton also fascinated by besides physics?","Alchemy","Chemistry only","Astrology only","Painting","He wrote encoded alchemy journals."),
Q("meth","What is empiricism?","Knowledge from experience and observation, reasoning from specific facts","Knowledge from pure reason only","Knowledge from the Bible","Knowledge from kings","Francis Bacon championed it."),
Q("meth","What kind of reasoning did Descartes favor?","Deductive mathematical reasoning","Inductive experiments only","Faith","Observation only","He also invented analytic geometry."),
Q("meth","What is Cartesian dualism?","The separation of mind and matter","The union of church and state","Two types of government","A belief in two gods","Matter is a machine in motion."),
Q("meth","How did the modern scientific method develop?","By combining Bacon's experiments and Descartes's math reasoning","From Aristotle alone","From the Church","From magic","Neither approach alone was sufficient."),
M("meth","Match each thinker with his approach:",[("Francis Bacon","Inductive empiricism"),("Rene Descartes","Deductive reasoning and dualism"),("John Locke","All ideas come from experience"),("William Harvey","Showed the heart pumps blood in circulation")],"Different approaches shaped science and philosophy."),
Q("phil","Who were the philosophes?","Leading Enlightenment thinkers, centered in France","Catholic priests","Greek philosophers","German princes","They applied reason to society."),
Q("phil","What did John Locke argue in his Essay Concerning Human Understanding?","All ideas come from experience","People have inborn ideas","Reason is useless","The king is divine","It was a dominant inspiration of the Enlightenment."),
Q("phil","What did Voltaire especially hate?","Religious intolerance","Science","Newton","Reading","He saw it leading to fanaticism."),
Q("phil","Which Voltaire work mocked Leibniz's optimism?","Candide","The Persian Letters","The Social Contract","The Encyclopedia","It mocked the idea of 'the best of all possible worlds.'"),
Q("phil","How did Rousseau differ from other Enlightenment thinkers?","He attacked rationalism and civilization as destroying the individual","He loved reason most","He supported absolutism","He was a scientist","His 'general will' influenced revolutions."),
Q("phil","What did Montesquieu study?","How history and geography shape forms of government and what protects liberty","The movement of planets","The circulation of blood","Algebra","He wrote The Persian Letters (1721)."),
Q("phil","Who translated Newton's Principia into French?","Madame du Chatelet","Voltaire","Diderot","Rousseau","She was Voltaire's companion and a scientist."),
M("phil","Match each philosophe with a work or idea:",[("Voltaire","Candide"),("Montesquieu","The Persian Letters"),("Rousseau","The general will"),("Diderot","The Encyclopedia")],"These are key Enlightenment names."),
Q("inst","What was a salon?","A regular gathering in a wealthy person's drawing room to discuss ideas","A coffee shop","A university","A court","Elite women often hosted them."),
Q("inst","What was the Encyclopedia?","A huge reference work with 72,000 articles published 1751-1772","A novel","A law code","A Bible","Edited by Diderot and d'Alembert."),
Q("inst","What was the public sphere?","An idealized space where individuals discussed society and politics","A royal court","A battlefield","A church","Coffeehouses and the press helped create it."),
Q("inst","Which art style did elite women favor?","Rococo","Gothic","Baroque","Romanesque","Soft pastels and ornate interiors."),
Q("abs","What is enlightened absolutism?","Absolute rule combined with Enlightenment-inspired reforms","Rule by philosophers","A republic","Rule by parliament","Rulers wanted strong, efficient states."),
Q("abs","Which ruler invaded Silesia in 1740?","Frederick the Great of Prussia","Catherine the Great","Joseph II","Louis XV","It began the War of the Austrian Succession."),
Q("abs","What event made Catherine the Great stop her reforms?","Pugachev's rebellion","The French Revolution","The Seven Years' War","The partition of Poland","After 1775 she gave nobles control of serfs."),
Q("abs","What was the partition of Poland?","Russia, Prussia and Austria divided Poland in 1772, 1793 and 1795","Poland divided itself","France took Poland","Poland won independence","Poland ceased to exist."),
Q("abs","Which monarch ruled Austria alone from 1780 and pushed change from above?","Joseph II","Maria Theresa","Frederick II","Peter I","He was coregent from 1765."),
M("abs","Match each enlightened ruler with an event:",[("Frederick the Great","Invaded Silesia"),("Catherine the Great","Faced Pugachev's rebellion"),("Joseph II","Pushed reforms in Austria"),("Maria Theresa","Lost Silesia to Prussia")],"They shaped enlightened absolutism."),
Q("jew","What was the Haskalah?","The Jewish Enlightenment","A Russian revolt","A French salon","A Prussian law","Led by Moses Mendelssohn."),
Q("jew","Who was Moses Mendelssohn?","A Prussian Jewish philosopher who led the Haskalah","A Russian tsar","A French philosophe","A German composer","He believed reason complements religion."),
Q("jew","What was the Pale of Settlement?","A territory where most Jews in Russia were required to live","A Prussian province","A Jewish university","A Roman province","Established by Catherine the Great in 1791."),
Q("","What did William Harvey discover?","That the heart pumps blood in circulation","The telescope","Gravity","The earth's orbit","He was an English physician."),
Q("","Who published an anatomy masterpiece in 1543?","Vesalius","Harvey","Newton","Bacon","The same year as Copernicus's work."),
Q("","What was the Royal Society of England?","A scientific society that published the Philosophical Transactions","A court","A parliament","A church","It spread scientific work."),
Q("","What was the 'Republic of Letters'?","An imaginary transnational realm of the well educated","A government","A school","A printing guild","The philosophes wanted to reach it."),
Q("","Who is the greatest German philosopher of the Enlightenment?","Immanuel Kant","Leibniz","Mendelssohn","Frederick","He taught in East Prussia."),
Q("","Which Italian philosophe pushed for humane criminal justice?","Cesare Beccaria","Galileo","Montesquieu","Spinoza","He was a nobleman educated at Pavia."),
Q("","Which empress cultivated the philosophes?","Catherine the Great","Maria Theresa","Queen Anne","Elizabeth I","She was a German princess."),
Q("","What did cameralism emphasize?","Rationality, progress and utility in managing the state","Free trade","Absolute faith","Revolution","It resembled the Enlightenment in its emphasis."),
Q("","What was true of most philosophes politically?","They were reformers, not revolutionaries","They were republican revolutionaries","They were conservatives","They supported absolute rule","Voltaire exemplified this."),
Q("","Which scientist built a telescope that magnified objects about 30 times?","Galileo","Kepler","Copernicus","Newton","Other telescopes of the time magnified only three times."),
Q("","What did Leibniz believe?","That ours is the best of all possible worlds","That God does not exist","That matter does not exist","That revolutions are good","Voltaire ridiculed this."),
Q("","What was one effect of coffeehouses?","They spread news and ideas","They banned books","They taught Latin","They trained soldiers","They shared information in an age when newspapers were scarce."),
Q("","What did Rousseau's views on gender roles look like?","He called for a rigid division of gender roles","He supported equality","He ignored gender","He wanted women rulers","He rejected the sophisticated life of elite women."),
Q("","Who ruled Russia and extended serfdom into Ukraine?","Catherine the Great","Peter the Great","Nicholas I","Alexander I","After 1775 she gave nobles absolute control of serfs."),
Q("","What did the Seven Years' War do for Frederick II?","Tempered his interest in expansion and made him consider humane policies","Made him a republican","Gave him Silesia","Ended his reign","He hoped humane policies would strengthen the state."),
]
QUESTIONS += [
Q("new","What did Newton's three laws of motion explain?","Motion and mechanics using mathematical laws","The structure of atoms","The tides only","Human anatomy","They appeared in the Principia."),
Q("gal","Why was Galileo's support for Copernicus dangerous?","It challenged the Church's interpretation of scripture and he faced the Inquisition","Copernicus was a king","Telescopes were banned","Newton opposed it","He recanted after his 1632 Dialogue."),
M("inst","Match each institution or idea with what it did:",[("Salon","Elegant gatherings hosted in private drawing rooms"),("Encyclopedia","72,000 articles published 1751-1772"),("Coffeehouse","Place to spread news and ideas"),("Rococo","Elite style with pastels and ornate interiors")],"New institutions spread Enlightenment ideas."),
Q("sci","Which ancient thinker's ideas about motion and matter dominated until the mid-1500s?","Aristotle","Plato","Socrates","Archimedes","His views were adapted to Christian theology."),
]
CH = dict(id=16, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FT_, questions=QUESTIONS)
