# First chair

A realistic 3D snowboarding game that runs in the browser. It is one HTML file plus its music, with no build step, drawn with [Three.js](https://threejs.org).

## Play

Open `index.html` in a browser. You need to be online, because Three.js and the fonts load from the web.

## Worlds

- **Mountain**: 2.5 km of snow with a bowl, forest, gully and slopestyle park. Conditions are bluebird, last light, storm and night, when floodlights line the run and your board glows
- **Neon City**: a rainy night run on a hoverboard over rooftops, streets, a storm drain and an elevated line, with huge gaps to clear, taxis to dodge, giant ramps up to fat rails that climb the fronts of buildings, a line across the rooftops, and two giant live rails that carry you over breaks in the street

## Music and sound

Basement Bassline, Flat Tire, Leave the Lights On, Last Echo, Tech Closer, Still Here When It Slows Down, Golden Hour Glide, Funky Lullaby, Golden Hour Glide 2, Powder Reggae, Powder Reggae 2 and Island Breeze Dub, by BackRoomSociety, made with Suno. The game beat-matches the dance tracks and mixes from one to the next. The slower tracks, from Golden Hour Glide on, fade in and out instead.

Browsers block audio files on a page opened straight from disk, so to hear the music, run `python3 -m http.server` in this folder and open `http://localhost:8000`.

The rail hits are synthesized from scratch by `tools/make_rail_hits.py`, which models a struck steel tube. Change its numbers and run it again for a different pipe. The files are dry: the game adds the outdoors live, with different echoes for open snow, trees, rooftops, streets and the storm drain (`SPACES` in `index.html`).

A racer who goes down lets out the Wilhelm scream, from [Freesound sound 64940](https://freesound.org/s/64940/) by Syna-Max. Replace `sfx/wilhelm.mp3` to use a different one.

## Modes

- **Drop in**: a timed 2.5 km run with gates, racing the ghost of your best run
- **The Peak** (mountain only): a summit high over the valley with cliffs, a couloir and a speed trap at the bottom. Race AI racers down it, or ride alone for top speed
- **Chair 1** (mountain only): a chairlift you ride back up from the valley, in free ride or from the results screen. Choose "Get lifted" on the way and the reggae drifts in and the next run is a bit slower until it wears off
- **Tusk Mountain**: a world of its own. Take the gondola from Main Lodge past McCoy Station to the summit, then drop off the Peak. At the summit you see yourself arrive through the eyes of the liftie. The run sweeps across a wide face with side hits all the way down, splits around the couloir (take the wide shoulder instead), and has two cuts straight through the trees that are quicker if you don't hit one. Two more runs leave from the top: **Road Runner** winds down the left through banked bends, and **Dave's Run** is the wide, rolling one on the right with four jumps in the middle. Both come back in above Main Lodge, where the village and the park split off. All three count in the summit race
- **Skis or snowboard**: pick either in the menu. Same physics, with poles you plant and push with
- **Lone Wolf Pass**: a third world, smaller and steeper. Seven runs off the Powder Debt chair. Glory Hole, Tranquility, Alberta Face and Treasure Falls are plain runs; The Howler (superpipe), The Pack (boardercross) and Big Bad Wolf (gigantic slopestyle) are made up for the game. Each run is timed, with your best kept
- **The Main Park** is part of Tusk Mountain: ride from the summit, cross the flat at Main Lodge and go under the DROP IN gate, or turn right for the gondola. At the bottom, wait for the chair back up the park or press Create for the gondola to the summit
- **Tusk Mountain slopestyle**: a contest course with four rows of rails and boxes and three kickers with 85 to 120 ft gaps and steep landings, ending on the money booter, judged out of 100 in front of a crowd
- **Lone Wolf Pass slopestyle**: 60, 65 and 70 ft kickers and four rows, with logs, a culvert and a barn wall
- **Boardercross** on both mountains: banked bends, rollers and tables against the AI racers. Tusk Mountain's is 2.4 km long and 34 m wide, with 12 m berms and tables you can fly for over three seconds
- **Race**: against 1 to 10 AI racers, or alone. On the mountain it's a boardercross course of rolling banks, rollers and jumps. In Neon City it's the whole street, gaps, giant rails, taxis and all. You can punch racers to knock them down
- **Free ride**: the whole mountain, no clock. On Tusk Mountain and Lone Wolf Pass the Lift button (or Create) also takes you to the contest courses, where you can lap the jump line, and the gondola or chair brings you back up
- **Slopestyle** (mountain only): three big kickers into six rows of rails and boxes, scored on tricks
- **Slopestyle comps**: the Locals' Jam on the Mountain, the Lone Wolf Open and the Tusk Mountain Grand Final. Two or three judged runs against five to nine riders who ride the same course, best run counts, and the top three split the purse. Punch a rival and it costs them points. Friends in a room can enter one together. The fields and purses are in `COMPS` in `index.html`
- **Season**: the Locals' Jam, the Lone Wolf Open, the Knuckle Huck, the Loading Dock Jam and the Tusk Mountain Grand Final in order, against the same seven riders, with points for every place and double at the final. They keep their form, one of them is your rival, and they remember: a rider you beat comes back sharper, and one you punched sharper still. Sponsors ask for you as you do well. Sign one at a time: each pays for something different and brings a jacket, and two bring a board you can't buy. Every season is harder than the last. Leave before the last run and that event starts over. It's saved in your browser. The events, points and sponsors are in `SEV`, `SPT` and `SPON`
- **Van life**: in a season you live in a van and drive from one comp to the next. What you win on the tour, and what your sponsor pays, is road money, and only road money buys gas and food. A season starts with $120 and a little gas. A win gets you to the next event; a low finish usually doesn't. Short of gas, anything you earn on ordinary runs goes in the van until you can leave, or you can get a tow and miss the event for no points. Your savings pay for seven things to fix up the van, and each one shows on it. What is left in the van after the last event goes to your savings. The numbers are in `VUP`, `VLEG`, `GAS` and `ROAD0`
- **Today's challenge**: one goal on one course, the same for everybody, new at midnight. It pays $250 the first time you make it each day. The goals are in `GOALS`

The ends of the board are live on rails. A nose that's slightly too low bends against the end, catches, and springs you up on to it, at the cost of some speed and balance. A crooked landing drags the tip straight, and a fast, badly angled one hooks it and throws you. The numbers are in `NOSE`, `AIRT` (twist in the air), `LEGS` (pushing the board out) and `POP` (light on the rider).

## Lines

Tricks that follow each other link into one line. Every different trick makes the whole line worth a quarter more, up to four times over, and a repeat is worth less. On plain snow you have a couple of seconds to start the next trick. The clock waits while you are in the air, on a rail, in a manual or in a butter, so those are how you get from one jump to the next. Ride it out and it counts. Fall and it is gone. `LINE.win` sets how long you have

## Controls

| Keyboard | Phone, held sideways | What it does |
|---|---|---|
| ← → or A / D | Stick | Steer, or spin in the air |
| ↑ or W | Stick up, △ | Tuck. In the air, the stick goes over the nose |
| ↓ or S | Stick down | Brake, or over the tail in the air |
| B + ← or → in the air | | Backflip or front flip |
| Z / X | L1 / R1 | Twist your upper body. Hold to spin on rails |
| ⌘ or Space | ✕ | Hold to load your legs, let go to jump |
| B + ↓ or ↑ | ○ + stick down or up | Tail or nose manual |
| B + ↓ + ← or → | ○ + stick down and to a side | Butter |
| Q, E, F | ○, □, △ in the air | Melon, indy and method grabs |
| C | □ | Punch the nearest rider |
| L, 1 to 7 | Lift button | Take the lift to a new spot in free ride |
| V | View button | Go through the views: far, close behind the rider, first person |
| H | Wipe your goggles | In first person, with the blade on the glove's thumb |
| N | Next track | Mix into the next track |
| Z + X, pointed uphill | L1 + R1 | Snowmobile tow in free ride |
| R / M / Esc | Buttons at the top | Reset, mute, menu |

On Windows, use Space to jump.

## PS5 controller

Plug it in or pair it, then press any button. The left stick is the board and the right stick is the rider's body.

| Control | On snow | In the air | On rails |
|---|---|---|---|
| Left stick | Carve, forward to tuck, back to brake | Flips, see below | Rotate |
| Right stick | Moves the rider: with R2 held, sideways winds up for a spin. Back and forward shifts his weight. Without R2, sideways pushes the tail out that way and sprays snow; hard over stops you | Points the board left or right, tweaks the nose up or down; with L1 or R1, picks the grab | Pushes the board around under you, and balances you. With L2, back or forward presses the tail or nose |
| R2 | Hold to load, let go to jump | | Hold, let go to jump off |
| L2 + right stick back or forward | Tail or nose manual | | |
| L2 + right stick left or right | Slash: kick the tail out and spray snow | | |
| L2 + half circle on the right stick | Turn to switch and back | | |
| L2 + left stick forward or back | Nose or tail butter | | |
| L1 / R1 | | Grab, picked with the right stick | |
| L1 + R1, pointed uphill | In free ride, a snowmobile tows you up at three times your speed. Hold to stay on the rope | | |

**Spins** are set before takeoff. Hold R2, wind the right stick one way, then flick it the other way at the lip as you let go: wind right, spin left. Without R2 nothing winds up. The longer you wind up, the more you spin. How long you hold R2 sets the jump. On flat ground a quick tap gives a 180 and a longer one a 360, and never more. Off a big jump there is time for bigger spins. The spin keeps the speed it left with, so a hard wind-up with a full pop goes past the mark and a lazy one comes up short. Put it right on the way: push the left stick the way you are spinning to pull in and come round quicker, or against it to open up and nearly stop (on keys, left and right). Well short or well past and you fall. Half a load clears a small kicker and a full load the biggest gaps.

**Flips** are on the left stick. Load R2, hold the stick one way into the jump, and flick it the other way as you let go. The rider goes over the way you throw it. To the sides, only a full push counts, both ways. Or keep it simple off a jump and hold all the way left or right through the pop: he goes over that way, a little slower. On flat snow that is just a turn. Side to side takes him over his heels or toes: in regular, right to left is a backflip and left to right is a front flip, and riding switch they swap. Back to front goes over the nose (a tamedog), front to back over the tail (a wildcat). On skis, side to side is a lincoln loop. Nothing lands a flip for you. He leaves with the turn you threw and keeps it: hold the stick the way he is turning to tuck and go round quicker, let go to coast, and push the opposite way to slow it down. A bit out and he rides it off with less speed. Come down on his back or his head and he falls. You can throw one anywhere, but off flat ground it takes a full pop or plenty of speed to get it all the way round. Hold the stick the way he is turning and he goes round twice if there is air for it, or three times off the biggest kickers.

**Pointing the board** is the left stick in the air. It turns up to flat across and stays there until you let go, so you can land on a rail at the angle you want. On snow a slightly crooked landing skids round straight and rides on. Further out it washes out from under you, and flat across catches the edge.

**Grabs**, by right stick direction while holding L1 or R1: forward nose, forward right japan, right method, back right stalefish, back tail, back left truck driver, left mute, forward left crail. Centred, L1 is a melon and R1 an indy.

**Manuals** use a balance meter. Hold L2 and the board rises with the right stick, so ease it in and out to stay near the middle. The orange end is a fall, and letting go of either sets the board down. Sweep the stick round the rim instead and it becomes the turn to switch.

**Wallrides** only hold you while you push into the wall with the right stick, or with the arrow keys. Ease off and you slide down the face and off the bottom, sooner if you came in slow.

Pull the right stick back on the way up a jump and push it forward at the lip to throw the rider over it for a bigger launch.

□ punches, a tap on △ resets and a tap on ○ joins a friend's race. Hold △ for two seconds (or R, or the Reset button) to go back above the last jump, rail or pipe, and hold ○ (or T) to go to the top of the run. Create takes the lift in free ride, pressing the touchpad goes through the views (far, close behind the rider, first person), clicking R3 mixes into the next track and L3 into the previous one, clicking both together wipes your goggles in first person, and Options opens the menu. In the menu, L1 or R1 changes world and left or right on the D-pad changes conditions.

Push the right stick left or right and the rider leans into that side and digs the edge in. On its own it builds a slow carve, turning about the middle of the board. With the left stick the same way it is a hard carve with a deep track. Held hard over on its own for about a second, he comes round to a stop. The tail slides a little as it goes and pushes snow. Against the left stick it slides right out instead, and L2 with the right stick is the quick slash. After a jump or a rail, let the stick come back to the middle first. Push the left stick forward to go again.

With Tusk Mountain or Lone Wolf Pass picked in the menu, and □ starts free ride, △ slopestyle and ○ boardercross. On Tusk Mountain, Create starts at the summit. The start screen lists every drop spot under "Or start from", the village and Gap Street included: click one, or on Tusk Mountain and Lone Wolf Pass move with D-pad up and down and press □.

**On the big jumps** the rider checks his speed between hits, so hands off lands you just past the knuckle. Tuck to go deeper, and load and release R2 at the lip to go higher.

**Rails** are physics, with nothing pulling you on. The ramps stop short, so you line up straight, come in around 25 mph, load R2 and let go at the lip. Your sideways drift, spin and speed all come onto the rail with you: too crooked and you slide off the side, too low and you catch the nose, too much speed or pop and you overshoot. You can also hit them from the side: come in on a slant, pop just before it, and the board slides up on top. Cross too fast and you tap it and carry on over. On the rail you are a weight balanced over a narrow support. The right stick pushes the board around under you, as far as you push it, and letting go brings it back. Every push also moves your weight: a quick one the other way catches a tip, and holding it hard over on thin steel tips you off. Steel is quick and twitchy, boxes are wide and slippery, logs drag.

**Neon City's rails** ride the same way. Giant ramps throw you up to the big ones: The Billboard, Window Washer and Fifth Floor run along the buildings, and The Big Dipper and Harbour Line hang over the street. On a long flight to one you can lean a little to hold your line. Fire Escape takes you up to the roof line: three gaps, four rails and jumps across the blocks, then The Way Down back to the street. Skyhook and The coaster are live and pull you along, over the breaks in the road.

**Point the board at the rail.** Where it points when it lands decides what happens. Within about 8° it locks on. At 15 to 20° it starts sliding the way it points, and you have to lean it back. Past about 35° it clips the end of a round rail and goes by. Square across for a boardslide counts as straight too.

**Losing it is a slide, not a drop.** Past what your feet can hold, the board tips onto its edge, drags, and slides across the rail. Lean the other way and you can still save it.

**Coming in crooked or too fast** never throws you upward. If you are slow or straight enough the board turns onto the rail and rides it. If not, it slides flat across the top and off the far side.


## The Warehouse

A mountain indoors. One slope, over a kilometre long and 150 m wide, under a steel roof, with its own chairlift and a lounge across the bottom. Three lines run side by side on different levels: the Mezzanine, a raised deck that ends in two drops; the Big Line, two rows of three kickers abreast (up to 140 ft); and the Trench, a winding gully with banked walls. They meet at a crossover half way, where a crane swings two loads of containers over the snow: land on one and it carries you across to the next line. Hips on the seams throw you between lines anywhere else. Twenty giant rails and wall rides, and the Container Line, five shipping containers end to end. Pick it on the menu for free ride, Slopestyle or the Loading Dock Jam. The light never changes in there, and your own weather comes back when you leave. It is `VENS.wh` in `index.html`; the building is `buildHall()`.

The containers on the crane are solid on every side. Bring a tip to the end or the edge at a sensible speed and it is a nose or tail tap; come in too hard and it stops you. **Special Delivery**, on the left, is one you ride through: take the kicker, jump up into its open end, and the floor inside runs steeply down and out of the other. On the right somebody has parked a car across the slope, with a ramp in front of it, so bonk off the roof.

At the bottom is **The Runout**: a stage with a DJ between two speaker stacks, and fires to sit round. The Freight Chair is on the left. Glide up to it slowly, the next chair picks you up, and it takes about a minute and a half to the top, or skip it.

## Things that break

Flags snap off and fly, net fences tear off their posts, and they are put back up once you are well away. Your board breaks too: hit a big rock hard and it chips, then cracks, then it is wrecked. Each step makes it slower and looser. It stays that way until you replace it, or buy another, in the shop at the lodge.

## The lodge

Freshies is the lodge beside the gondola at the bottom of Tusk Mountain's main run. **The Den** is its twin at the bottom of Lone Wolf Pass, with speakers on the deck, and there is a smaller one under the terrain park. Outside both big lodges are fire pits with chairs: ride up slowly and press E or □ to sit and look at the mountain. Ride up to the doors and you walk in with your board under your arm. Arrow keys or the left stick walk, E or □ uses what you are next to, Esc or ○ backs out.

- **Tuning bench.** Cold wax suits first light and night, all-round suits bluebird and storm, warm suits slush. The right one cuts drag by about a fifth, the wrong one adds about a quarter, and it wears off over roughly 9 km. Sharp edges hold on ice and grab on rails, dull ones do the opposite.
- **Boardshop.** Races, slopestyle and timed runs pay prize money, and beating more riders pays more. Spend it on boards that ride differently: speed, edge hold, pop, rails and deep snow. Every one has its own artwork on a neon base. Money, boards and wax are saved in your browser.
- **Lenses.** Clear by default. Amber, Black Ice and Alpenglow are for sale; Moonshot, Evergreen and Prism are earned (daily challenge, a win, a season podium). G or D-pad up swaps them while riding. Each one has a setting for full sun, low sun, storm and night in `GEAR` (`g:`), and the picture is graded with it in `see()`.
- **Clothes.** The same shop sells five helmets, six jackets, six pairs of pants, five pairs of gloves and five pairs of goggles, $100 to $1,400. Your rider tries each one on and turns round for you. Friends see what you wear. The list is `GEAR` in `index.html`, the prints are in `GP`.
- **The DJ** plays the same tracks as the mountain, muffled through the walls until you go in. Ask for the next one at the booth.

## Snow and the time of day

Pick one in the menu, or **All day** and the clock runs while you ride, about ten minutes from first light round to night and back. In a room everyone sees the same time.

| | Snow | How it rides |
|---|---|---|
| First light | Firm corduroy, 14°F | Fast, and the edge holds |
| Bluebird | Soft, 29°F | The one everything is tuned to |
| Last light | Slush, 39°F | Drags, heavy to turn |
| Night | Refrozen, 17°F | Fastest, and the edge slips |
| Storm | Powder, 23°F | Slower on the run, floats off it, and it fills your tracks in |

The numbers are in `SNOW` and the clock in `DAY` in `index.html`. Your tracks stay on the mountain for a few kilometres of riding.

## Full screen on a phone

On Android and iPad, the first button that starts a run fills the screen, and the button with four corners turns it on and off. iPhones only allow it for games opened from the Home Screen: in the browser, tap Share, then Add to Home Screen, and open First chair from the new icon.

## Riding with friends

Play at https://patricknavarre.github.io/FirstChair/. Nobody needs an account.

1. Pick a name and press **Ride with friends**. That opens a room.
2. Send the invite link, or read out the five-character room code. Up to eight people fit in a room.
3. Everyone meets at the top of the game you pick and presses **Ready**. Then anyone presses **SHRED**, and the same countdown starts for all.
4. Finishing, or pressing Menu, takes you back to the lobby. The room closes when the person who opened it leaves.

Players' browsers connect directly to each other with WebRTC, so people in a room can technically see each other's IP address. [PeerJS](https://peerjs.com) (MIT, in `lib/`) and its free public server introduce the browsers. Some strict work or school networks block this kind of connection. AI racers are left out of rooms, except in the slopestyle comps, where everyone in the room meets the same field.

## The village

At the Main Lodge on Tusk Mountain the run splits: straight on is the park, left is the village. Everything along its street rides. Snow drifts lead up on to the roofs, the roofs are spaced so you can jump from one to the next, and the deck railings run level and then down the steps. There are street rails that go down, up and over, and a hotel and a village hall to drop off the end of. Walls are solid. It is also in the free ride drop list.

**Roofs:** nearly every building with room in front of it has a drift leading up on to its roof, the houses behind the shops included.

**Gap Street** is a second, narrower street to the left. Follow the blue-topped bamboo from the lodge, or pick it from the drop list. It has four kickers in a row with gaps from 75 to 120 ft, the last two over a fire station and a parked bus.

**The village chair** starts on the flat below the last house. Follow the sign to the right, ride in and it takes you back up over the roofs to the top of the street. Create or U takes the gondola to the summit instead.

## Big kickers and night lights on Tusk Mountain

Five big kickers sit on the summit run: below the summit, in the couloir, below it, on the wall and on the big drop. Each has a dyed lip, a gap dug out of the snow and a down ramp to land on, with room to go round. The gaps run from 22 to 44 m along the ground. Their sizes are in `BK` in `index.html`.

At night, tall masts light the summit run in pools with dark between, and carry on down the park with a pair at each kicker. The village street has short warm lamps between the houses. `FM.pow` is how bright all of it is, `FM.d` is how far apart the masts stand, and `FM.vp` is the street lamps alone.

## Parks off the top, and tree lines

**Tusk Mountain**: Skyline leaves the summit on the far right and splits at the bottom. Left is **Podium Park**: rows of two and three kickers side by side, orange wall rides, hips and a ring. Right is **The Tusk**: gaps of 150 and 215 ft, each with two smaller kickers beside it, and rails up to 74 m long.

**Lone Wolf Pass**: three runs fan out to the left from the summit. **The Howler** is a 450 m superpipe, **The Pack** a banked boardercross, **Big Bad Wolf** a slopestyle with 105 and 140 ft gaps and rails as thick as tree trunks. Pop with R2 to get up on them.

Seven tree lines on each mountain link the runs, and three more link Podium Park and The Tusk. Yellow signs mark where they leave. In `index.html`, `rowOf` lays out a row of kickers, `W3` the Lone Wolf Pass parks, `MSH` the Tusk Mountain shelf, and `mk('Goat Path', ...)` and its neighbours the tree lines.

## The freeride face

To the right of The Tusk, from the sign at the top or from the drop list. Three lines run side by side to the bottom. **Powder Keg** is a jump line of eight kickers, built so the slope alone carries you over each one. **The Gully** winds between banks you can ride up. **The cliffs** are nine bands of rock from 7 to 20 m high, with a clean way off the middle of each. Ride close to an edge and stones knock loose. Drop a big one and sometimes part of it comes down after you. It is `FACE` in `index.html`.

## First person

Twist your shoulders with the left stick in the air and your head goes part of the way with them. You look out through the goggles: a thin rounded rim, foam, and a lens that catches the sun as you turn. Snow sticks to the lens, melts to drops and runs off, and packs in round the rim the longer you ride. Click L3 and R3 together (H on a keyboard) and the glove comes up and wipes it with the rubber blade on its thumb. Stand still for a moment and you do it anyway. Storms fill it fastest.

## Big Air Park and Knuckle Huck

To the right of the halfpipe on Tusk Mountain. Follow the signs from Freshies, or pick **Big Air Park** or **Huge kickers** from the drop list. Two rows of huge rails up to 68 m long, then kickers of 95, 115 and 125 ft. Hands off clears all three, tuck goes deeper. Each kicker has a wide lane down both sides that rolls over the knuckle with no gap to clear.

**Knuckle Huck** is in the menu with Tusk Mountain picked, and in rooms. Three judged runs, seven rivals. Any trick off the side of a kicker counts, from the foot of the ramp to past the knuckle, or out over the edge of the ramp. Straight over the gap does not: your best in full and your second best for about half. Best run wins, $1,200 to the winner.

The park is `VENS.xl` and its ground `BIGP` in `index.html`. The comp is `HUCK`.

## The lifts

Chairs, cabins, towers and stations share one material, `liftMat` in `index.html`. Each part says what it is made of (`LK`: paint, steel, rubber, padding, timber, concrete, snow) and the surface is worked out from that. Only the closest few chairs and cabins are drawn in full detail.

## The halfpipe

Beside the terrain park on Tusk Mountain, straight below Freshies. Go right out of the lodge, or pick **Halfpipe** from the drop list. It is 180 m long with 22 ft walls, and it lets you out beside the park's second kicker.

Steer up a wall or leave it alone and the rider lines up for the next one himself. Hands off he goes about 10 ft over the lip. Load R2 or Space through the bottom and let go as you reach the lip for around twice that. Let go a little late and the board clips the lip and costs you height. Hold on well past it and it hangs up (`LIPQ`). He always comes back down on the same wall. Spins, flips and grabs work as they do on a jump and link into a line. Going up and coming back down is already half a turn, so a spin that way is named 180 more than on a jump, and one the other way is an alley-oop. Hold L1 + R1 or Z + X pointed uphill for a tow back to the top.

The shape is in `HPIPE` and the riding numbers in `PIPEG` in `index.html`.

## Sound levels

The Sound tab in the menu, and the Sound button while you ride, have faders for everything, music and speakers, wind, board and snow, and birds, crowds and lifts. They are saved in your browser.

## The wind

`sfx/wind.mp3` is an original recording and the background of every mountain. It is stronger up high, softer in the trees and the valley, up in a storm, and shut out by the gondola doors. Turn it with `WIND.level` in `index.html`. To swap it, run `python3 tools/make_wind_loop.py your.wav sfx/wind.mp3` and put the loop length it prints in `WIND.len`.

## The trees

`sfx/tree.mp3` is an original recording that plays for each tree you pass close to. It starts early so its loudest moment lands as the trunk goes by, on that side, and neighbouring trees never share a pitch. The settings are in `TREE` in `index.html`: `level`, `reach` (how close counts, in metres) and `near` and `wide` (how far the pitch moves, in semitones).

## The map

The round map in the bottom left is drawn from the real ground. Downhill is up, the arrow is you, coloured dots are friends and racers (held at the rim when they are further off), and the orange dot is the lodge. Runs are white, trees are dark, rails are red and dashed lines are the lifts. Click it to zoom out. The code is under `MAP` in `index.html`.

## Board flex

The board is solid between the feet and the tips bend. Presses bow the end you lean on, hard carves lift both tips, the tail loads and whips straight when you pop, and landings fold them up. The numbers are in `FLEX` in `index.html`.

## Hitting steel

`sfx/shin.mp3` is an original recording for a leg meeting a rail, a pipe or the metal edge of a box. Hard hits are loud, a knock on the way past is quiet. Turn it with `SHIN.level` in `index.html`.

`sfx/slide-medium.mp3` and `sfx/slide-quick.mp3` are original recordings of the hit and the start of a slide, for landing on a steel rail or pipe with speed. Medium runs from about 13 mph, quick takes over around 30, and in between either can play. `ZIP` in `index.html` holds the level and the speeds. Slower landings use the four `rail` hits.

## Landing

`sfx/land.mp3` holds six original recordings of a board or skis coming down on snow, a second apart. Which one plays depends on how hard and how fast the landing is, and never the same one twice running. `LAND` in `index.html` holds the level and each take's range. `tools/make_landings.py` splits a longer recording into that file.

## Falling

Falls keep the speed you had.

- **Catching an edge** whips you over it, flat on to the snow, and if you were quick you keep going over.
- **Coming off a big jump wrong** is a body tumble, arms and legs loose, a knock each time you come round. It lasts as long as the speed does.
- **Landing at the wrong angle** washes the board out and you slide on your hip.

It is the same on skis. The numbers are in `newFall`, `tumble` and `bail` in `index.html`.

## The speakers

On the snow the music comes out of real places: poles down every run, each a source with its own distance, direction and air loss, with a soft echo off the mountain behind them. They are lined up in time and the nearest one owns the sound, so the beat only lands once. The settings are in `PAQ` in `index.html`: `near` (level by a speaker), `roll` (how fast it fades with distance), `air` (how far the highs carry), `own` (how firmly the nearest speaker takes over), `wet` (the mountain's answer), `wind` (how much speed masks it) and `bend` (pitch bend as you pass).
