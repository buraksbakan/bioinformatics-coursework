const express = require("express");
const app = express();
const port = 3000;
app.listen(port, function () {
    console.log("Application is deployed on port 3000 you can copy and paste http://localhost:3000/tomato");
});

const router = require("./router");

app.use("/tomato", router);