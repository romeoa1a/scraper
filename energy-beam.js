// Energy Beam Animation
// Creates animated energy beams in the background

class EnergyBeam {
    constructor() {
        this.canvas = document.getElementById('energy-beam-canvas');
        if (!this.canvas) return;

        this.ctx = this.canvas.getContext('2d');
        this.beams = [];
        this.particles = [];
        this.resize();
        this.init();

        window.addEventListener('resize', () => this.resize());
    }

    resize() {
        this.canvas.width = window.innerWidth;
        this.canvas.height = window.innerHeight;
    }

    init() {
        // Create energy beams
        for (let i = 0; i < 5; i++) {
            this.beams.push({
                x: Math.random() * this.canvas.width,
                y: Math.random() * this.canvas.height,
                length: 100 + Math.random() * 200,
                angle: Math.random() * Math.PI * 2,
                speed: 0.5 + Math.random() * 1,
                width: 2 + Math.random() * 3,
                opacity: 0.3 + Math.random() * 0.4,
                color: `rgba(191, 245, 73, ${0.3 + Math.random() * 0.4})`
            });
        }

        // Create particles
        for (let i = 0; i < 50; i++) {
            this.particles.push({
                x: Math.random() * this.canvas.width,
                y: Math.random() * this.canvas.height,
                vx: (Math.random() - 0.5) * 0.5,
                vy: (Math.random() - 0.5) * 0.5,
                size: 1 + Math.random() * 2,
                opacity: 0.2 + Math.random() * 0.5
            });
        }

        this.animate();
    }

    drawBeam(beam) {
        const endX = beam.x + Math.cos(beam.angle) * beam.length;
        const endY = beam.y + Math.sin(beam.angle) * beam.length;

        // Create gradient
        const gradient = this.ctx.createLinearGradient(beam.x, beam.y, endX, endY);
        gradient.addColorStop(0, 'rgba(191, 245, 73, 0)');
        gradient.addColorStop(0.5, beam.color);
        gradient.addColorStop(1, 'rgba(191, 245, 73, 0)');

        // Draw beam
        this.ctx.strokeStyle = gradient;
        this.ctx.lineWidth = beam.width;
        this.ctx.lineCap = 'round';
        this.ctx.beginPath();
        this.ctx.moveTo(beam.x, beam.y);
        this.ctx.lineTo(endX, endY);
        this.ctx.stroke();

        // Add glow
        this.ctx.shadowBlur = 20;
        this.ctx.shadowColor = 'rgba(191, 245, 73, 0.5)';
        this.ctx.stroke();
        this.ctx.shadowBlur = 0;
    }

    drawParticle(particle) {
        this.ctx.fillStyle = `rgba(191, 245, 73, ${particle.opacity})`;
        this.ctx.beginPath();
        this.ctx.arc(particle.x, particle.y, particle.size, 0, Math.PI * 2);
        this.ctx.fill();
    }

    update() {
        // Update beams
        this.beams.forEach(beam => {
            beam.angle += 0.002;
            beam.x += Math.cos(beam.angle) * beam.speed;
            beam.y += Math.sin(beam.angle) * beam.speed;

            // Wrap around screen
            if (beam.x < -beam.length) beam.x = this.canvas.width + beam.length;
            if (beam.x > this.canvas.width + beam.length) beam.x = -beam.length;
            if (beam.y < -beam.length) beam.y = this.canvas.height + beam.length;
            if (beam.y > this.canvas.height + beam.length) beam.y = -beam.length;
        });

        // Update particles
        this.particles.forEach(particle => {
            particle.x += particle.vx;
            particle.y += particle.vy;

            // Wrap around screen
            if (particle.x < 0) particle.x = this.canvas.width;
            if (particle.x > this.canvas.width) particle.x = 0;
            if (particle.y < 0) particle.y = this.canvas.height;
            if (particle.y > this.canvas.height) particle.y = 0;
        });
    }

    draw() {
        // Clear canvas
        this.ctx.clearRect(0, 0, this.canvas.width, this.canvas.height);

        // Draw beams
        this.beams.forEach(beam => this.drawBeam(beam));

        // Draw particles
        this.particles.forEach(particle => this.drawParticle(particle));
    }

    animate() {
        this.update();
        this.draw();
        requestAnimationFrame(() => this.animate());
    }
}

// Initialize energy beam animation when DOM is ready
document.addEventListener('DOMContentLoaded', () => {
    new EnergyBeam();
});
