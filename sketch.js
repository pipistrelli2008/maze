let mazeData;
let path = []

async function setup() {
    mazeData = await loadJSON('maze.json');
    path = [mazeData.start]
    const canvasSize = mazeData.size * mazeData.cellsize + 5;
    let canvas = createCanvas(canvasSize, canvasSize);
    canvas.parent('maze-container');
    select('#undo-btn').mousePressed(undoButton);
    select('#reset-btn').mousePressed(eraseButton);
    select('#solutions-btn').mousePressed(revealSolutionsButton);
    console.log(mazeData);
    noLoop();
}

function draw() {
    background(0);
    drawGrid();
}

function keyPressed(){
    if (!mazeData) return;
    let currentCell = path.at(-1);
    if (key === BACKSPACE || key === DELETE){
        undoButton();
    }
    if (key === 'e' || key === 'E'){
        eraseButton();
    }
    if (key === UP_ARROW || key === 'W' || key === 'w'){
        if (mazeData.maze[currentCell[0]][currentCell[1]]['top'] === false){
            path.push([currentCell[0] - 1, currentCell[1]]);
        }
    }
}

function drawGrid(){
    const SIZE = mazeData.size;
    const CELLSIZE = mazeData.cellsize;
    const XOFFSET = 2.5;
    const YOFFSET = 2.5;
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
startcell = [XOFFSET + (mazeData.start[1] + 0.5) * CELLSIZE, YOFFSET + (mazeData.start[0] + 0.5) * CELLSIZE];
endcell = [XOFFSET + (mazeData.end[1] + 0.5) * CELLSIZE, YOFFSET + (mazeData.end[0] + 0.5) * CELLSIZE];

stroke(255);
strokeWeight(1);
fill(255);
textAlign(CENTER, CENTER);
textSize(CELLSIZE / 2);
text('S', startcell[0], startcell[1]);
text('E', endcell[0], endcell[1]);
}

    function undoButton(){
        console.log('Undo button triggered');
    }

    function eraseButton(){
        console.log('Erase button triggered');
    }

    function revealSolutionsButton(){
        console.log('Give up triggered');
    }