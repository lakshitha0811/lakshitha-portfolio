
import { useEffect } from "react";
import "./ScrollAnimations.css";

function ScrollAnimations() {
  useEffect(() => {
    const selectors = [
      ".scroll-reveal",
      ".section-heading",
      ".about-card",
      ".about-highlight-card",
      ".education-card",
      ".project-card",
      ".skill-card",
      ".certificate-card",
      ".resume-card",
      ".contact-card",
      ".contact-info-panel"
    ];

    const elements = document.querySelectorAll(selectors.join(", "));

    elements.forEach((el) => {
      if (!el.classList.contains("scroll-reveal")) {
        el.classList.add("scroll-reveal");
      }
    });

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            entry.target.classList.add("visible");
            observer.unobserve(entry.target);
          }
        });
      },
      {
        threshold: 0.12,
        rootMargin: "0px 0px -40px 0px"
      }
    );

    elements.forEach((el) => observer.observe(el));

    return () => observer.disconnect();
  }, []);

  return null;
}

export default ScrollAnimations;
