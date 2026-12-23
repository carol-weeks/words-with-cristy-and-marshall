#!/usr/bin/env python3
"""Makes src/word_data.nvgt, the words, trivia and word lists for Words with Cristy & Marshall.

Edit the lists below, then run:  python3 tools/make_data.py
Grades: 0 Pre-K, 1 Kindergarten, 2 Grades 1 and 2, 3 Grades 3 to 5,
4 Middle School, 5 High School, 6 College.

Each word line: word | part of speech | meaning | group | syllables |
same meaning ("-" for none) | opposite ("-" for none) | sentence, with ___
where the word goes.
"""
import os

WORDS = {
0: """
cat|noun|a small furry pet that says meow|animal|1|kitty|-|The ___ says meow.
dog|noun|a furry pet that barks|animal|1|puppy|-|The ___ wags its tail.
cow|noun|a big farm animal that gives milk|animal|1|-|-|The ___ says moo.
pig|noun|a pink farm animal that says oink|animal|1|-|-|The ___ rolls in the mud.
duck|noun|a bird that swims and says quack|animal|1|-|-|The ___ swims in the pond.
fish|noun|an animal that swims in water|animal|1|-|-|A ___ lives in the water.
apple|noun|a round red or green fruit|food|2|-|-|I eat a red ___.
milk|noun|a white drink that comes from cows|food|1|-|-|I drink a cup of ___.
cake|noun|a sweet treat for birthdays|food|1|-|-|We eat ___ at my party.
egg|noun|a food that comes from a hen|food|1|-|-|The hen laid an ___.
red|adjective|the color of a fire truck|color|1|-|-|A fire truck is ___.
blue|adjective|the color of the sky|color|1|-|-|The sky is ___.
green|adjective|the color of grass|color|1|-|-|The grass is ___.
yellow|adjective|the color of the sun and a banana|color|2|-|-|A banana is ___.
hand|noun|the part of your body with fingers|body|1|-|-|I wave my ___.
nose|noun|the part of your face you smell with|body|1|-|-|I smell with my ___.
eye|noun|the part of your face you see with|body|1|-|-|I see with my ___.
ear|noun|the part of your head you hear with|body|1|-|-|I hear with my ___.
sun|noun|the big bright light in the sky in the day|nature|1|-|moon|The ___ is hot and bright.
tree|noun|a tall plant with a trunk and leaves|nature|1|-|-|A bird sits in the ___.
big|adjective|large, not small|size|1|large|small|An elephant is ___.
small|adjective|little, not big|size|1|little|big|A mouse is ___.
hot|adjective|very warm|describing|1|warm|cold|The soup is ___.
cold|adjective|not warm, like ice|describing|1|chilly|hot|Ice is ___.
happy|adjective|feeling good and glad|feeling|2|glad|sad|I smile when I am ___.
sad|adjective|feeling unhappy|feeling|1|unhappy|happy|I cry when I am ___.
run|verb|to move fast on your feet|action|1|dash|walk|I ___ fast in the race.
jump|verb|to push off the ground into the air|action|1|hop|-|Frogs ___ high.
up|adverb|toward the sky|direction|1|-|down|The balloon goes ___.
down|adverb|toward the ground|direction|1|-|up|The ball rolls ___ the hill.
""",
1: """
bird|noun|an animal with feathers and wings|animal|1|-|-|The ___ sings in the tree.
frog|noun|a green animal that hops and croaks|animal|1|-|-|The ___ hops on a lily pad.
bear|noun|a big furry wild animal|animal|1|-|-|The ___ sleeps all winter.
horse|noun|a big animal people can ride|animal|1|pony|-|I ride a ___ on the farm.
bread|noun|a food made from flour that you make sandwiches with|food|1|-|-|I put jam on my ___.
banana|noun|a long yellow fruit|food|3|-|-|A monkey eats a ___.
carrot|noun|an orange vegetable that grows under the ground|food|2|-|-|The rabbit eats a ___.
soup|noun|a hot food you eat with a spoon|food|1|-|-|I eat ___ with a spoon.
bed|noun|a soft place where you sleep|home|1|-|-|I sleep in my ___.
door|noun|what you open to go into a room|home|1|-|-|Please shut the ___.
chair|noun|a seat with a back|home|1|seat|-|I sit on a ___.
cup|noun|something you drink from|home|1|mug|-|I drink from a ___.
rain|noun|water that falls from clouds|weather|1|-|-|Take an umbrella for the ___.
snow|noun|soft white ice that falls in winter|weather|1|-|-|We play in the ___.
wind|noun|moving air you can feel|weather|1|breeze|-|The ___ blows my hat away.
star|noun|a tiny light in the night sky|nature|1|-|-|I see a ___ at night.
moon|noun|the round light in the night sky|nature|1|-|sun|The ___ shines at night.
flower|noun|the pretty, colorful part of a plant|nature|2|blossom|-|I smell the ___.
fast|adjective|moving quickly|describing|1|quick|slow|A cheetah is very ___.
slow|adjective|not fast|describing|1|-|fast|A snail is ___.
wet|adjective|covered with water|describing|1|damp|dry|My socks got ___ in the rain.
dry|adjective|not wet|describing|1|-|wet|The towel is ___.
mad|adjective|feeling angry|feeling|1|angry|calm|He was ___ when his tower fell.
scared|adjective|afraid|feeling|1|afraid|brave|The dark makes me ___.
sing|verb|to make music with your voice|action|1|-|-|We ___ a song.
swim|verb|to move through water|action|1|-|-|Fish ___ in the sea.
eat|verb|to put food in your mouth and swallow|action|1|-|-|We ___ lunch at noon.
sleep|verb|to rest with your eyes closed|action|1|nap|wake|I ___ at night.
open|verb|to make something not closed|action|2|-|close|___ the box.
in|preposition|inside something|direction|1|inside|out|The toy is ___ the box.
""",
2: """
whale|noun|the biggest animal in the ocean|animal|1|-|-|A ___ swims in the sea.
rabbit|noun|a small animal with long ears that hops|animal|2|bunny|-|The ___ hops in the garden.
spider|noun|a small animal with eight legs that spins webs|animal|2|-|-|The ___ spun a web.
turtle|noun|an animal with a hard shell|animal|2|-|-|The ___ hides in its shell.
pizza|noun|a flat bread with cheese and toppings|food|2|-|-|We had ___ for dinner.
orange|noun|a round fruit that is also a color|food|2|-|-|I peel an ___.
library|noun|a place with many books to borrow|place|3|-|-|I borrow books from the ___.
garden|noun|a place where plants and flowers grow|place|2|-|-|We plant seeds in the ___.
farm|noun|a place where animals and crops are raised|place|1|ranch|-|Cows live on a ___.
ocean|noun|a very big body of salty water|place|2|sea|-|Whales live in the ___.
teacher|noun|a person who helps you learn|people|2|-|student|My ___ reads us a story.
doctor|noun|a person who helps sick people get well|people|2|-|patient|The ___ checks my heart.
friend|noun|someone you like and who likes you|people|1|pal|enemy|My ___ plays with me.
family|noun|the people you live with and who care for you|people|3|-|-|My ___ eats dinner together.
cloud|noun|a white or gray puff in the sky made of water drops|weather|1|-|-|A ___ covers the sun.
storm|noun|bad weather with wind, rain and thunder|weather|1|tempest|calm|The ___ knocked down a tree.
bright|adjective|full of light|describing|1|shiny|dark|The sun is ___.
quiet|adjective|making little or no sound|describing|2|silent|loud|Be ___ in the library.
loud|adjective|making a lot of sound|describing|1|noisy|quiet|The drum is ___.
brave|adjective|not afraid to do hard things|feeling|1|bold|scared|The ___ firefighter saved the cat.
proud|adjective|happy about something you did well|feeling|1|-|ashamed|I was ___ of my drawing.
kind|adjective|nice and caring to others|feeling|1|nice|mean|It is ___ to share.
build|verb|to make something by putting parts together|action|1|make|break|We ___ a fort with blocks.
laugh|verb|to make happy sounds when something is funny|action|1|giggle|cry|The joke made me ___.
climb|verb|to go up using your hands and feet|action|1|-|-|Monkeys ___ trees.
whisper|verb|to speak very softly|action|2|murmur|shout|___ the secret in my ear.
begin|verb|to start|action|2|start|end|Let's ___ the game.
question|noun|something you ask to find out|school|2|-|answer|Raise your hand to ask a ___.
number|noun|a word or sign for how many|math|2|-|-|Seven is my lucky ___.
circle|noun|a round shape|math|2|ring|-|Draw a ___ for the sun.
""",
3: """
habitat|noun|the natural home of an animal or plant|science|3|home|-|A pond is a frog's ___.
predator|noun|an animal that hunts other animals for food|science|3|hunter|prey|The hawk is a ___.
energy|noun|the power to do work or make things move|science|3|power|-|Food gives us ___.
planet|noun|a large world that moves around a star|science|2|-|-|Earth is our ___.
fraction|noun|a part of a whole, like one half|math|2|-|-|One half is a ___.
measure|verb|to find out the size or amount of something|math|2|-|-|___ the table with a ruler.
estimate|verb|to make a careful guess about an amount|math|3|guess|-|___ how many beans are in the jar.
ancient|adjective|very, very old|describing|2|old|modern|The pyramids are ___.
enormous|adjective|very large|describing|3|huge|tiny|A whale is ___.
fragile|adjective|easy to break|describing|2|delicate|sturdy|Glass is ___.
curious|adjective|eager to learn or know|feeling|3|inquisitive|uninterested|The ___ kitten looked in the box.
furious|adjective|very angry|feeling|3|enraged|calm|He was ___ about the broken window.
nervous|adjective|worried or a little afraid|feeling|2|anxious|calm|I feel ___ before a test.
generous|adjective|happy to give and share|feeling|3|giving|selfish|The ___ girl shared her lunch.
gather|verb|to bring things together|action|2|collect|scatter|___ the leaves into a pile.
explore|verb|to travel to a place to learn about it|action|2|investigate|-|We ___ the cave with flashlights.
predict|verb|to say what you think will happen|action|2|forecast|-|Can you ___ the end of the story?
compare|verb|to look at how things are alike and different|action|2|-|contrast|___ the two leaves.
author|noun|a person who writes a book|literature|2|writer|reader|The ___ signed my book.
character|noun|a person or animal in a story|literature|3|-|-|The main ___ is a brave mouse.
setting|noun|where and when a story happens|literature|2|-|-|The ___ is a castle long ago.
continent|noun|one of the seven large areas of land on Earth|geography|3|-|-|Africa is a ___.
volcano|noun|a mountain that can blow out hot melted rock|geography|3|-|-|The ___ erupted.
desert|noun|a dry place with very little rain|geography|2|-|-|Camels live in the ___.
journey|noun|a long trip|travel|2|trip|-|The ___ took three days.
vehicle|noun|something that carries people or things, like a car|travel|3|-|-|A bus is a large ___.
rhythm|noun|a regular beat in music|music|2|beat|-|Clap to the ___.
instrument|noun|something you play to make music|music|3|-|-|A violin is an ___.
victory|noun|a win|sport|3|win|defeat|The team cheered its ___.
athlete|noun|a person who is good at sports|sport|2|-|-|The ___ ran a mile.
""",
4: """
hypothesis|noun|a guess that can be tested by an experiment|science|4|theory|-|Her ___ was that plants need light.
ecosystem|noun|all the living things in a place and how they connect|science|4|-|-|A coral reef is an ___.
photosynthesis|noun|how plants use sunlight to make food|science|5|-|-|Leaves make food by ___.
molecule|noun|the smallest piece of a substance that is still that substance|science|3|-|-|A water ___ has three atoms.
ratio|noun|a comparison of two amounts|math|3|proportion|-|The ___ of boys to girls is two to one.
variable|noun|a letter that stands for an unknown number|math|4|-|constant|In x plus 2, x is a ___.
democracy|noun|government by the people, who vote|government|4|-|dictatorship|In a ___, citizens elect leaders.
constitution|noun|the basic written laws of a country|government|4|charter|-|The ___ protects our rights.
citizen|noun|a person who belongs to a country|government|3|-|foreigner|Every ___ may vote at 18.
metaphor|noun|saying one thing is another, to compare them|literature|3|-|-|Time is a thief is a ___.
narrator|noun|the one who tells a story|literature|3|storyteller|-|The ___ is the girl herself.
theme|noun|the main message or lesson of a story|literature|1|message|-|The ___ of the book is friendship.
abundant|adjective|more than enough|describing|3|plentiful|scarce|Fish are ___ in the lake.
reluctant|adjective|not wanting to do something|feeling|3|unwilling|eager|He was ___ to jump in the cold pool.
anxious|adjective|worried and uneasy|feeling|2|nervous|calm|She was ___ about the test.
confident|adjective|sure of yourself|feeling|3|assured|insecure|A ___ speaker stands tall.
vivid|adjective|bright and clear|describing|2|brilliant|dull|She told a ___ story.
obvious|adjective|easy to see or understand|describing|3|clear|hidden|The answer was ___.
analyze|verb|to study something closely, part by part|action|3|examine|-|___ the data.
persuade|verb|to get someone to believe or do something|action|2|convince|discourage|She tried to ___ me to join.
contribute|verb|to give something to help|action|3|donate|withhold|Everyone can ___ to the food drive.
evaluate|verb|to judge how good or important something is|action|4|assess|-|___ your work before you turn it in.
migrate|verb|to move from one place to another, often with the seasons|action|2|relocate|stay|Birds ___ south for winter.
civilization|noun|a large group of people with cities, laws and culture|history|5|culture|-|Ancient Egypt was a great ___.
revolution|noun|a big change, often when people overthrow a government|history|4|revolt|-|The American ___ began in 1775.
latitude|noun|how far north or south a place is from the equator|geography|3|-|longitude|The ___ of the equator is zero.
peninsula|noun|land with water on three sides|geography|4|-|-|Florida is a ___.
tempo|noun|how fast or slow music is played|music|2|pace|-|The song has a fast ___.
strategy|noun|a plan to reach a goal|sport|3|plan|-|Our ___ was to pass the ball.
diligent|adjective|working hard and carefully|describing|3|hardworking|lazy|The ___ student finished early.
""",
5: """
ambiguous|adjective|having more than one possible meaning|describing|4|unclear|clear|The ending was ___.
benevolent|adjective|kind and wanting to do good|feeling|4|kind|malevolent|The ___ queen helped the poor.
candid|adjective|honest and direct|describing|2|frank|evasive|She gave a ___ answer.
meticulous|adjective|very careful about small details|describing|4|thorough|careless|He kept ___ notes.
pragmatic|adjective|dealing with things in a practical way|describing|3|practical|idealistic|A ___ plan works in real life.
resilient|adjective|able to recover quickly from hard times|feeling|4|tough|fragile|The ___ town rebuilt after the flood.
ephemeral|adjective|lasting a very short time|describing|4|fleeting|permanent|Fame can be ___.
eloquent|adjective|speaking well and persuasively|describing|3|articulate|inarticulate|She gave an ___ speech.
alleviate|verb|to make pain or a problem less severe|action|4|ease|worsen|Medicine can ___ the pain.
scrutinize|verb|to examine very closely|action|3|inspect|overlook|The judge will ___ the evidence.
advocate|verb|to speak in favor of something|action|3|support|oppose|They ___ for clean water.
undermine|verb|to weaken something little by little|action|3|weaken|strengthen|Rumors can ___ trust.
mitigate|verb|to make something less harmful|action|3|reduce|aggravate|Trees ___ flooding.
irony|noun|when what happens is the opposite of what is expected|literature|3|-|-|It was ___ that the fire station burned down.
protagonist|noun|the main character in a story|literature|4|hero|antagonist|The ___ must save the town.
allusion|noun|a short mention of a famous person, place or story|literature|3|reference|-|Calling him a Romeo is an ___.
catalyst|noun|something that speeds up a change|science|3|trigger|inhibitor|An enzyme is a ___.
osmosis|noun|how water moves through a thin membrane|science|3|-|-|Roots take in water by ___.
velocity|noun|speed in a certain direction|science|4|speed|-|The rocket's ___ increased.
legislation|noun|laws made by a government|government|4|law|-|New ___ protects workers.
sovereignty|noun|a country's full power to govern itself|government|3|independence|-|The nation fought for its ___.
inflation|noun|a general rise in prices over time|economics|3|-|deflation|___ makes bread cost more each year.
entrepreneur|noun|a person who starts a business|economics|4|-|-|The ___ opened a bakery.
renaissance|noun|a rebirth of art and learning, as in Europe long ago|history|3|revival|-|The ___ gave us Leonardo da Vinci.
propaganda|noun|information spread to push one point of view|history|4|-|-|Wartime posters were full of ___.
symphony|noun|a long piece of music for a full orchestra|music|3|-|-|The orchestra played a ___.
integrity|noun|being honest and having strong morals|feeling|4|honesty|dishonesty|A good leader needs ___.
hypocrisy|noun|saying one thing and doing another|feeling|4|-|sincerity|It is ___ to preach kindness and be cruel.
paradox|noun|a statement that seems to contradict itself but may be true|literature|3|contradiction|-|Less is more is a ___.
empathy|noun|understanding and sharing another person's feelings|feeling|3|compassion|indifference|She showed ___ for her friend.
""",
6: """
ubiquitous|adjective|found everywhere|describing|4|omnipresent|rare|Phones are ___ today.
esoteric|adjective|understood by only a few people|describing|4|obscure|mainstream|The lecture was ___.
obfuscate|verb|to make something unclear on purpose|action|3|obscure|clarify|The report tried to ___ the facts.
juxtaposition|noun|placing two things side by side to compare them|literature|5|contrast|-|The ___ of rich and poor was striking.
epistemology|noun|the study of knowledge and how we know things|philosophy|6|-|-|___ asks how we know what is true.
existentialism|noun|a philosophy about free choice and finding meaning|philosophy|6|-|-|Sartre is known for ___.
dichotomy|noun|a division into two opposite parts|philosophy|4|split|unity|There is a ___ between mind and body.
paradigm|noun|a model or pattern of thinking|philosophy|3|model|-|The discovery changed the ___.
hegemony|noun|leadership or control by one group over others|government|4|dominance|-|The empire's ___ lasted centuries.
bureaucracy|noun|a system of government with many rules and officials|government|4|administration|-|The ___ slowed the project.
jurisprudence|noun|the theory and study of law|government|4|-|-|She studied ___ in law school.
fiduciary|adjective|involving trust, especially with money|economics|4|-|-|A trustee has a ___ duty.
amortize|verb|to pay off a debt little by little|economics|3|-|-|They will ___ the loan over 30 years.
recession|noun|a time when a country's economy shrinks|economics|3|downturn|boom|Many lost jobs during the ___.
entropy|noun|a measure of disorder in a system|science|3|disorder|order|___ always increases in a closed system.
homeostasis|noun|the body keeping its inside conditions stable|science|5|equilibrium|-|Sweating helps with ___.
mitochondria|noun|the parts of a cell that make energy|science|5|-|-|The ___ are the powerhouse of the cell.
algorithm|noun|a step by step set of rules to solve a problem|math|4|procedure|-|The ___ sorts the list.
derivative|noun|the rate at which a quantity changes|math|4|-|integral|The ___ of speed is acceleration.
cognition|noun|the mental process of knowing and thinking|psychology|3|thought|-|Sleep improves ___.
catharsis|noun|a release of strong emotions|psychology|3|release|-|Tragedy gives the audience ___.
verisimilitude|noun|the quality of seeming true or real|literature|6|realism|-|The novel's ___ is impressive.
soliloquy|noun|a speech a character gives alone on stage|literature|4|monologue|dialogue|Hamlet's ___ begins, to be or not to be.
pedantic|adjective|too concerned with small rules and details|describing|3|nitpicking|-|The ___ editor fixed every comma.
magnanimous|adjective|generous and forgiving, especially to a rival|feeling|4|generous|petty|She was ___ in victory.
quintessential|adjective|the most perfect example of something|describing|4|typical|atypical|He is the ___ gentleman.
sycophant|noun|a person who flatters powerful people to gain favor|people|3|flatterer|-|Only a ___ praises every bad idea.
anthropology|noun|the study of human societies and cultures|science|5|-|-|She studied ___ in Peru.
vernacular|noun|the everyday language of ordinary people|literature|4|dialect|-|The poem uses the local ___.
zeitgeist|noun|the spirit or mood of a time|history|2|-|-|The song captured the ___ of the sixties.
""",
}

