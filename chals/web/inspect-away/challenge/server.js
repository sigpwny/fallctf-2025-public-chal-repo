const express = require('express');
const util = require('./util')
const app = express();
const port = process.env.PORT || 3000;

app.use((req, res, next) => {
    res.setHeader('X-Flag-Header', 'fallctf{7_headers_can_be_custom_too}');
    next();
});

app.use(express.static(__dirname + '/public'))

const key = Buffer.from("14fabf71f0bb6251e627a5455b65fb31cdb45abc066b740dc3bc7da1cc8baf25", 'hex')
const sse_flag = "fallctf{9_sometimes_you_dont_need_websockets}"
app.get('/flag_events', (req, res) => {
    res.setHeader('Content-Type', 'text/event-stream');
    res.setHeader('Cache-Control', 'no-cache');
    res.setHeader('Connection', 'keep-alive');
    res.flushHeaders();

    let flagInterval = setInterval(() => {
        const encrypted = util.encrypt(key, sse_flag);
        res.write(`data: ${encrypted.iv} ${encrypted.encryptedData}\n\n`);
    }, 1000);

    res.on('close', () => {
        clearInterval(flagInterval);
        res.end();
    });
})

app.listen(port, () => console.log(`Running on http://localhost:${port}`))