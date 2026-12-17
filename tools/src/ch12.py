from lib import *
TITLE = "European Society in the Age of the Renaissance"
INTRO = "The [[renaissance|Renaissance]] (about 1350-1550) was a 'rebirth' of interest in classical Greece and Rome that started in rich Italian city-states. It changed art, ideas, printing, and even how kings ran their countries."
SECTIONS = [
S("Wealth and power in Renaissance Italy","coin","""
The [[renaissance|Renaissance]] began in Italy because of money and politics. Northern Italy had rich trading cities run as self-governing **communes** ([[communes|communes]]). Merchants, nobles and the middling people, the *popolo*, fought for power, and rule often passed to a single strongman, the *signori*. Rulers and wealthy families spent money on [[patronage|patronage]], paying for art, scholarship and buildings, partly to show off their status. Courts became centers of culture.

The most famous family was the **Medici** of Florence, bankers who dominated the city, with Cosimo de' Medici (1389-1464) as patron of scholars like Marsilio Ficino and his Platonic Academy. In 1494 the French king Charles VIII invaded Italy; the friar **Savonarola** preached that God was punishing Italy's corruption, convinced the king to spare Florence, but he was later excommunicated and burned.
"""),
S("Humanism: new ideas","bulb","""
[[humanism|Humanism]] was the study of the classics (Greek and Roman literature) with the belief that human nature and achievements were worth contemplating. **Petrarch** (1304-1374) is called the "father of humanism": he thought he was witnessing a new era and called the period between Rome and his own time the "dark ages." Humanists stressed good Latin, rhetoric, history and moral philosophy, and humanist education became the basis for the education of well-off boys. Women like Cassandra Fedele also argued for learning. Pico della Mirandola wrote "On the Dignity of Man," saying humans can shape their own nature. Ideals of [[virtu|virtu]] (talent and strength of character) and the ideal courtier appeared in works like Castiglione's Courtier.
"""),
S("Machiavelli and political thought","crown","""
[[machiavelli|Niccolo Machiavelli]] wrote The Prince, arguing that governments should be judged not by religious or moral ideals but by how well they provide **security, order and safety**. A ruler might need to act ruthlessly to keep power. It was a very secular view of politics, and scholars still argue whether he meant it. He had worked in Florence's government, then was tortured and imprisoned when the Medici returned.
"""),
S("Christian humanists in the north","cross","""
Northern humanists, called [[christianhum|Christian humanists]], wanted to combine the best of classical and Christian cultures. **Erasmus** of Rotterdam (c. 1466-1536) called for a "rebirth" of the ideals of the early church and criticized the church of his day. **Thomas More** (1478-1535) wrote [[utopia|Utopia]] (1516), describing an imaginary perfect society as a way to criticize European society.
"""),
S("Printing changes everything","book","""
Johannes [[gutenberg|Gutenberg]] developed printing with **movable metal type** (the technique originated in China and Korea). Printing cut the cost of books, spread ideas fast (before, ideas spread slowly by hand copying), and prepared for the Reformation. Estimates of 15-20 million books printed by 1500.
"""),
S("Renaissance art","star","""
Art reflected new ideals: realism, classical models, and individual genius. Artists painted and sculpted mostly on commission from wealthy patrons (for example Pope Julius II ordered Michelangelo to paint the Sistine Chapel ceiling in 1508). **Leonardo da Vinci** was the model of the "genius": painter, scientist, engineer who studied anatomy by dissection. **Michelangelo** made David (1501-1504) and the Last Judgment; **Raphael** painted frescoes in the papal apartments and became the most sought-after artist in Europe. In the north, Flemish painters like Jan van Eyck were seen as equal to Italians. Women artists like Sofonisba Anguissola also found success. Architecture, like Palladio's villas, copied classical styles.
"""),
S("Social hierarchies and gender","hat","""
Renaissance society was hierarchical: clergy, nobles, commoners, and the poor, with rules about clothing showing rank. Gender roles were firm, and there was a long-running "debate about women." Wealthy men displayed power in clothing.
"""),
S("The rise of nation-states: France, England, Spain","crown","""
Stronger monarchies grew in this period. **France:** Charles VII (r. 1422-1461), crowned thanks to Joan of Arc, expelled the English except Calais by 1453 and reorganized the royal council. **England:** Henry VII (r. 1485-1509), the first Tudor, restored royal prestige, crushed noble power and built up the treasury. **Spain:** the marriage of Ferdinand of Aragon and Isabella of Castile (1469) joined two kingdoms (though administration stayed separate), and in January 1492 they captured Granada, ending the reconquista. New taxes and better tax collection helped build these states.
"""),
S("Ferdinand, Isabella and the Inquisition","cross","""
The Spanish crown expelled Jews and forced conversions. The [[conversos|conversos]] ("New Christians") were Jews who converted to Christianity; many were well educated and held prominent positions, but the **Inquisition** investigated them with suspicion and developed a new kind of anti-Semitism based on "blood."
"""),
S("Italian wars and diplomacy (extra)","swords","""
Italian city-states fought and made alliances constantly. The French invasion of 1494 began long wars that drew in Spain and the Habsburgs.
""", extra=True),
]
TERMS = [
T("renaissance","Renaissance","A 'rebirth' of classical learning and culture, beginning in Italy about 1350.","Italian city-states, patrons, humanists, artists.","Wealth from trade and competition among cities.","New art, ideas, printing and stronger states.","Define it.","star",True),
T("communes","Communes","Self-governing city governments in northern Italy.","Merchants and nobles.","Cities wanted independence from emperors and popes.","Often replaced by rule of a single strongman (signori).","Key term.","castle",True),
T("patronage","Patronage","Financial support for artists, writers and scholars by wealthy people.","Medici, popes, princes.","To show status and promote culture.","Gave artists freedom and money, and shaped their work.","Key term.","coin",True),
T("humanism","Humanism","Study of classical literature that valued human nature and achievements.","Petrarch, Pico, Erasmus.","Rediscovery of Greek and Roman writings.","Humanist education shaped schools.","Key term.","book",True),
T("virtu","Virtu","Renaissance idea of talent, strength and character in a person.","Humanists and rulers.","Admiration for ancient heroes.","Part of the ideal of the Renaissance man.","Key term.","star",False),
T("machiavelli","Niccolo Machiavelli","Florentine political thinker who wrote The Prince.","Machiavelli and the Medici.","He wanted a secular view of government.","Judged government by security and order.","Famous Renaissance political thinker.","scroll",True),
T("christianhum","Christian humanists","Northern humanists who combined classical and Christian ideals.","Erasmus, Thomas More.","They wanted church reform.","Their criticisms prepared for the Reformation.","Key term.","cross",True),
T("utopia","Utopia","Thomas More's 1516 book describing an ideal society.","More.","Used a fictional island to criticize Europe.","Widely read.","Famous text.","globe",False),
T("gutenberg","Johannes Gutenberg","Inventor of printing with movable metal type in Europe.","Gutenberg and assistants.","Demand for books.","Cheap books spread ideas.","Big change.","book",True),
T("conversos","Conversos (New Christians)","Jews who converted to Christianity in Spain.","Conversos and the Inquisition.","Pressure to convert.","Faced suspicion and a new kind of anti-Semitism.","Key term.","cross",False),
]
FT_ = [
FT("ital","Wealth, power and patronage in Renaissance Italy","patronage"),
FT("hum","Humanism and Petrarch","humanism"),
FT("mach","Machiavelli's The Prince","machiavelli"),
FT("chr","Christian humanists: Erasmus and More","christianhum"),
FT("print","Printing and Gutenberg","gutenberg"),
FT("art","Renaissance art and artists","renaissance"),
FT("states","Nation-states: France, England, Spain","renaissance"),
FT("conv","Conversos and the Inquisition","conversos"),
]
QUESTIONS = [
Q("ital","Why did the Renaissance begin in Italy?","Wealth from trade and competition among self-governing city-states","The Black Death","Papal rule","Lack of cities","Rich cities supported art and learning."),
Q("ital","What were communes?","Self-governing city governments in northern Italy","Monasteries","Royal courts","Guilds","Merchants and nobles ran them."),
Q("ital","What is patronage?","Financial support for artists and scholars by wealthy people","A tax","A type of art","A guild","It shaped Renaissance art."),
Q("ital","Which family dominated Florence as bankers and patrons?","The Medici","The Sforza","The Borgia","The Habsburgs","Cosimo de' Medici supported Ficino."),
Q("ital","Who preached against Florence's corruption and was burned?","Savonarola","Machiavelli","Erasmus","Petrarch","The French invasion of 1494 followed his predictions."),
Q("hum","What is humanism?","Study of classics valuing human nature and achievements","Study of religion only","Study of math","A type of art","It was based on Greek and Roman texts."),
Q("hum","Who is often called the father of humanism?","Petrarch","Pico","Erasmus","Machiavelli","He called the Middle Ages the 'dark ages'."),
Q("hum","What did Pico della Mirandola's 'On the Dignity of Man' argue?","Humans can shape their own nature","Humans are sinful","Nature is dominant","Kings are divine","It praised human capacity."),
Q("hum","What did humanist education become the basis for?","Education of well-to-do urban boys and men","Universities for peasants","Military training","Church schools","It spread through Europe."),
Q("mach","What did Machiavelli argue in The Prince?","Governments should be judged by security and order, not by moral ideals","Rulers should be saintly","Church should rule","Democracy is best","He took a secular view."),
Q("mach","What happened to Machiavelli when the Medici returned to power?","He was arrested, tortured and imprisoned","He became a cardinal","He was crowned","He moved to France","He was suspected of plotting."),
Q("mach","Which of these describes Machiavelli's view of politics?","Secular and realistic","Religious","Utopian","Democratic","He said a ruler might act ruthlessly."),
Q("chr","What did Christian humanists want?","To combine the best of classical and Christian cultures","To reject Christianity","To restore Latin","To end universities","Erasmus and More were leaders."),
Q("chr","What did Erasmus criticize?","The church of his day for straying from early church ideals","Printing","Kings","Merchants","He wanted a renaissance of early Christianity."),
Q("chr","What is Thomas More's Utopia?","A description of an ideal society that criticized Europe","A history","A prayer","A law","Published in 1516."),
Q("print","Who developed printing with movable metal type in Europe?","Gutenberg","Gutenberg's rival Caxton","Erasmus","Petrarch","The technique originated in China and Korea."),
Q("print","What was one result of printing?","Cheap books spread ideas faster","Fewer books","Books became rarer","Education declined","Before, ideas spread by hand copying."),
Q("print","Why did printing matter for the Reformation?","It spread ideas quickly","It stopped reading","It banned the Bible","It was illegal","It prepared the way."),
Q("art","Who painted the Sistine Chapel ceiling for Pope Julius II?","Michelangelo","Raphael","Leonardo","Botticelli","Commissioned in 1508."),
Q("art","Who is the model of the Renaissance 'genius' who dissected bodies?","Leonardo da Vinci","Titian","Raphael","Van Eyck","He studied anatomy and engineering."),
Q("art","How did most Renaissance artists work?","On commission from wealthy patrons","Independently","In monasteries","As soldiers","They depended on patrons."),
Q("art","Which Flemish painter was seen as equal to the Italians?","Jan van Eyck","Durer","Holbein","Titian","Northern artists rivaled Italians."),
M("art","Match each artist with a work or role:",[("Michelangelo","David and the Sistine ceiling"),("Raphael","Frescoes in the papal apartments"),("Leonardo da Vinci","Genius, anatomy and engineering"),("Jan van Eyck","Flemish painter")],"Renaissance artists were varied."),
Q("states","Which king restored royal prestige in England and crushed noble power?","Henry VII","Henry VIII","Edward III","Richard II","He was the first Tudor."),
Q("states","What did Charles VII do for France?","Revived the monarchy and expelled the English except Calais","Lost the war","Became emperor","Ended the nobility","By 1453 the English were expelled."),
Q("states","What marriage joined Spanish kingdoms in 1469?","Ferdinand of Aragon and Isabella of Castile","Henry and Catherine","Philip and Mary","Charles and Isabella","Administration stayed separate."),
Q("states","What ended in January 1492?","The reconquista, with the capture of Granada","The Hundred Years' War","The Black Death","The Inquisition","Ferdinand and Isabella entered Granada."),
Q("states","What helped build Renaissance states?","New taxes and better tax collection","Free trade","Weak kings","Feudal levies","Taxes were unpopular."),
Q("conv","Who were conversos?","Jews who converted to Christianity in Spain","Muslims","Merchants","Priests","They were also called New Christians."),
Q("conv","What did the Inquisition do regarding conversos?","Investigated them and developed a new type of anti-Semitism","Protected them","Honored them","Expelled Christians","Many were sincere Christians."),
Q("conv","Why were conversos prominent in Spain?","Many were well educated and held positions in government, church, medicine and law","They were poor","They were soldiers","They were peasants","This made them targets."),
Q("conv","What did the Spanish crown do to Jews?","Pressured conversion and expelled those who refused","Protected them","Gave land","Made them nobles","Ferdinand and Isabella pursued religious unity."),
Q("","What is virtu?","Talent and strength of character","A Renaissance dance","A currency","A religion","A Renaissance ideal."),
Q("","What were the signori?","Strongmen who ruled Italian cities","Peasants","Priests","Merchants","Rule often passed to them."),
Q("","What was the Platonic Academy?","Informal lectures by Marsilio Ficino under Medici patronage","A university","A church","A guild","It promoted Platonic ideas."),
Q("","What did Cassandra Fedele represent?","Women's participation in humanist learning","A painter","A queen","A saint","She gave orations."),
Q("","What happened in 1494?","The French king Charles VIII invaded Italy","The Reformation began","Constantinople fell","Columbus sailed","It began long wars."),
Q("","How did Renaissance people show rank?","By clothing and consumption","By hairstyles only","By speaking","By religion","Wealthy men displayed power with silks and pearls."),
Q("","Which Renaissance writer's book The Courtier described ideals?","Castiglione","Erasmus","Petrarch","Pico","He described the ideal courtier."),
Q("","Which of these painted for the pope?","Raphael","Durer","Holbein","Van Eyck","He became the most sought-after artist in Europe."),
]
QUESTIONS += [
M("hum","Match each thinker with his idea or work:",[("Petrarch","Father of humanism"),("Pico della Mirandola","On the Dignity of Man"),("Machiavelli","The Prince"),("Thomas More","Utopia")],"These writers shaped Renaissance thought."),
M("states","Match each ruler with his or her country and achievement:",[("Charles VII","France: expelled the English except Calais"),("Henry VII","England: first Tudor, restored order"),("Ferdinand and Isabella","Spain: joined crowns, took Granada"),("Cosimo de' Medici","Florence: banker and patron")],"Renaissance states and patrons."),
M("ital","Match each term with its meaning:",[("Communes","Self-governing Italian cities"),("Signori","Strongmen who ruled cities"),("Patronage","Support for artists and scholars"),("Virtu","Talent and strength of character")],"Terms from Italy's Renaissance politics."),
]
CH = dict(id=12, title=TITLE, intro=INTRO, sections=SECTIONS, terms=TERMS, finalTopics=FT_, questions=QUESTIONS)
