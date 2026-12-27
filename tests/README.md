# Game checks

These play the game in a hidden browser with a fake server (`mock.js`), so they never touch the real worlds.

First time: `npm install && pip install playwright && playwright install chromium`

- `./run.sh` runs the main checks. `./run.sh all` adds the rocket trips and takes much longer.
- `games.js`: plays the three arcade games to the end, without a browser.
- `wiz.py`: start-up steps. `suit_leak.py`: space suit on and off 12 times (time and memory).
- `arc_t.py`: arcade alone, with tickets and prizes. `arc2.py`: arcade with two and three players.
- `house.py`: pictures of the house inside and out, plus the TV, sofa, bath, lamps, bed and closet. `eat_t.py`: the house on a phone screen. `tap_t.py`: tapping the TV, lamp and bed.
- `furn_t.py`: furniture store from buying to decorating, plus the package, taxi and puppy missions (add `'[390,760]'` for a phone). `furn2.py`: decorations with a friend and on linked devices.
- `fw_t.py`: Christmas tree, fireworks, and the New Year show (uses a pretend clock)
- `lkp.py`: lake map roads, driveways, docks, walking, driving, boating to the sea. `lkn.py`: picking the map and lots with a friend. `lkt.py`: pictures of the lake map. `MAP=lake python3 furn_t.py` runs older tests on the lake map.
- `diag_t.py`: the game survives errors, saves problems, and runs the speed check.
- `rk4.py modern|apollo|shuttle`: full Moon trip. `rk2.py`: two players in one rocket.
- `draws.py`: how much is drawn in each area. `gv.py '[{"c":[camX,camY,camZ,lookX,lookY,lookZ]}]' name`: pictures from any spot.
- `full.py`, `pet.py`, `mock.js`: shared helpers.
- `older/`: scripts from earlier versions. They may need updating before they run. Run them from inside that folder.
- `lx_t.py`: every new lake activity: road ends, parking, traffic, bus, volleyball, farm, campground, tractor and boat race.
- `gp_t.py`: GPS to every place, bus driver job, farm (`MAP=islands` too).
- `wd_t.py`: chop, mine, gold, build, climb, take down, friends' buildings (lake map).
- `tr_t.py`: train: clear track, platforms, ride, drive, crossings, friends (`MAP=islands` too).
