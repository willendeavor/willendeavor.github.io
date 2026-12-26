Title: Word Bog
Date: 2026-12-23
Order: 1
Summary: A word-finding game built with Godot for Windows and Android, focused on being a polished, offline, single-player game with no ads. Straightforward, but with a few twists: different game modes, a dictionary to fill, achievements and lots of stats.
Picture: code/word-bog-title.jpg
Picture_alt: The Word Bog in cut-paper letters over a moonlit bog, with a thatched hut on the right
Preview: code/word-bog-menu.jpg
Shots: code/word-bog-menu.jpg = The main menu: The Word Bog in cut-paper letters over a moonlit bog, above the Play button; code/word-bog-round.jpg = A timed round on a 4×4 board, with DAYS being traced; code/word-bog-daily.jpg = The daily puzzle calendar, with a medal beside each finished week
Button: See the game
Facts: Version = 0.6.4, not yet released; Built with = Godot 4.7; Word list = British English, about 78,700 words; Runs on = Android and Windows

<ul class="shots">
<li><img src="{static}/images/code/word-bog-menu.jpg" alt="The main menu: The Word Bog in cut-paper letters over a moonlit bog with a thatched hut, above the Play button, Challenges and Daily Puzzle"><span>Main menu</span></li>
<li><img src="{static}/images/code/word-bog-round.jpg" alt="A timed round on a 4×4 board, with DAYS being traced and six words already found"><span>A timed round</span></li>
<li><video controls loop muted playsinline preload="none" width="450" height="800" poster="{static}/images/code/word-bog-cascade.jpg" aria-label="A 15-second silent clip of Cascade: five words are traced, and each one's tiles sink into the bog and come back as new letters"><source src="{static}/images/code/word-bog-cascade.mp4" type="video/mp4"></video><span>Cascade, a variant game mode</span></li>
<li><img src="{static}/images/code/word-bog-rising.jpg" alt="A card between two boards: board 1 done with a score of 7, and the next, richer board needs 8"><span>Rising, another variation: richer boards, so rounds can be a little more hectic</span></li>
<li><img src="{static}/images/code/word-bog-daily.jpg" alt="The daily puzzle calendar, with a medal beside each finished week and this week's progress below"><span>Got to have that daily puzzle</span></li>
<li><img src="{static}/images/code/word-bog-results.jpg" alt="The results of a round: 7 of 69 words found, the longest word, ENAMEL, and the common words missed"><span>The dictionary is fairly comprehensive, but the focus is on common words</span></li>
</ul>

## Why I made it

The impetus for this game was essentially that I wanted to get better at playing Boggle Party, another word-finding game. However, like almost all Android games, any similar games I could find were at least one of slow, full of ads, ugly or lacking in game mode choice. All I really wanted was something that lets me get into a game quickly, completely offline and free of bloat.

## Ways to play

- **Timed rounds:** 60 to 180 seconds on a 4×4, 5×5 or 6×6 board
- **Zen:** no clock
- **Cascade:** found words sink into the bog and new letters rise in their place
- **Rising:** up to five boards in a run, each with more to find than the last
- **Daily puzzle:** the same board for everyone each day

## The look

Even though the aim is for a pretty clean and polished game, I couldn't resist trying to make it look a little different. Words and paper are a natural combo, so the game is themed around paper cutouts and a medieval tone. I'm a sucker for lots of themes and colour palettes, so arguably the only bloat in the game is these. In earlier versions of the game I had far too many different backgrounds and colours, and had to pare these down over time.

## Stats and achievements

Naturally I love numbers and seeing numbers go up, so the game tracks lots of statistics. One particular addition I like is a dictionary that tracks all found words and the number of times they've been found. Eat, tea and ate (composed of the three most common letters) are heavily overrepresented. To further satisfy my completionist itch, there are also achievements tracking all sorts of metrics: number of words of length X found, etc.

## What comes next

Currently the game is on v0.6 and unreleased, but is well on its way to a full v1.0 release within the next few months.