# grade | question | right answer | three wrong answers
TRIVIA = {
0: """
What sound does a cat make?|Meow|Moo|Oink|Quack
Which word is a color?|Blue|Dog|Cup|Run
Which animal says moo?|Cow|Duck|Cat|Fish
What do you see with?|Your eyes|Your nose|Your ears|Your hands
Which word starts with the letter B?|Ball|Cat|Sun|Hat
Which is a fruit?|Apple|Chair|Shoe|Car
What color is grass?|Green|Red|Purple|Black
Which word rhymes with cat?|Hat|Dog|Sun|Cup
Which animal can swim?|Fish|Cow|Horse|Cat
What is the opposite of big?|Small|Tall|Hot|Fast
How many letters are in the word dog?|3|2|4|5
Which word means a baby dog?|Puppy|Kitten|Calf|Chick
What comes out at night?|The moon|The sun|A rainbow|A lunch box
Which word starts with the letter S?|Sun|Moon|Tree|Bear
Which do you wear on your feet?|Shoes|A hat|Gloves|A scarf
""",
1: """
How many letters are in the alphabet?|26|20|24|30
What is the first letter of the alphabet?|A|B|Z|M
Which word rhymes with moon?|Spoon|Sun|Star|Cake
What is the opposite of hot?|Cold|Wet|Big|Up
Which word is an action word?|Jump|Table|Green|Happy
Which animal hops?|Frog|Fish|Snake|Cow
What is the last letter of the alphabet?|Z|Y|X|A
Which word starts with the same sound as fish?|Fan|Dish|Cat|Ship
Which is a vowel?|E|B|T|K
Which word means the same as happy?|Glad|Sad|Mad|Tired
What do bees make?|Honey|Milk|Bread|Juice
How many days are in a week?|7|5|10|12
Which word names a season?|Winter|Monday|Morning|Purple
What is the opposite of open?|Close|Begin|Up|Fast
Which word rhymes with king?|Ring|Queen|Crown|Hat
""",
2: """
What is a word that names a person, place or thing?|A noun|A verb|An adjective|A vowel
Which word is spelled right?|Friend|Freind|Frend|Frieand
What is the plural of child?|Children|Childs|Childes|Childrens
Which word means the opposite of loud?|Quiet|Noisy|Bright|Fast
How many vowels are there in English, not counting Y?|5|3|6|10
Which word is a describing word?|Fluffy|Run|Dog|Quickly
What is the past tense of go?|Went|Goed|Gone|Going
Which pair are sound-alike words?|Sea and see|Cat and dog|Big and small|Run and jump
What do you call a word that means the same as another word?|A synonym|An antonym|A rhyme|A noun
Which word has two syllables?|Rabbit|Cat|Strong|Dog
Which is a compound word?|Sunflower|Running|Happy|Teacher
What punctuation mark ends a question?|A question mark|A period|A comma|A dash
Which word comes first in ABC order?|Apple|Banana|Cherry|Grape
What is the opposite of begin?|End|Start|Open|Climb
What is a baby frog called?|A tadpole|A calf|A cub|A kitten
""",
3: """
What is an antonym?|A word with the opposite meaning|A word with the same meaning|A word that rhymes|A word that sounds the same
What does the prefix re mean?|Again|Not|Before|Under
Which word is a verb?|Explore|Ancient|Journey|Habitat
What is the main character in a story often called?|The protagonist|The setting|The theme|The plot
Which sentence uses their correctly?|Their dog is friendly.|Their is a dog.|The dog is over their.|Their going home.
What does the suffix less mean?|Without|Full of|Again|More
How many continents are there?|7|5|6|9
Which word is a synonym for enormous?|Huge|Tiny|Fragile|Quiet
What is a group of words with a subject and a verb called?|A sentence|A syllable|A prefix|A vowel
Which is a proper noun?|Texas|City|River|Mountain
Which word is spelled right?|Because|Becuase|Becaus|Beecause
What is the plural of leaf?|Leaves|Leafs|Leafes|Leavs
What are words like buzz and splash called?|Onomatopoeia|Similes|Homophones|Prefixes
What does a dictionary tell you?|What words mean|The weather|The time|The news
Which is a simile?|As brave as a lion|The lion roared|Lions are big|A lion's den
""",
4: """
What is a metaphor?|Saying one thing is another to compare them|A comparison using like or as|A word that sounds like its meaning|A story's lesson
Which word is an adverb?|Quickly|Quick|Quickness|Quicker
What does the Latin root aqua mean?|Water|Earth|Fire|Air
What is the theme of a story?|Its main message or lesson|Where it happens|Who tells it|How long it is
Which word means the opposite of abundant?|Scarce|Plentiful|Vivid|Huge
What does the prefix inter mean?|Between|Under|Across|Against
Which is a complete sentence?|The diligent student finished early.|Finished early.|The diligent student.|Because she finished.
What is personification?|Giving human traits to things that are not human|Repeating the first sound of words|A big exaggeration|A short mention of a famous story
Which word is a conjunction?|Because|Quickly|Under|Happy
What does the Greek root bio mean?|Life|Sound|Light|Earth
Which sentence is in the past tense?|They migrated south.|They migrate south.|They will migrate south.|They are migrating south.
What is alliteration?|Repeating the first sound in nearby words|Words that rhyme|Opposite words|A comparison using like
What does the root graph mean?|Write or draw|Hear|Carry|See
Which word has a silent letter?|Knight|Night|Hat|Run
What is hyperbole?|A big exaggeration|A quiet whisper|A true fact|A question
""",
5: """
What is irony?|When the opposite of what is expected happens|A comparison using like|A story's setting|A rhyme scheme
What is a protagonist's opponent called?|The antagonist|The narrator|The author|The chorus
Which word means lasting a very short time?|Ephemeral|Ubiquitous|Resilient|Candid
What is an oxymoron?|Two opposite words together, like jumbo shrimp|A long speech|A rhyming couplet|A list of three
Who wrote Romeo and Juliet?|William Shakespeare|Charles Dickens|Mark Twain|Jane Austen
What does the Latin root bene mean?|Good or well|Bad|Many|Self
Which word is a synonym for candid?|Frank|Secretive|Careless|Gloomy
What is a sonnet?|A 14 line poem|A three line poem|A long novel|A short play
What does the root chron mean?|Time|Sound|Water|Light
What does the prefix mal mean?|Bad|Good|Many|Around
Which sentence is in the passive voice?|The ball was thrown by Sam.|Sam threw the ball.|Sam will throw the ball.|Throw the ball, Sam.
What is an allusion?|A short mention of a famous person, place or story|A false belief|A big exaggeration|A sound word
What is the plural of crisis?|Crises|Crisises|Crisis|Crisi
Which word means to make less severe?|Alleviate|Aggravate|Scrutinize|Advocate
What does the Greek root phil mean?|Love|Fear|Write|Light
""",
6: """
What does ubiquitous mean?|Found everywhere|Very rare|Very old|Hard to see
What is epistemology the study of?|Knowledge|Insects|Money|Rocks
What is a soliloquy?|A speech a character gives alone on stage|A song for two voices|A short poem|A list of characters
Which word means a model or pattern of thinking?|Paradigm|Paradox|Parable|Parody
What does the Latin phrase ad hoc mean?|For this purpose only|Forever|Before the war|After death
What is the study of word origins called?|Etymology|Entomology|Ecology|Ethnology
Which word means to make something unclear on purpose?|Obfuscate|Elucidate|Amortize|Corroborate
What does zeitgeist mean?|The spirit of a time|A ghost story|A kind of clock|A German song
What is a sycophant?|A person who flatters powerful people|A musician|A doctor|A traveling poet
Who wrote the novel Moby Dick?|Herman Melville|Ernest Hemingway|Edgar Allan Poe|Virginia Woolf
What does the prefix pseudo mean?|False|True|Many|Small
Which word means generous and forgiving toward a rival?|Magnanimous|Pedantic|Esoteric|Petulant
What is the plural of thesis?|Theses|Thesises|Thesi|Thesis
What does the term hegemony mean?|Control by one group over others|Equal sharing of power|A kind of poem|A medical cure
Which language gave English the word kindergarten?|German|French|Spanish|Italian
""",
}

