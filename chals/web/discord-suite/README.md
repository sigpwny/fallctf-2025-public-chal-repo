## Part 1

Just join the discord activity in any vc in the sigpwny server. The flag is on top of your characters head.

## Part 2

Open inspect element (i have heard this may require going to %appdata%/discord/settings.json or ~/.config/discord and setting "DANGEROUS_ENABLE_DEVTOOLS_ONLY_ENABLE_IF_YOU_KNOW_WHAT_YOURE_DOING" to true if using the discord app, the web version has no issues).

Then the flag is in the scene.js javascript file.

## Part 3

At this point it's easiest to realize you can access the activity at `discord-activity.chal.fallctf.com` without having to interact through discord anymore, which gets rid of a lot of the requests unrelated to the challenge.

The client sends your player's x,y coords to the server every 30 frames or so. To solve this challenge you need to send the server the x,y coords of the flag on screen over websocket. However, there is an impassable wall blocking your way to the flag.

### Intended

Modify the scene.js file to add `this.walls.setCollisionByProperty({ collides: true }, false);` in the update loop. This disables the wall collision and lets you walk directly to the flag.

See https://developer.chrome.com/docs/devtools/overrides to learn how to modify javascript files locally without burp suite. There are many ways to modify client javascript, including recreating the entire environment locally.

### Unintended

I say this is unintended but I actually knew about this method before the competition, but hoped people would disable collision since that's cooler and a better lesson.

You can either use a pixel ruler extension, guess, or bruteforce the coordinates of the flag and then send it over websocket to get the flag without having to actually mess with the game.
