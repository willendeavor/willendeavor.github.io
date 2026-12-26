Title: VIGames
Date: 2026-11-02
Order: 2
Summary: A set of small games and demos designed for players with low vision, built with Godot and played on a TV with a PS5 controller. They use big, bright pictures, lots of sound and no complete fail states. Mostly used to determine what works and doesn't work for accessibility, in preparation for future mods.
Picture: code/vigames-finale.jpg
Picture_alt: The finale of Hot & Cold: a yellow submarine above a jellyfish, a crab, a fish, an octopus and a starfish, on a dark sea bed
Shots: code/vigames-hot-and-cold-tall.jpg = Hot & Cold: a submarine beside an octopus, with a jellyfish, a crab and a fish following behind; code/vigames-copy-me-tall.jpg = Copy Me: four large circles laid out like the buttons on a PS5 controller, with a row of progress lights above; code/vigames-light-chaser-tall.jpg = Light Chaser: a glowing purple bug reaching a pink flower
Button: See the games
Facts: Stage = In development, not yet released; Games = Seven so far; Built with = Godot 4.7; Played with = A PS5 DualSense controller

<ul class="shots">
<li><img src="{static}/images/code/vigames-button-explorer.jpg" alt="A large yellow up arrow with the word Up, above an outline of a controller with some of its buttons lit"><span>Button Explorer</span></li>
<li><img src="{static}/images/code/vigames-copy-me.jpg" alt="Four large circles laid out like the buttons on a PS5 controller, holding a triangle, a circle, a cross and a square"><span>Copy Me</span></li>
<li><img src="{static}/images/code/vigames-light-chaser.jpg" alt="A glowing purple bug beside a red flower on a black, starry background"><span>Light Chaser</span></li>
<li><img src="{static}/images/code/vigames-colour-mixer.jpg" alt="A blue square plus a white square equals a pale blue square, labelled baby blue"><span>Colour Mixer</span></li>
<li><img src="{static}/images/code/vigames-hot-and-cold.jpg" alt="A red crab above a yellow submarine on a dark sea bed"><span>Hot &amp; Cold</span></li>
<li><img src="{static}/images/code/vigames-around-the-world.jpg" alt="A grid of ten colours and the numbers 1 to 10 in front of a mountain at night, with number 2 picked out"><span>Around the World</span></li>
</ul>

## The idea

Most games assume you can see the whole screen clearly and make liberal use of text to convey information. These don't. Each one tries out a different kind of cue, such as a sound to follow, a shape to match or a rising note that says when to jump. Every game writes heavy logs during usage to enable measurement of success for each different cue. It was intended to be short and only temporary, but it's become a bit bigger in scope. The guiding principles are as follows:

- **Big and bright:** one main thing at a time, in strong colours on a dark background. Every screen has to be decipherable by large areas of colour only.
- **Sound that means something:** music, notes and a spoken voice say what's happening, so less depends on reading the screen. Only small amounts at a time and appropriately replayed, so functions can be learnt by sound only.
- **No way to lose:** a mistake gets a funny sound or a bounce, and the game carries on. The worst possible scenario would be a fail state that requires precision without significant cues to recover from.

## The games

- **Button Explorer:** press anything on the controller to see it, hear it and learn its name. The initial game that meant the player could learn the controller by feel only. Worked very well and informed which inputs are the best to work with.
- **Copy Me:** watch a pattern of lights and play it back, one light longer each time. Basic memorisation game but tests it both visually and audibly, a surprising success.
- **Light Chaser:** fly a glowing bug to each flower. In the harder version the flowers are hidden until you send out a pulse of light. Tests ability to follow visuals on a screen, again a surprising success.
- **Colour Mixer:** pick two paints and find out what they make. There are 45 named mixes. Just a fun demo, but also tests ability to distinguish colours.
- **Hot & Cold:** find five sea creatures by following their music, which gets louder and clearer as you get closer. Each one plays a part in the same song, and at the end they all play together. The most difficult game: the visuals are more hectic, the sound is more nuanced and control requires using the left stick.
- **Around the World:** hear colours and numbers in another language, starting with Japanese. Again, another fun demo.
- **Moon Bunny:** jump over gaps and rocks in time to a tune, and catch stars along the way. A test of how well the player could adapt to platformers.

## The look

The first versions were neon lights on black. They've since been redrawn as pixel art, which feels more like a proper game and still stands out clearly against the dark. I'm also much better at pixel art than just general 2D game design.

## What comes next

The next step is one small level that puts together the cues that work best. After that, I'd like to try adding the same kind of help to a game that already exists via a mod. The original game I had in mind was Super Mario 64, since the decomp is fully completed and public. This of course will take some time, but VIGames has provided the data and design principles that will be needed in the mod.