# grade | rhyming words, the first few are the easiest
RHYMES = {
0: ["cat hat bat mat rat", "dog log frog fog", "sun run fun bun", "bee tree see knee", "car star far jar", "cake lake bake make"],
1: ["ball tall wall call fall", "ring sing king wing", "boat coat goat float", "moon spoon soon noon", "light night bright kite"],
2: ["train rain brain chain", "bear chair hair pair", "snake lake cake rake", "clown down town crown", "mouse house blouse"],
3: ["thunder wonder under plunder", "nation station creation", "giggle wiggle jiggle", "flower power tower shower"],
4: ["delight insight polite ignite", "relation creation foundation", "despair repair compare prepare"],
5: ["reflection connection direction protection", "humanity sanity vanity", "commotion emotion devotion promotion"],
6: ["conviction prediction affliction restriction", "complexity perplexity convexity", "ambition tradition condition position"],
}

# grade | word | clue | sound-alike word | clue
HOMOPHONES = {
1: ["sea|the ocean|see|to look with your eyes", "two|the number 2|too|also"],
2: ["bear|a big furry animal|bare|with nothing on", "flower|a blossom|flour|powder for baking bread", "right|the opposite of left|write|to put words on paper", "night|when it is dark|knight|a soldier in armor"],
3: ["their|belonging to them|there|in that place", "peace|when there is no war|piece|a part of something", "weather|rain or sun outside|whether|if", "break|to smash|brake|to slow a car"],
4: ["principal|the head of a school|principle|a basic rule or belief", "affect|to change or influence something|effect|a result", "stationary|not moving|stationery|writing paper"],
5: ["complement|something that completes|compliment|words of praise", "capital|a city where the government is|capitol|the building where lawmakers meet", "discreet|careful and private|discrete|separate and distinct"],
6: ["cite|to quote as evidence|site|a place or location", "elicit|to draw out a response|illicit|not allowed by law", "allude|to mention indirectly|elude|to escape or avoid"],
}

