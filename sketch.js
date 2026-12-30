const CELLSIZE = 50;
let mazeData;

async function setup() {
    mazeData = await loadJSON('maze.json');
    createCanvas(windowWidth, windowHeight);
    console.log(mazeData);
    noLoop();
}

function draw() {
    background(0);
    drawGrid();
}

function drawGrid(){
    const SIZE = mazeData.size;
    const XOFFSET = (windowWidth - CELLSIZE * SIZE) /2;
    const YOFFSET = (windowHeight - CELLSIZE * SIZE) /2;
    stroke(255);
    strokeWeight(5);
    for (let r = 0; r < SIZE; r++){
        for (let c = 0; c < SIZE; c++){
            if (mazeData.maze[r][c].top === true){
                line(XOFFSET + c * CELLSIZE, YOFFSET + r * CELLSIZE, XOFFSET + (c + 1) * CELLSIZE, YOFFSET + r * CELLSIZE);
            }
            if (mazeData.maze[r][c].right === true){
                line(XOFFSET + (c + 1) * CELLSIZE, YOFFSET + r * CELLSIZE, XOFFSET + (c + 1) * CELLSIZE, YOFFSET + (r + 1) * CELLSIZE);
            }
            if (mazeData.maze[r][c].bottom === true){
                line(XOFFSET + c * CELLSIZE, YOFFSET + (r + 1) * CELLSIZE, XOFFSET + (c + 1) * CELLSIZE, YOFFSET + (r + 1) * CELLSIZE);
            }
            if (mazeData.maze[r][c].left === true){
                line(XOFFSET + c * CELLSIZE, YOFFSET + r * CELLSIZE, XOFFSET + c * CELLSIZE, YOFFSET + (r + 1) * CELLSIZE);
            }
        }
    }
}