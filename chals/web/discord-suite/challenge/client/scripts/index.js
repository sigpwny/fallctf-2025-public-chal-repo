import { MainScene } from "./scene.js";
import Phaser from "phaser";

const config = {
    type: Phaser.AUTO,
    scene: MainScene,
    backgroundColor: "#3399ee", // Slightly different blue
    scale: {
        mode: Phaser.Scale.FIT,
        autoCenter: Phaser.Scale.CENTER_BOTH,
        width: 1920,
        height: 1440,
    },
    physics: {
        default: "arcade",
    },
};

const game = new Phaser.Game(config);
