
import { useEffect, useRef } from "react";
import "./StarryBackground.css";

function StarryBackground() {
  const canvasRef = useRef(null);

  useEffect(() => {
    const canvas = canvasRef.current;
    if (!canvas) return;

    const ctx = canvas.getContext("2d");
    if (!ctx) return;

    let animationFrameId;

    let width = (canvas.width = window.innerWidth);
    let height = (canvas.height = window.innerHeight);

    const prefersReducedMotion = window.matchMedia(
      "(prefers-reduced-motion: reduce)"
    ).matches;

    const starCount = Math.floor((width * height) / 8000);

    const stars = Array.from(
      { length: Math.min(Math.max(starCount, 60), 160) },
      () => ({
        x: Math.random() * width,
        y: Math.random() * height,
        radius: Math.random() * 1.5 + 0.4,
        alpha: Math.random() * 0.7 + 0.2,
        baseAlpha: Math.random() * 0.7 + 0.2,
        twinkleSpeed:
          (Math.random() * 0.02 + 0.006) *
          (Math.random() > 0.5 ? 1 : -1),
        vx: (Math.random() - 0.5) * 0.15,
        vy: (Math.random() - 0.5) * 0.15,
        color:
          Math.random() > 0.4
            ? "#ffffff"
            : Math.random() > 0.5
              ? "#67e8f9"
              : "#c084fc",
      })
    );

    const handleResize = () => {
      width = canvas.width = window.innerWidth;
      height = canvas.height = window.innerHeight;
    };

    window.addEventListener("resize", handleResize);

    const render = () => {
      ctx.clearRect(0, 0, width, height);

      const grad1 = ctx.createRadialGradient(
        width * 0.8,
        height * 0.25,
        0,
        width * 0.8,
        height * 0.25,
        width * 0.45
      );

      grad1.addColorStop(0, "rgba(6, 182, 212, 0.07)");
      grad1.addColorStop(1, "transparent");

      ctx.fillStyle = grad1;
      ctx.fillRect(0, 0, width, height);

      const grad2 = ctx.createRadialGradient(
        width * 0.2,
        height * 0.75,
        0,
        width * 0.2,
        height * 0.75,
        width * 0.45
      );

      grad2.addColorStop(0, "rgba(129, 140, 248, 0.06)");
      grad2.addColorStop(1, "transparent");

      ctx.fillStyle = grad2;
      ctx.fillRect(0, 0, width, height);

      for (let i = 0; i < stars.length; i++) {
        const star = stars[i];

        if (!prefersReducedMotion) {
          star.alpha += star.twinkleSpeed;

          if (star.alpha > 0.95 || star.alpha < 0.15) {
            star.twinkleSpeed = -star.twinkleSpeed;
          }

          star.x += star.vx;
          star.y += star.vy;

          if (star.x < 0) star.x = width;
          if (star.x > width) star.x = 0;
          if (star.y < 0) star.y = height;
          if (star.y > height) star.y = 0;
        }

        ctx.save();
        ctx.beginPath();

        ctx.arc(
          star.x,
          star.y,
          star.radius,
          0,
          Math.PI * 2
        );

        ctx.fillStyle = star.color;
        ctx.globalAlpha = star.alpha;
        ctx.shadowBlur = star.radius > 1.2 ? 6 : 0;
        ctx.shadowColor = star.color;

        ctx.fill();
        ctx.restore();
      }

      if (!prefersReducedMotion) {
        animationFrameId = requestAnimationFrame(render);
      }
    };

    render();

    return () => {
      window.removeEventListener("resize", handleResize);

      if (animationFrameId) {
        cancelAnimationFrame(animationFrameId);
      }
    };
  }, []);

  return (
    <div className="starry-background" aria-hidden="true">
      <canvas
        ref={canvasRef}
        className="starry-canvas"
      />
      <div className="starry-ambient-glow" />
    </div>
  );
}

export default StarryBackground;
