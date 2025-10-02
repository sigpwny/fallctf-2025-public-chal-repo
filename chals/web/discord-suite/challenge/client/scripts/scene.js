import { speed, websocketThrottle } from "./config.js";
import { sendLocation } from "./serverManager.js";
import { sendPeriodically } from "./utils.js";
import Phaser from "phaser";

export let playerText = null;

// fallctf{2_activities_are_websites_too}

class MainScene extends Phaser.Scene {
    preload() {
        this.W = this.sys.game.config.width;
        this.H = this.sys.game.config.height;

        this.load.svg("player", "/assets/player.svg", {
            width: 64,
            height: 60,
        });
        this.load.image("tiles", "/tilemaps/tileset.png");
        this.load.image("flag", "/tilemaps/flag_icon.png");
        this.load.tilemapTiledJSON("map", "/tilemaps/main.tmj");
    }

    create() {
        this.map = this.make.tilemap({ key: "map" });
        this.tiles = this.map.addTilesetImage("tileset", "tiles");
        this.flag = this.map.addTilesetImage("flagIcon", "flag");
        this.walls = this.map.createLayer(0, this.tiles, 0, 0);
        this.map.createLayer(1, this.flag, 0, 0);

        this.player = this.add.image(this.W / 2, this.H / 2, "player");
        this.physics.add.existing(this.player);
        this.player.body.setCollideWorldBounds(true);

        playerText = this.add
            .text(
                this.player.x,
                this.player.y - 40,
                "fallctf{1_you_joined_discord!}",
                {
                    font: "32px Arial",
                    fill: "#ffffff",
                    align: "center",
                }
            )
            .setOrigin(0.5, 1);

        this.physics.add.collider(this.player, this.walls);
        this.walls.setCollisionByProperty({ collides: true });

        this.cursors = this.input.keyboard.createCursorKeys();
        this.sendLocationThrottled = sendPeriodically(
            (x, y) => sendLocation(x, y),
            websocketThrottle
        );
    }

    update() {
        let vx = 0;
        let vy = 0;

        if (this.cursors.left.isDown) {
            vx -= 1;
        }
        if (this.cursors.right.isDown) {
            vx += 1;
        }
        if (this.cursors.up.isDown) {
            vy -= 1;
        }
        if (this.cursors.down.isDown) {
            vy += 1;
        }

        if (vx !== 0 || vy !== 0) {
            const len = Math.sqrt(vx * vx + vy * vy);
            vx = (vx / len) * speed;
            vy = (vy / len) * speed;
        }

        this.player.body.setVelocity(vx, vy);
        playerText.setPosition(this.player.x, this.player.y - 40);

        this.sendLocationThrottled(this.player.x, this.player.y);
    }
}

export { MainScene };
