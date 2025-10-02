import express from "express";
import { Server } from "socket.io";
import http from "http";

const app = express();
const server = http.createServer(app);
const io = new Server(server, {
    path: "/api",
});

app.use(express.static("src"));

const upperLeft = [114, 81];
const bottomRight = [173, 140];

const flag = "fallctf{3_game_hacking_is_hacking_too}";

io.on("connection", (socket) => {
    socket.on("position", ({ x, y }) => {
        const isInside =
            x >= upperLeft[0] &&
            x <= bottomRight[0] &&
            y >= upperLeft[1] &&
            y <= bottomRight[1];
        if (isInside) socket.emit("flag", flag);
    });
});

const PORT = process.env.PORT || 3001;
server.listen(PORT, () => {
    console.log(`http://localhost:${PORT}`);
});
