# Delve Solitaire

A dungeon-crawl roguelite played with a deck of cards. You play three-card Klondike solitaire, and every card you send home is a move in a fight: a spade swings the sword, a club throws a fireball, a heart heals the party and a diamond earns gold, while monsters walk down the corridor towards you.

Twenty floors, four zones, a boss every five floors, a route map to plan, shops, boons that change how you play, four party leaders and five stakes to unlock.

## Play

Open `index.html` in a browser. The whole game is that one file: no install, no server, and it works offline once the fonts have loaded. Progress is saved in your browser on your own device.

## Build

`index.html` is generated. The source is in `src/`:

- `src/game.html` is the game itself: markup, styles and script.
- `src/assets/` holds the sprites, sounds and music.
- `src/build.py` packs them into `index.html`.

```
cd src
python3 build.py
```

## Credits

- Characters, monsters and item art: [Quaternius](https://quaternius.com) (CC0).
- Dungeon and some items: [KayKit](https://kaylousberg.com) by Kay Lousberg (CC0).
- Card sounds: [Kenney](https://kenney.nl) (CC0).
- War horn: "Their Coming (generic horn sound)" by StumpyStrust, from OpenGameArt.org (CC0).
- Music: "Teller of the Tales", "Lord of the Land", "Myst on the Moor", "Drums of the Deep", "The Pyre", "Danse Macabre", "Der Kleber Sting", "Discovery Hit", "Darkness Speaks" and "Fanfare for Space" by Kevin MacLeod ([incompetech.com](https://incompetech.com)), licensed under [Creative Commons: By Attribution 4.0](https://creativecommons.org/licenses/by/4.0/). The tracks have been shortened and re-encoded for the game.

An Abide Games release.