# grade | first part | second part | whole word
COMPOUNDS = {
0: ["sun|flower|sunflower", "rain|bow|rainbow", "cup|cake|cupcake", "foot|ball|football"],
1: ["snow|man|snowman", "bed|room|bedroom", "butter|fly|butterfly", "star|fish|starfish"],
2: ["tooth|brush|toothbrush", "play|ground|playground", "fire|fighter|firefighter", "pop|corn|popcorn"],
3: ["back|pack|backpack", "water|fall|waterfall", "earth|quake|earthquake", "head|light|headlight"],
4: ["break|through|breakthrough", "land|mark|landmark", "frame|work|framework", "under|ground|underground"],
5: ["hand|writing|handwriting", "count|down|countdown", "out|come|outcome", "wide|spread|widespread"],
6: ["life|time|lifetime", "with|stand|withstand", "over|sight|oversight", "where|withal|wherewithal"],
}

# grade | prefix | meaning | word | base word
PREFIXES = {
2: ["un|not|unhappy|happy", "re|again|redo|do"],
3: ["pre|before|preview|view", "dis|not, or the opposite of|disagree|agree", "mis|wrongly|misspell|spell"],
4: ["sub|under|submarine|marine", "inter|between|international|national", "trans|across|transport|port"],
5: ["anti|against|antisocial|social", "mal|bad|malfunction|function", "circum|around|circumnavigate|navigate"],
6: ["pseudo|false|pseudoscience|science", "hyper|over, or beyond|hyperactive|active", "omni|all|omnipresent|present"],
}

