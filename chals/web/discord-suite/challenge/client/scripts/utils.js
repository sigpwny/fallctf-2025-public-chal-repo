export function sendPeriodically(sendFn, n) {
    if (typeof sendFn !== "function")
        throw new TypeError("sendFn must be a function");
    if (!Number.isInteger(n) || n <= 0)
        throw new RangeError("n must be a positive integer");
    let count = 0;
    return function (...args) {
        count++;
        if (count % n === 0) {
            sendFn(...args);
        }
    };
}
