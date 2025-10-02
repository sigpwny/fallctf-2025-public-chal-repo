import { playerText } from "./scene.js";
import { io } from "socket.io-client";

const socket = io({ path: "/api" });

export const sendLocation = (x, y) => {
    socket.emit("position", { x, y });
};

socket.on("flag", (flag) => {
    if (playerText) playerText.setText(flag);
    else alert(flag);
});