# grade | suffix | meaning | word | base word
SUFFIXES = {
2: ["ful|full of|helpful|help", "less|without|careless|care"],
3: ["er|a person who|teacher|teach", "ly|in a way that is|quickly|quick", "est|the most|tallest|tall"],
4: ["ment|the act or result of|movement|move", "ness|the state of being|kindness|kind", "able|able to be|readable|read"],
5: ["ize|to make|modernize|modern", "ous|full of|dangerous|danger", "ist|a person who does|artist|art"],
6: ["ism|a belief in|idealism|ideal", "ify|to make|simplify|simple", "esque|in the style of|picturesque|picture"],
}

# grade | one | more than one
PLURALS = {
0: ["cat|cats", "dog|dogs", "box|boxes", "bus|buses"],
1: ["cup|cups", "fox|foxes", "dish|dishes", "bird|birds"],
2: ["child|children", "mouse|mice", "foot|feet", "tooth|teeth", "baby|babies"],
3: ["goose|geese", "leaf|leaves", "knife|knives", "man|men", "wolf|wolves"],
4: ["cactus|cacti", "ox|oxen", "person|people", "sheep|sheep", "hero|heroes"],
5: ["crisis|crises", "phenomenon|phenomena", "criterion|criteria", "analysis|analyses"],
6: ["thesis|theses", "curriculum|curricula", "alumnus|alumni", "appendix|appendices", "fungus|fungi"],
}

