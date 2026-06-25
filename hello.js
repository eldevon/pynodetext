//nodejs file
//console.log("Hello! From your Node.js!");

//Reading data from standard input
process.stdin.on("data", function(data){
    const message = data.toString().trim();
    console.log(`Node.js received: "${message}"`);
});
