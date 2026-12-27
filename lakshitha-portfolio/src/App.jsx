import { useState, useEffect } from "react";
import {
  Mail,
  ArrowUpRight,
  Code2,
  Menu,
  X,
  ChevronDown,
  Sparkles,
  MapPin,
  ArrowUp
} from "lucide-react";

import { GithubIcon, LinkedinIcon } from "./Components/BrandIcons";
import StarryBackground from "./Components/StarryBackground";
import ScrollAnimations from "./Components/ScrollAnimations";
import About from "./Components/About";
import Education from "./Components/Education";
import Projects from "./Components/Projects";
import Skills from "./Components/Skills";
import Certificates from "./Components/Certificates";
import Resume from "./Components/Resume";
import Contact from "./Components/Contact";

import "./App.css";

const NAV_LINKS = [
  { name: "Home", href: "#home", id: "home" },
  { name: "About", href: "#about", id: "about" },
  { name: "Education", href: "#education", id: "education" },
  { name: "Projects", href: "#projects", id: "projects" },
  { name: "Skills", href: "#skills", id: "skills" },
  { name: "Certifications", href: "#certifications", id: "certifications" },
  { name: "Resume", href: "#resume", id: "resume" },
  { name: "Contact", href: "#contact", id: "contact" }
];

function App() {
  const [menuOpen, setMenuOpen] = useState(false);
  const [activeSection, setActiveSection] = useState("home");
  const [scrolled, setScrolled] = useState(false);

  useEffect(() => {
    const handleScroll = () => {
      setScrolled(window.scrollY > 40);

      const sections = NAV_LINKS.map((link) =>
        document.getElementById(link.id)
      );

      const scrollPosition = window.scrollY + 180;

      for (let i = sections.length - 1; i >= 0; i--) {
        const section = sections[i];

        if (section) {
          const sectionTop = section.offsetTop;

          if (scrollPosition >= sectionTop) {
            setActiveSection(NAV_LINKS[i].id);
            break;
          }
        }
      }
    };

    window.addEventListener("scroll", handleScroll, { passive: true });

    return () => window.removeEventListener("scroll", handleScroll);
  }, []);

  const closeMenu = () => setMenuOpen(false);

  const scrollToTop = () => {
    window.scrollTo({ top: 0, behavior: "smooth" });
  };

  return (
    <div className="portfolio-app">

      {/* Starry Animated Background */}
      <StarryBackground />

      {/* Scroll-triggered reveal animations */}
      <ScrollAnimations />

      {/* 1. Sticky Navigation Bar */}
      <header className={`navbar ${scrolled ? "navbar-scrolled" : ""}`}>
        <div className="nav-container">

          <a
            href="#home"
            className="nav-logo"
            onClick={closeMenu}
            aria-label="Lakshitha Portfolio Home"
          >
            Lakshitha<span>.</span>
          </a>

          <button
            type="button"
            className="menu-toggle"
            onClick={() => setMenuOpen(!menuOpen)}
            aria-label={
              menuOpen ? "Close navigation menu" : "Open navigation menu"
            }
            aria-expanded={menuOpen}
          >
            {menuOpen ? <X size={24} /> : <Menu size={24} />}
          </button>

          <nav
            className={`nav-links ${menuOpen ? "active" : ""}`}
            aria-label="Main Navigation"
          >
            {NAV_LINKS.map((link) => (
              <a
                href={link.href}
                key={link.id}
                className={`nav-item ${
                  activeSection === link.id ? "active-link" : ""
                }`}
                onClick={closeMenu}
              >
                {link.name}
              </a>
            ))}
          </nav>

        </div>
      </header>

      {/* Main Content Area */}
      <main className="main-content">

        {/* 2. Hero Section */}
        <section id="home" className="hero-section">
          <div className="hero-container">

            <div className="hero-content">

              <div className="hero-badge">
                <span className="badge-ping"></span>
                <span>HELLO, WELCOME TO MY PORTFOLIO</span>
              </div>

              <h1 className="hero-title">
                Hi, I'm{" "}
                <span className="gradient-name">Lakshitha C.</span>
              </h1>

              <h2 className="hero-subtitle">
                Data Science <span className="role-accent">Student</span>
              </h2>

              <p className="hero-description">
                I am a Data Science undergraduate passionate about
                transforming data into meaningful insights and building
                intelligent solutions. I enjoy exploring Artificial
                Intelligence, Machine Learning and Cybersecurity while
                strengthening my programming and problem-solving skills.
              </p>

              <div className="hero-meta-row">

                <div className="hero-meta-pill">
                  <MapPin size={14} />
                  Bengaluru, Karnataka, India
                </div>

                <div className="hero-meta-pill">
                  SJB Institute of Technology
                </div>

                <div className="hero-meta-pill highlight">
                  CGPA: 9.83
                </div>

              </div>

              <div className="hero-actions">

                <a
                  href="#projects"
                  className="btn-primary"
                  aria-label="Navigate to Projects"
                >
                  <span>Explore Projects</span>
                  <ArrowUpRight size={18} />
                </a>

                <a
                  href="#contact"
                  className="btn-secondary"
                  aria-label="Navigate to Contact Section"
                >
                  <Mail size={18} />
                  <span>Contact Me</span>
                </a>

              </div>

              <div className="hero-socials">

                <a
                  href="https://github.com/lakshitha0811"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="social-btn"
                  aria-label="Lakshitha's GitHub Profile"
                >
                  <GithubIcon size={18} />
                  <span>GitHub</span>
                </a>

                <a
                  href="https://www.linkedin.com/in/lakshitha-c-386471330"
                  target="_blank"
                  rel="noopener noreferrer"
                  className="social-btn"
                  aria-label="Lakshitha's LinkedIn Profile"
                >
                  <LinkedinIcon size={18} />
                  <span>LinkedIn</span>
                </a>

                <a
                  href="mailto:lakshithachinnaswamy2005@gmail.com"
                  className="social-btn"
                  aria-label="Email Lakshitha"
                >
                  <Mail size={18} />
                  <span>Email</span>
                </a>

              </div>
            </div>

            <div className="hero-visual">
              <div className="profile-frame-wrap">

                <div className="profile-halo-glow"></div>
                <div className="profile-ring"></div>

                <div className="profile-photo-container">
                  <img
                    src={`${import.meta.env.BASE_URL}images/profile.jpg`}
                    alt="Lakshitha C. - Data Science Student"
                    className="profile-photo"
                  />
                </div>

                <div className="profile-status-badge">
                  <span className="status-live-dot"></span>
                  <span>Available for Internships</span>
                </div>
              </div>
            </div>

          </div>

          <a
            href="#about"
            className="hero-scroll-cue"
            aria-label="Scroll down to About section"
          >
            <span>Scroll to explore</span>
            <ChevronDown size={18} className="cue-bounce" />
          </a>
        </section>

        {/* 3. About Section */}
        <About />

        {/* 4. Education Section */}
        <Education />

        {/* 5. Projects Section */}
        <Projects />

        {/* 6. Skills Section */}
        <Skills />

        {/* 7. Certifications Section */}
        <Certificates />

        {/* 8. Resume Section */}
        <Resume />

        {/* 9. Contact Section */}
        <Contact />

      </main>

      {/* 10. Footer */}
      <footer className="site-footer">
        <div className="footer-container">

          <div className="footer-top">

            <div className="footer-brand">
              <a href="#home" className="footer-logo">
                Lakshitha<span>.</span>
              </a>

              <p className="footer-tagline">
                Data Science Student • BE – CSE (Data Science),
                SJB Institute of Technology
              </p>

              <p className="footer-subtagline">
                Building knowledge, exploring intelligent systems,
                and engineering real-world solutions.
              </p>
            </div>

            <div className="footer-nav">
              <h4>Quick Navigation</h4>

              <div className="footer-links-grid">
                {NAV_LINKS.map((link) => (
                  <a href={link.href} key={link.id}>
                    {link.name}
                  </a>
                ))}
              </div>
            </div>

            <div className="footer-social-wrap">
              <h4>Connect</h4>

              <div className="footer-social-icons">

                <a
                  href="https://github.com/lakshitha0811"
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label="GitHub"
                  className="f-social-btn"
                >
                  <GithubIcon size={18} />
                </a>

                <a
                  href="https://www.linkedin.com/in/lakshitha-c-386471330"
                  target="_blank"
                  rel="noopener noreferrer"
                  aria-label="LinkedIn"
                  className="f-social-btn"
                >
                  <LinkedinIcon size={18} />
                </a>

                <a
                  href="mailto:lakshithachinnaswamy2005@gmail.com"
                  aria-label="Email"
                  className="f-social-btn"
                >
                  <Mail size={18} />
                </a>

              </div>
            </div>

          </div>

          <div className="footer-bottom">

            <p className="copyright-text">
              © {new Date().getFullYear()} Lakshitha C. All rights reserved.
            </p>

            <button
              type="button"
              className="back-to-top-btn"
              onClick={scrollToTop}
              aria-label="Back to top of page"
            >
              <span>Back to Top</span>
              <ArrowUp size={16} />
            </button>

          </div>

        </div>
      </footer>

    </div>
  );
}

export default App;