# grade | now | in the past
PAST = {
0: ["jump|jumped", "play|played", "run|ran", "eat|ate"],
1: ["walk|walked", "sit|sat", "hop|hopped", "see|saw"],
2: ["go|went", "swim|swam", "sing|sang", "make|made", "give|gave"],
3: ["catch|caught", "teach|taught", "write|wrote", "fly|flew", "think|thought"],
4: ["seek|sought", "freeze|froze", "bite|bit", "lead|led", "drink|drank"],
5: ["forsake|forsook", "strive|strove", "weave|wove", "arise|arose"],
6: ["smite|smote", "slay|slew", "tread|trod", "beseech|besought", "shrink|shrank"],
}

SENTENCES = {
0: ["The cat is big.", "I like my dog.", "The sun is hot."],
1: ["We play in the park.", "The bird can sing.", "I eat red apples."],
2: ["My friend has a blue bike.", "The frog jumped into the pond.", "We read books at the library."],
3: ["The curious kitten explored the garden.", "Volcanoes can erupt without warning.", "The author signed every book."],
4: ["Plants make food through photosynthesis.", "Citizens vote in a democracy.", "The diligent student finished early."],
5: ["The resilient town rebuilt after the flood.", "Her eloquent speech moved the crowd.", "Inflation makes prices rise over time."],
6: ["The algorithm sorts the data efficiently.", "Entropy in a closed system always increases.", "The novel captured the zeitgeist of its era."],
}


# Proper nouns (names of one special person, place or thing) and common nouns.
PROPER = ["Texas", "Monday", "July", "Paris", "Sarah", "Africa", "Florida", "Friday", "London", "Mexico", "December", "Michael", "Canada", "Tuesday", "Chicago", "Emma", "Ohio", "March", "Japan", "Saturn"]
COMMON = ["city", "day", "month", "river", "girl", "country", "state", "boy", "planet", "school", "dog", "teacher", "lake", "mountain", "street", "book", "ocean", "tree", "house", "song"]

