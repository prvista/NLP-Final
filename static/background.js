const canvas = document.getElementById('background');
canvas.width = window.innerWidth;
canvas.height = window.innerHeight;
const ctx = canvas.getContext('2d');

const letters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz';
const lettersArr = letters.split('');
let particles = [];

for (let i = 0; i < 100; i++) {
    particles.push({
        x: Math.random()*canvas.width,
        y: Math.random()*canvas.height,
        char: lettersArr[Math.floor(Math.random()*lettersArr.length)],
        speed: 0.5 + Math.random(),
        size: 12 + Math.random()*12
    });
}

function draw() {
    ctx.clearRect(0,0,canvas.width, canvas.height);
    particles.forEach(p => {
        ctx.font = p.size + 'px Arial';
        ctx.fillStyle = 'rgba(0,0,255,0.5)';
        ctx.fillText(p.char, p.x, p.y);
        p.y += p.speed;
        if(p.y > canvas.height) p.y = 0;
    });
    requestAnimationFrame(draw);
}

draw();