# grade | two words with the same letters
ANAGRAMS = {
1: ["cat|act", "top|pot", "ear|are", "tea|eat"],
2: ["stop|pots", "save|vase", "meat|team", "evil|live"],
3: ["listen|silent", "earth|heart", "night|thing", "below|elbow"],
4: ["state|taste", "dusty|study", "angel|glean", "lemon|melon"],
5: ["master|stream", "cinema|iceman", "danger|garden", "secure|rescue"],
6: ["triangle|integral", "parental|paternal", "creative|reactive", "dormitory|dirtyroom"],
}

# grade | sentence without its last mark | the mark (period, question mark, exclamation mark)
PUNCT = {
0: ["I like cake|period", "Do you like dogs|question mark", "Wow, look at that|exclamation mark"],
2: ["Where is my hat|question mark", "The sun is hot today|period", "Watch out for the car|exclamation mark", "Can we go to the park|question mark"],
3: ["What time does the movie start|question mark", "My sister plays the violin|period", "Hooray, we won the game|exclamation mark", "Have you ever seen a volcano|question mark"],
4: ["Why do birds migrate in the fall|question mark", "The citizens voted for a new mayor|period", "That was the best concert ever|exclamation mark"],
5: ["How does inflation affect prices|question mark", "The protagonist finally returned home|period", "What an eloquent speech that was|exclamation mark"],
6: ["Is the algorithm efficient enough|question mark", "The lecture covered epistemology|period", "What a brilliant juxtaposition|exclamation mark"],
}

# Silly Story Maker: grade | story. Blanks are in braces, like {animal}.
STORIES = {
0: ["One day a {color} {animal} ate a big {food}. It said {silly sound}! Then it went to sleep in a {thing}.",
    "My {animal} likes to {action word}. It is very {describing word}. We play with a {color} {thing} every day."],
1: ["At the zoo I saw a {describing word} {animal} eating {food}. It jumped on a {thing} and yelled {silly sound}!",
    "My best friend {name} has a pet {animal} named {silly name}. It can {action word} faster than a {thing}!"],
2: ["Last summer, {name} went to the {place} with a {describing word} {animal}. They ate {number} bowls of {food} and laughed until their {body part} hurt.",
    "The teacher brought a {color} {thing} to school. When she opened it, {number} {animal}s jumped out and began to {action word} around the room!"],
3: ["Breaking news! A {describing word} {animal} has been spotted at the {place}. Witnesses say it was wearing a {color} {thing} and singing about {food}. Scientists are {feeling} and plan to {action word} it tomorrow.",
    "On my journey to the {place}, I packed {number} {food}s, a {describing word} map, and my lucky {thing}. Halfway there, a {animal} stole my {body part} warmer! I shouted {silly sound} and chased it for {number} miles."],
4: ["Dear Diary, today our class did a science experiment. My hypothesis was that a {describing word} {animal} could {action word} for {number} minutes. Instead, it turned {color} and ate the teacher's {food}. Everyone was {feeling}.",
    "The mayor of {place} has made a new law: every citizen must carry a {color} {thing} and {action word} twice a day. Anyone caught eating {food} on Tuesdays will be turned into a {animal}!"],
5: ["In a shocking turn of events, the {describing word} protagonist, {name}, discovered that the ancient {thing} was really a {animal} in disguise. Filled with {feeling} feelings, {name} decided to {action word} all the way to the {place}, carrying only {number} pieces of {food}.",
    "Our school's new motto is: Always {action word}, never {action word}. The principal explained it while wearing a {color} {thing} on {body part}, which most students found {describing word}."],
6: ["Abstract: This paper explores the {describing word} relationship between {food} and the {animal} population of {place}. Using {number} interviews and one {color} {thing}, we conclude that most professors would rather {action word} than grade papers. Further research is {feeling}.",
    "Welcome to orientation! At this university, every freshman must {action word} across the {place} while holding a {describing word} {thing}. The dean, {name}, will reward the winner with {number} years of free {food}."],
}

# Suggestions for each kind of blank (on a phone, and for anyone who wants
# Marshall to pick). Comma separated; plain words may be split by spaces.
STORY_WORDS = {
"animal": "giraffe penguin hippo kangaroo octopus llama hamster dinosaur",
"food": "spaghetti pickle pancake taco broccoli cupcake meatball popcorn",
"color": "purple orange green pink silver golden blue red",
"thing": "trampoline toaster umbrella bathtub skateboard teapot backpack sock",
"action word": "dance wiggle sneeze hop gallop tiptoe yodel cartwheel",
"describing word": "sparkly grumpy enormous tiny fuzzy squishy brave sneaky",
"silly sound": "boing kapow yikes wahoo ribbit splat zoinks beep",
"name": "Cristy Marshall Josh Carol Bob Luna Max Zoe",
"silly name": "Sir Wiggles,Captain Fluff,Noodle,Pickles,Professor Beans",
"place": "moon library swimming pool castle volcano supermarket jungle bakery",
"number": "three,seven,twelve,forty-two,one hundred,nine,five,a million",
"body part": "elbow nose knee ear toe belly eyebrow chin",
"feeling": "excited confused grumpy amazed nervous delighted puzzled sleepy",
}


# Word Hunt: scene | place in the scene | things there, each "thing=clue".
# In the first grades you look for the thing's name; later, for its clue.
SCENES = [
"Kitchen|the counter|toaster=it makes bread warm and crunchy,cup=something you drink from,spoon=you eat soup with it",
"Kitchen|the fridge|milk=a white drink from cows,cheese=a yellow food made from milk,egg=a hen lays it",
"Kitchen|the sink|sponge=it soaks up water for washing,soap=it makes bubbles and gets things clean,towel=a cloth to dry things",
"Kitchen|the table|plate=a flat dish for food,fork=it has points for picking up food,napkin=you wipe your mouth with it",
"Kitchen|the cupboard|flour=powder for baking bread,honey=sweet and sticky, made by bees,pan=you cook food in it on the stove",
"Kitchen|the oven|pizza=flat bread with cheese on top,cake=a sweet treat for birthdays,mitt=it keeps your hand safe from heat",
"Park|the bench|newspaper=it has the news printed on it,pigeon=a gray bird that walks around the city,umbrella=it keeps the rain off you",
"Park|the slide|ladder=you climb up it, step by step,kite=it flies on a string in the wind,ball=a round toy to throw and kick",
"Park|the pond|duck=a bird that swims and quacks,frog=a green animal that hops,lily=a flower that floats on water",
"Park|the big tree|squirrel=a furry animal with a bushy tail,nest=a bird's home made of twigs,acorn=the nut of an oak tree",
"Park|the sandbox|bucket=you carry sand or water in it,shovel=you dig with it,truck=a toy that carries loads",
"Park|the path|bicycle=it has two wheels and pedals,dog=a pet that barks,leaf=it falls from trees in autumn",
"Classroom|your desk|pencil=you write with it and can erase it,eraser=it rubs out pencil marks,ruler=you measure with it",
"Classroom|the bookshelf|dictionary=a book that tells what words mean,atlas=a book of maps,globe=a round map of the Earth",
"Classroom|the board|marker=a thick pen for the board,clock=it tells the time,calendar=it shows the days and months",
"Classroom|the cubbies|backpack=a bag you carry on your back,lunchbox=you carry your lunch in it,jacket=a coat you wear when it is cool",
"Classroom|the window|plant=a living thing that grows in a pot,blinds=they cover the window to block light,fish=it swims in a tank",
"Classroom|the teacher's desk|apple=a crunchy red or green fruit,stapler=it joins papers together,scissors=you cut paper with them",
"Beach|the towel|sunglasses=they protect your eyes from bright sun,sunscreen=lotion that stops sunburn,book=you read it",
"Beach|the sandcastle|shell=a hard home left by a sea animal,flag=a cloth on a pole,crab=it walks sideways and has claws",
"Beach|the cooler|lemonade=a sweet and sour yellow drink,sandwich=food between two slices of bread,ice=frozen water",
"Beach|the waves|surfboard=you ride waves on it,dolphin=a smart sea animal that jumps,seaweed=a green plant from the sea",
"Beach|the big umbrella|chair=a seat with a back,radio=it plays music and news,hat=you wear it on your head",
"Beach|the rocks|starfish=a sea animal shaped like a star,seagull=a white bird at the beach,pebble=a small smooth stone",
"Bedroom|the bed|pillow=a soft thing for your head,blanket=it keeps you warm in bed,teddy=a soft toy bear",
"Bedroom|the closet|shoes=you wear them on your feet,dress=clothing in one piece, with a skirt,hanger=clothes hang on it",
"Bedroom|the toy box|puzzle=pieces that fit together into a picture,robot=a machine that can move by itself,drum=you beat it to make music",
"Bedroom|the dresser|socks=you wear them inside your shoes,brush=you smooth your hair with it,mirror=you see yourself in it",
"Bedroom|the shelf|trophy=a prize for winning,lamp=it gives light,camera=it takes pictures",
"Bedroom|under the bed|slipper=a soft shoe for indoors,flashlight=a small light you carry,marble=a small glass ball",
"Zoo|the lion den|lion=a big cat with a mane,bone=a hard white part inside a body,rock=a big hard stone",
"Zoo|the monkey house|monkey=it swings from trees,banana=a long yellow fruit,rope=a thick string for climbing",
"Zoo|the penguin pool|penguin=a black and white bird that cannot fly,fish=it swims and has fins,iceberg=a huge piece of floating ice",
"Zoo|the gift shop|postcard=a card with a picture, for mailing,keychain=it holds your keys together,map=a drawing that shows where places are",
"Zoo|the snack stand|popcorn=puffed corn you eat as a snack,pretzel=a twisted salty snack,juice=a drink made from fruit",
"Zoo|the bird cage|parrot=a colorful bird that can copy words,feather=birds are covered in them,owl=a bird awake at night",
]


def esc(s):
    return s.replace("\\", "\\\\").replace('"', '\\"')


def lines_of(block):
    return [l.strip() for l in block.strip().splitlines() if l.strip()]


def main():
    out = ["// Made by tools/make_data.py. Do not change this file by hand: change",
           "// the lists in tools/make_data.py and run it again.", ""]

    def arr(name, items):
        out.append("string[] %s = {" % name)
        out.append(",\n".join('\t"%s"' % esc(i) for i in items))
        out.append("};")
        out.append("")

    words = []
    for g, block in WORDS.items():
        for l in lines_of(block):
            f = l.split("|")
            assert len(f) == 8, l
            assert "___" in f[7], l
            words.append("%d|%s" % (g, l))
    arr("DATA_WORDS", words)
    trivia = []
    for g, block in TRIVIA.items():
        for l in lines_of(block):
            assert len(l.split("|")) == 5, l
            trivia.append("%d|%s" % (g, l))
    arr("DATA_TRIVIA", trivia)
    for name, table in (("DATA_RHYMES", RHYMES), ("DATA_HOMOPHONES", HOMOPHONES),
                        ("DATA_COMPOUNDS", COMPOUNDS), ("DATA_PREFIXES", PREFIXES),
                        ("DATA_SUFFIXES", SUFFIXES), ("DATA_PLURALS", PLURALS),
                        ("DATA_PAST", PAST), ("DATA_SENTENCES", SENTENCES)):
        arr(name, ["%d|%s" % (g, x) for g, xs in table.items() for x in xs])
    arr("DATA_PROPER", PROPER)
    arr("DATA_COMMON", COMMON)
    for name, table in (("DATA_ANAGRAMS", ANAGRAMS), ("DATA_PUNCT", PUNCT), ("DATA_STORIES", STORIES)):
        arr(name, ["%d|%s" % (g, x) for g, xs in table.items() for x in xs])
    arr("DATA_SCENES", SCENES)
    arr("DATA_STORY_WORDS", ["%s|%s" % (k, v if "," in v else ",".join(v.split())) for k, v in STORY_WORDS.items()])
    path = os.path.join(os.path.dirname(__file__), "..", "src", "word_data.nvgt")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    print("words %d, trivia %d" % (len(words), len(trivia)))


if __name__ == "__main__":
    main()
